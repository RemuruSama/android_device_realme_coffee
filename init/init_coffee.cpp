/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

#include <android-base/properties.h>
#define _REALLY_INCLUDE_SYS__SYSTEM_PROPERTIES_H_
#include <sys/_system_properties.h>

#include <cstring>
#include <string>

#include "vendor_init.h"

namespace {

void PropertyOverride(const char* prop, const char* value, bool add = true) {
    prop_info* pi = const_cast<prop_info*>(__system_property_find(prop));
    if (pi != nullptr) {
        __system_property_update(pi, value, std::strlen(value));
    } else if (add) {
        __system_property_add(prop, std::strlen(prop), value, std::strlen(value));
    }
}

void SetVariantProps(const char* project_id, const char* display_full_id) {
    PropertyOverride("ro.separate.soft", project_id);
    PropertyOverride("ro.oplus.image.odm.type", project_id);
    PropertyOverride("ro.build.display.full_id", display_full_id);
    PropertyOverride("ro.vendor.oplus.market.name", "realme 12 Pro+ 5G");
}

}  // namespace

void vendor_load_properties() {
    const std::string prjname = android::base::GetProperty("ro.boot.prjname", "");

    if (prjname == "23611") {
        // CN variant (RMX3841)
        SetVariantProps("23611", "RMX3841_11_A.01_260912");
    } else if (prjname == "23682") {
        // IN variant (RMX3840)
        SetVariantProps("23682", "RMX3840_11_A.01_260912");
    } else {
        // Global/EU/RU variant (23683, RMX3840) and default fallback
        const char* effective_id = prjname.empty() ? "23683" : prjname.c_str();
        SetVariantProps(effective_id, "RMX3840_11_A.01_260912");
    }
}
