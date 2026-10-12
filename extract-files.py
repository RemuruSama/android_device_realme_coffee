#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_lib import (
    lib_fixup_remove,
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/oplus/ossi',
    'hardware/oplus',
    'hardware/qcom-caf/wlan',
    'hardware/qcom-caf/wlan/qcwcn',
]

libs_ndk_platform = (
    'android.frameworks.stats-V1-ndk_platform',
    'android.hardware.biometrics.common-V1-ndk_platform',
    'android.hardware.biometrics.face-V1-ndk_platform',
    'android.hardware.biometrics.fingerprint-V1-ndk_platform',
    'android.hardware.common-V2-ndk_platform',
    'android.hardware.gnss-V1-ndk_platform',
    'android.hardware.light-V1-ndk_platform',
    'android.hardware.power-V1-ndk_platform',
    'android.hardware.power.stats-V1-ndk_platform',
    'android.hardware.security.keymint-V1-ndk_platform',
    'android.hardware.security.secureclock-V1-ndk_platform',
    'android.hardware.security.sharedsecret-V1-ndk_platform',
    'android.hardware.vibrator-V2-ndk_platform',
    'android.system.keystore2-V1-ndk_platform',
    'vendor.oplus.hardware.appradioaidl-V1-ndk_platform',
    'vendor.oplus.hardware.biometrics.fingerprintpay-V1-ndk_platform',
    'vendor.oplus.hardware.communicationcenter-V2-ndk_platform',
    'vendor.oplus.hardware.ims-V1-ndk_platform',
    'vendor.oplus.hardware.olc2-V2-ndk_platform',
    'vendor.oplus.hardware.performance-V2-ndk_platform',
    'vendor.oplus.hardware.subsys-V5-ndk_platform',
    'vendor.oplus.hardware.subsys_radio-V9-ndk_platform',
    'vendor.oplus.hardware.touch-V2-ndk_platform',
    'vendor.oplus.hardware.urcc-V1-ndk_platform',
)

def lib_fixup_vendor(lib: str, partition: str, *args, **kwargs):
    return lib.removesuffix('_platform')

lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    libs_ndk_platform: lib_fixup_vendor,
    (
        'android.hardware.graphics.common-V2-ndk',
        'android.hardware.graphics.common-V2-ndk_platform',
        'libstdc++',
    ): lib_fixup_remove,
}

module = ExtractUtilsModule(
    'ossi',
    'oplus',
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
