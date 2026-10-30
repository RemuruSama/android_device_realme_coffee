/*
 * Copyright (C) 2026 The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

#define LOG_TAG "vendor.dolby_sp.media.c2@1.0-service"

#include <android-base/logging.h>
#include <android/hardware/media/c2/1.0/IComponentStore.h>
#include <binder/ProcessState.h>
#include <codec2/hidl/1.0/ComponentStore.h>
#include <hidl/HidlTransportSupport.h>
#include <C2Component.h>

namespace android {
    std::shared_ptr<C2ComponentStore> GetCodec2DolbyComponentStore();
}

int main(int /* argc */, char** /* argv */) {
    using namespace ::android::hardware::media::c2::V1_0;

    android::ProcessState::initWithDriver("/dev/vndbinder");
    android::ProcessState::self()->startThreadPool();
    android::hardware::configureRpcThreadpool(8, true);

    std::shared_ptr<C2ComponentStore> store = android::GetCodec2DolbyComponentStore();
    if (!store) {
        LOG(ERROR) << "Cannot create Codec2 Dolby ComponentStore";
        return 1;
    }

    android::sp<IComponentStore> hidlStore =
        android::sp<utils::ComponentStore>::make(store);

    if (hidlStore->registerAsService("default1") != android::OK) {
        LOG(ERROR) << "Cannot register Codec2 Dolby IComponentStore default1 service";
        return 1;
    }

    LOG(INFO) << "Codec2 Dolby IComponentStore default1 service registered successfully";
    android::hardware::joinRpcThreadpool();
    return 0;
}
