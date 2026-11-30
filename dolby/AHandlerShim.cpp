//
// Copyright (C) 2026 The LineageOS Project
// SPDX-License-Identifier: Apache-2.0
//

// Bridges pre-Android 13 (pre-March 2022, sizeof(AHandler) == 0x58 arm64 / 0x30 arm)
// proprietary Dolby AHandler subclasses to Android 16 libstagefright_foundation.so
// (sizeof(AHandler) == 0x98 arm64 / 0x60 arm) without modifying platform AHandler ABI.
//
// Legacy blobs (libdlbpreg_sp.so, libdlbdsservice_sp.so) place subclass fields
// immediately after the pre-T AHandler base (+0x58 on arm64, +0x30 on arm). Calling
// Android 16 AHandler::deliverMessage() directly on a legacy instance corrupts those
// subclass fields (KeyedVector mMessages vptr, std::map headers, and pthread_mutex_t),
// causing infinite RB-tree loops / 100% CPU hang in PregainHandler::onMessageReceived().
// Wrapping each legacy instance in a platform-ABI ProxyAHandler isolates all platform
// state inside the proxy while safely forwarding onMessageReceived() and handler_id.

#define LOG_TAG "DolbyAHandlerShim"

#include <dlfcn.h>
#include <stdint.h>

#include <mutex>
#include <unordered_map>
#include <utility>
#include <vector>

#include <log/log.h>
#include <media/stagefright/foundation/AHandler.h>
#include <media/stagefright/foundation/ALooper.h>
#include <media/stagefright/foundation/AMessage.h>
#include <utils/RefBase.h>
#include <utils/StrongPointer.h>

namespace {

using android::AHandler;
using android::ALooper;
using android::AMessage;
using android::RefBase;
using android::sp;
using android::wp;

// Verified pre-March 2022 AHandler::mID offsets and onMessageReceived() vtable index
// in libdlbpreg_sp.so and libdlbdsservice_sp.so (both 32-bit and 64-bit).
#if defined(__LP64__)
constexpr size_t kLegacyIdOffset = 0x10;
#else
constexpr size_t kLegacyIdOffset = 0x08;
#endif
constexpr size_t kLegacyOnMessageReceivedVtblIdx = 6;

struct RealFoundationApi {
    ALooper::handler_id (*registerHandler)(ALooper*, const sp<AHandler>&) = nullptr;
    void (*unregisterHandler)(ALooper*, ALooper::handler_id) = nullptr;
    void* (*amessageCtor)(AMessage*, uint32_t, const sp<const AHandler>&) = nullptr;
    void (*amessageSetTarget)(AMessage*, const sp<const AHandler>&) = nullptr;
};

const RealFoundationApi& getRealApi() {
    static RealFoundationApi api;
    static std::once_flag once;
    std::call_once(once, [] {
        // Resolve symbols directly from libstagefright_foundation.so rather than PLT
        // or RTLD_NEXT so the shim never recurses into itself regardless of load order.
        void* handle = dlopen("libstagefright_foundation.so", RTLD_NOLOAD | RTLD_NOW);
        if (handle == nullptr) {
            handle = dlopen("libstagefright_foundation.so", RTLD_NOW);
        }
        LOG_ALWAYS_FATAL_IF(handle == nullptr,
                            "Failed to open libstagefright_foundation.so: %s", dlerror());

        api.registerHandler = reinterpret_cast<decltype(api.registerHandler)>(
                dlsym(handle, "_ZN7android7ALooper15registerHandlerERKNS_2spINS_8AHandlerEEE"));
        api.unregisterHandler = reinterpret_cast<decltype(api.unregisterHandler)>(
                dlsym(handle, "_ZN7android7ALooper17unregisterHandlerEi"));
        api.amessageCtor = reinterpret_cast<decltype(api.amessageCtor)>(
                dlsym(handle, "_ZN7android8AMessageC1EjRKNS_2spIKNS_8AHandlerEEE"));
        api.amessageSetTarget = reinterpret_cast<decltype(api.amessageSetTarget)>(
                dlsym(handle, "_ZN7android8AMessage9setTargetERKNS_2spIKNS_8AHandlerEEE"));

        LOG_ALWAYS_FATAL_IF(!api.registerHandler || !api.unregisterHandler ||
                                    !api.amessageCtor || !api.amessageSetTarget,
                            "Missing expected symbols in libstagefright_foundation.so: %s",
                            dlerror());
    });
    return api;
}

RefBase* asLegacyRef(const void* legacyPtr) {
    return static_cast<RefBase*>(const_cast<void*>(legacyPtr));
}

void writeLegacyId(void* legacyPtr, ALooper::handler_id id) {
    auto* addr = reinterpret_cast<uint8_t*>(legacyPtr) + kLegacyIdOffset;
    __builtin_memcpy(addr, &id, sizeof(id));
}

// Proprietary prebuilt Dolby blobs do not emit CFI jump-table checks.
__attribute__((no_sanitize("cfi"))) void invokeLegacyOnMessageReceived(
        void* legacyPtr, const sp<AMessage>& msg) {
    void** vtable = *reinterpret_cast<void***>(legacyPtr);
    if (vtable == nullptr || vtable[kLegacyOnMessageReceivedVtblIdx] == nullptr) {
        ALOGE("Null vtable entry for legacy handler %p", legacyPtr);
        return;
    }
    using OnMessageReceivedFn = void (*)(void*, const sp<AMessage>&);
    auto fn = reinterpret_cast<OnMessageReceivedFn>(vtable[kLegacyOnMessageReceivedVtblIdx]);
    fn(legacyPtr, msg);
}

class ProxyAHandler;
class ProxyRegistry {
  public:
    ALooper::handler_id registerHandler(ALooper* looper, const sp<AHandler>& handler);
    void unregisterHandler(ALooper* looper, ALooper::handler_id handlerId);
    sp<const AHandler> resolveForMessage(const sp<const AHandler>& handler);
    void removeStale(const void* legacyRaw, const ProxyAHandler* proxy);

  private:
    void sweepDeadLocked(std::vector<sp<ProxyAHandler>>& garbage);
    sp<ProxyAHandler> acquireProxyLocked(void* legacyRaw, RefBase* legacyRef,
                                         std::vector<sp<ProxyAHandler>>& garbage,
                                         bool* wasAlreadyRegistered);
    void eraseByLegacyLocked(
            std::unordered_map<const void*, sp<ProxyAHandler>>::iterator& it,
            std::vector<sp<ProxyAHandler>>& garbage);

    std::mutex mMutex;
    std::unordered_map<const void*, sp<ProxyAHandler>> mByLegacy;
    std::unordered_map<ALooper::handler_id, const void*> mIdToLegacy;
};

ProxyRegistry& getRegistry() {
    static ProxyRegistry registry;
    return registry;
}

class ProxyAHandler final : public AHandler {
  public:
    ProxyAHandler(void* legacyRaw, RefBase* legacyRef)
        : mLegacyRaw(legacyRaw), mLegacyWeak(wp<RefBase>(legacyRef)) {}

    void* legacyRaw() const { return mLegacyRaw; }

    bool matchesAlive(const RefBase* legacyRef) const {
        return legacyRef != nullptr &&
               mLegacyWeak.get_refs() == legacyRef->getWeakRefs() &&
               mLegacyWeak.promote() != nullptr;
    }

    sp<RefBase> promoteLegacy() const { return mLegacyWeak.promote(); }

    void onMessageReceived(const sp<AMessage>& msg) override {
        sp<RefBase> legacyStrong = mLegacyWeak.promote();
        if (legacyStrong == nullptr) {
            getRegistry().removeStale(mLegacyRaw, this);
            return;
        }
        invokeLegacyOnMessageReceived(mLegacyRaw, msg);
    }

  private:
    void* const mLegacyRaw;
    const wp<RefBase> mLegacyWeak;
};

void ProxyRegistry::eraseByLegacyLocked(
        std::unordered_map<const void*, sp<ProxyAHandler>>::iterator& it,
        std::vector<sp<ProxyAHandler>>& garbage) {
    const ALooper::handler_id staleId = it->second->id();
    if (staleId != 0) {
        auto idIt = mIdToLegacy.find(staleId);
        if (idIt != mIdToLegacy.end() && idIt->second == it->first) {
            mIdToLegacy.erase(idIt);
        }
    }
    garbage.push_back(std::move(it->second));
    it = mByLegacy.erase(it);
}

void ProxyRegistry::sweepDeadLocked(std::vector<sp<ProxyAHandler>>& garbage) {
    for (auto it = mByLegacy.begin(); it != mByLegacy.end();) {
        if (it->second->promoteLegacy() == nullptr) {
            eraseByLegacyLocked(it, garbage);
        } else {
            ++it;
        }
    }
}

sp<ProxyAHandler> ProxyRegistry::acquireProxyLocked(void* legacyRaw, RefBase* legacyRef,
                                                      std::vector<sp<ProxyAHandler>>& garbage,
                                                      bool* wasAlreadyRegistered) {
    sweepDeadLocked(garbage);

    auto it = mByLegacy.find(legacyRaw);
    if (it != mByLegacy.end()) {
        if (it->second->matchesAlive(legacyRef)) {
            if (wasAlreadyRegistered != nullptr) {
                *wasAlreadyRegistered = (it->second->id() != 0);
            }
            return it->second;
        }
        eraseByLegacyLocked(it, garbage);
    }

    auto proxy = sp<ProxyAHandler>::make(legacyRaw, legacyRef);
    mByLegacy.emplace(legacyRaw, proxy);
    if (wasAlreadyRegistered != nullptr) {
        *wasAlreadyRegistered = false;
    }
    return proxy;
}

ALooper::handler_id ProxyRegistry::registerHandler(ALooper* looper,
                                                   const sp<AHandler>& handler) {
    if (looper == nullptr || handler == nullptr) {
        return getRealApi().registerHandler(looper, handler);
    }

    void* legacyRaw = handler.get();
    RefBase* legacyRef = asLegacyRef(legacyRaw);

    sp<ProxyAHandler> proxy;
    bool wasAlreadyRegistered = false;
    std::vector<sp<ProxyAHandler>> garbage;

    {
        std::lock_guard<std::mutex> lock(mMutex);
        proxy = acquireProxyLocked(legacyRaw, legacyRef, garbage, &wasAlreadyRegistered);
    }
    garbage.clear();

    const ALooper::handler_id id = getRealApi().registerHandler(looper, proxy);

    {
        std::lock_guard<std::mutex> lock(mMutex);
        auto it = mByLegacy.find(legacyRaw);
        if (it != mByLegacy.end() && it->second.get() == proxy.get()) {
            if (id > 0) {
                sp<RefBase> strong = proxy->promoteLegacy();
                if (strong.get() == legacyRaw) {
                    writeLegacyId(legacyRaw, id);
                }
                mIdToLegacy[id] = legacyRaw;
            } else if (!wasAlreadyRegistered && proxy->id() == 0) {
                garbage.push_back(std::move(it->second));
                mByLegacy.erase(it);
            }
        }
    }

    return id;
}

void ProxyRegistry::unregisterHandler(ALooper* looper, ALooper::handler_id handlerId) {
    sp<ProxyAHandler> held;
    void* legacyRaw = nullptr;

    {
        std::lock_guard<std::mutex> lock(mMutex);
        auto idIt = mIdToLegacy.find(handlerId);
        if (idIt != mIdToLegacy.end()) {
            legacyRaw = const_cast<void*>(idIt->second);
            mIdToLegacy.erase(idIt);

            auto it = mByLegacy.find(legacyRaw);
            if (it != mByLegacy.end() && it->second->id() == handlerId) {
                held = std::move(it->second);
                mByLegacy.erase(it);
            }
        }
    }

    if (held != nullptr && legacyRaw != nullptr) {
        sp<RefBase> strong = held->promoteLegacy();
        if (strong.get() == legacyRaw) {
            writeLegacyId(legacyRaw, 0);
        }
    }

    getRealApi().unregisterHandler(looper, handlerId);
}

sp<const AHandler> ProxyRegistry::resolveForMessage(const sp<const AHandler>& handler) {
    if (handler == nullptr) {
        return nullptr;
    }

    void* legacyRaw = const_cast<AHandler*>(handler.get());
    RefBase* legacyRef = asLegacyRef(legacyRaw);
    std::vector<sp<ProxyAHandler>> garbage;

    sp<ProxyAHandler> proxy;
    {
        std::lock_guard<std::mutex> lock(mMutex);
        proxy = acquireProxyLocked(legacyRaw, legacyRef, garbage, nullptr);
    }

    return proxy;
}

void ProxyRegistry::removeStale(const void* legacyRaw, const ProxyAHandler* proxy) {
    std::vector<sp<ProxyAHandler>> garbage;
    {
        std::lock_guard<std::mutex> lock(mMutex);
        auto it = mByLegacy.find(legacyRaw);
        if (it != mByLegacy.end() && it->second.get() == proxy) {
            eraseByLegacyLocked(it, garbage);
        }
    }
}

}  // namespace

extern "C" {

__attribute__((visibility("default"))) ALooper::handler_id
_ZN7android7ALooper15registerHandlerERKNS_2spINS_8AHandlerEEE(
        ALooper* looper, const sp<AHandler>& handler) {
    return getRegistry().registerHandler(looper, handler);
}

__attribute__((visibility("default"))) void _ZN7android7ALooper17unregisterHandlerEi(
        ALooper* looper, ALooper::handler_id handlerId) {
    getRegistry().unregisterHandler(looper, handlerId);
}

__attribute__((visibility("default"))) void*
_ZN7android8AMessageC1EjRKNS_2spIKNS_8AHandlerEEE(
        AMessage* self, uint32_t what, const sp<const AHandler>& handler) {
    const sp<const AHandler> proxy = getRegistry().resolveForMessage(handler);
    return getRealApi().amessageCtor(self, what, proxy);
}

__attribute__((visibility("default"))) void*
_ZN7android8AMessageC2EjRKNS_2spIKNS_8AHandlerEEE(
        AMessage* self, uint32_t what, const sp<const AHandler>& handler) {
    const sp<const AHandler> proxy = getRegistry().resolveForMessage(handler);
    return getRealApi().amessageCtor(self, what, proxy);
}

__attribute__((visibility("default"))) void
_ZN7android8AMessage9setTargetERKNS_2spIKNS_8AHandlerEEE(
        AMessage* self, const sp<const AHandler>& handler) {
    const sp<const AHandler> proxy = getRegistry().resolveForMessage(handler);
    getRealApi().amessageSetTarget(self, proxy);
}

}  // extern "C"
