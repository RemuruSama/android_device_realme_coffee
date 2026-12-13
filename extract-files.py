#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

import sqlite3

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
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
    'device/realme/coffee',
    'hardware/oplus',
    'hardware/qcom-caf/sm8450/audio',
    'hardware/qcom-caf/wlan',
    'hardware/qcom-caf/wlan/qcwcn',
    'vendor/qcom/opensource/audio-hal/st-hal-ar-legacy',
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

def lib_fixup_wifi(lib: str, partition: str, *args, **kwargs):
    return '//hardware/qcom-caf/wlan/qcwcn:libwifi-hal-qcom'

def blob_fixup_qcril_db(ctx, file, file_path, *args, **kwargs):
    conn = sqlite3.connect(file_path)
    try:
        conn.execute(
            'UPDATE qcril_properties_table SET def_val="0" '
            'WHERE property="persist.vendor.radio.poweron_opt"'
        )
        conn.commit()
    finally:
        conn.close()

blob_fixups: blob_fixups_user_type = {
    'odm/etc/init/occe_create.rc': blob_fixup()
        .binary_regex_replace(
            rb'(?s)/\*.*?\*/\s*',
            b'# Copyright (C), Oplus\n\n',
        )
        .binary_regex_replace(
            rb'\nmkdir ',
            b'\n    mkdir ',
        ),
    'odm/etc/init/vendor-oplus-hardware-transmessage@1.0-service.rc': blob_fixup()
        .binary_regex_replace(
            rb'\s+interface vendor\.oplus\.hardware\.transmessage@1\.0::ITransmessge default\r?\n',
            b'\n',
        ),
    'odm/etc/init/virtualcameraprovider.rc': blob_fixup()
        .binary_regex_replace(
            rb'\s+interface vendor\.oplus\.hardware\.virtual_device\.camera\.manager@1\.0::IVirtualCameraManager default\r?\n',
            b'\n',
        ),
    'vendor/etc/init/vendor.qti.hardware.wifi.wifilearner@1.0-service.rc': blob_fixup()
        .binary_regex_replace(
            rb'\s+interface vendor\.qti\.hardware\.wifi\.wifilearner@1\.0::IWifiStats wifiStats\r?\n',
            b'\n',
        ),
    'odm/bin/hw/android.hardware.power.stats-impl.oplus': blob_fixup()
        .replace_needed('android.hardware.power.stats-V1-ndk_platform.so', 'android.hardware.power.stats-V1-ndk.so'),
    'odm/bin/hw/vendor-oplus-hardware-performance-V1-service': blob_fixup()
        .replace_needed('vendor.oplus.hardware.performance-V2-ndk_platform.so', 'vendor.oplus.hardware.performance-V2-ndk.so'),
    (
        'odm/bin/hw/vendor.oplus.hardware.biometrics.face@1.0-service',
        'vendor/bin/hw/android.hardware.biometrics.face@1.0-service.face',
    ): blob_fixup()
        .replace_needed('android.hardware.biometrics.face-V1-ndk_platform.so', 'android.hardware.biometrics.face-V1-ndk.so')
        .replace_needed('android.hardware.biometrics.common-V1-ndk_platform.so', 'android.hardware.biometrics.common-V1-ndk.so'),
    'odm/bin/hw/vendor.oplus.hardware.biometrics.fingerprint@2.1-service_uff': blob_fixup()
        .replace_needed('android.hardware.biometrics.fingerprint-V1-ndk_platform.so', 'android.hardware.biometrics.fingerprint-V1-ndk.so')
        .replace_needed('android.hardware.biometrics.common-V1-ndk_platform.so', 'android.hardware.biometrics.common-V1-ndk.so')
        .add_needed('libshims_fingerprint.oplus.so')
        .add_needed('libshims_aidl_fingerprint_v1.oplus.so'),
    (
        'vendor/bin/hw/qfp-daemon',
        'vendor/lib64/libqfp-service.so',
    ): blob_fixup()
        .replace_needed('android.hardware.biometrics.fingerprint-V1-ndk_platform.so', 'android.hardware.biometrics.fingerprint-V1-ndk.so')
        .replace_needed('android.hardware.biometrics.common-V1-ndk_platform.so', 'android.hardware.biometrics.common-V1-ndk.so'),
    (
        'odm/bin/hw/vendor.oplus.hardware.cammidasservice-V1-service',
        'odm/bin/hw/vendor.oplus.hardware.gameopt-service',
        'vendor/lib/libmidasserviceintf_aidl.so',
        'vendor/lib64/libmidasserviceintf_aidl.so',
    ): blob_fixup()
        .replace_needed('android.frameworks.stats-V1-ndk_platform.so', 'android.frameworks.stats-V1-ndk.so'),
    (
        'odm/bin/hw/HbpCtrlClient',
        'odm/bin/hw/vendor-oplus-hardware-touch-V2-service',
        'odm/bin/touchDaemon',
        'odm/bin/touchHidlTest',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.touch-V2-ndk_platform.so', 'vendor.oplus.hardware.touch-V2-ndk.so'),
    (
        'odm/bin/hw/vendor.oplus.hardware.biometrics.fingerprintpay@1.0-service',
        'odm/bin/hw/vendor.oplus.hardware.cryptoeng@1.0-service',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.biometrics.fingerprintpay-V1-ndk_platform.so', 'vendor.oplus.hardware.biometrics.fingerprintpay-V1-ndk.so'),
    (
        'odm/lib/libGaiaClient_vnd.so',
        'odm/lib64/libGaiaClient_vnd.so',
        'vendor/lib/libolc_vnd.so',
        'vendor/lib64/libolc_vnd.so',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.olc2-V2-ndk_platform.so', 'vendor.oplus.hardware.olc2-V2-ndk.so'),
    (
        'odm/lib/libdmtp.so',
        'odm/lib/libdmtpclient.so',
        'odm/lib64/libdmtp.so',
        'odm/lib64/libdmtpclient.so',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.communicationcenter-V2-ndk_platform.so', 'vendor.oplus.hardware.communicationcenter-V2-ndk.so'),
    (
        'odm/lib/libuahcore.so',
        'odm/lib64/libuahcore.so',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.urcc-V1-ndk_platform.so', 'vendor.oplus.hardware.urcc-V1-ndk.so'),
    'odm/lib64/liburcccore.so': blob_fixup()
        .replace_needed('android.frameworks.stats-V1-ndk_platform.so', 'android.frameworks.stats-V1-ndk.so')
        .replace_needed('vendor.oplus.hardware.urcc-V1-ndk_platform.so', 'vendor.oplus.hardware.urcc-V1-ndk.so'),
    (
        'odm/lib64/libqti-radio-service.so',
        'odm/lib64/libradio-service.so',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.subsys-V5-ndk_platform.so', 'vendor.oplus.hardware.subsys-V5-ndk.so')
        .replace_needed('vendor.oplus.hardware.subsys_radio-V9-ndk_platform.so', 'vendor.oplus.hardware.subsys_radio-V9-ndk.so'),
    (
        'odm/lib64/libqti-subsys-service.so',
        'odm/lib64/libsubsys-service.so',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.subsys-V5-ndk_platform.so', 'vendor.oplus.hardware.subsys-V5-ndk.so'),
    (
        'vendor/lib/libqcrilNr.so',
        'vendor/lib64/libqcrilNr.so',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.appradioaidl-V1-ndk_platform.so', 'vendor.oplus.hardware.appradioaidl-V1-ndk.so')
        .replace_needed('vendor.oplus.hardware.communicationcenter-V2-ndk_platform.so', 'vendor.oplus.hardware.communicationcenter-V2-ndk.so')
        .replace_needed('vendor.oplus.hardware.ims-V1-ndk_platform.so', 'vendor.oplus.hardware.ims-V1-ndk.so'),
    (
        'odm/lib/libAlgoProcess.so',
        'odm/lib64/libAlgoProcess.so',
    ): blob_fixup()
        .replace_needed('android.hardware.graphics.common-V2-ndk_platform.so', 'android.hardware.graphics.common-V2-ndk.so'),
    (
        'odm/lib/librkp_factory_extraction_tool.so',
        'odm/lib64/librkp_factory_extraction_tool.so',
    ): blob_fixup()
        .add_needed('android.hardware.security.rkp-V3-ndk.so')
        .replace_needed('android.hardware.security.keymint-V1-ndk_platform.so', 'android.hardware.security.keymint-V1-ndk.so'),
    (
        'vendor/bin/hw/android.hardware.gnss-aidl-service-qti',
        'vendor/lib/hw/android.hardware.gnss-aidl-impl-qti.so',
        'vendor/lib64/hw/android.hardware.gnss-aidl-impl-qti.so',
        'vendor/lib64/libgarden.so',
        'vendor/lib64/libgarden_haltests_e2e.so',
    ): blob_fixup()
        .replace_needed('android.hardware.gnss-V1-ndk_platform.so', 'android.hardware.gnss-V1-ndk.so'),
    'vendor/bin/hw/android.hardware.power-service': blob_fixup()
        .replace_needed('android.hardware.power-V1-ndk_platform.so', 'android.hardware.power-V1-ndk.so'),
    'vendor/lib64/vendor.libdpmframework.so': blob_fixup()
        .add_needed('libhidlbase_shim.so'),
    'vendor/bin/qguard': blob_fixup()
        .add_needed('libbase_shim.so'),
    'odm/bin/hw/vendor-oplus-hardware-performance-V1-service': blob_fixup()
        .add_needed('libprocessgroup_shim.so'),
    (
        'vendor/bin/hw/android.hardware.security.keymint-service-qti',
        'vendor/lib/libqtikeymint.so',
        'vendor/lib64/libqtikeymint.so',
    ): blob_fixup()
        .add_needed('android.hardware.security.rkp-V3-ndk.so')
        .replace_needed('android.hardware.security.keymint-V1-ndk_platform.so', 'android.hardware.security.keymint-V1-ndk.so')
        .replace_needed('android.hardware.security.secureclock-V1-ndk_platform.so', 'android.hardware.security.secureclock-V1-ndk.so')
        .replace_needed('android.hardware.security.sharedsecret-V1-ndk_platform.so', 'android.hardware.security.sharedsecret-V1-ndk.so'),
    'vendor/bin/hw/vendor.qti.hardware.lights.service': blob_fixup()
        .replace_needed('android.hardware.light-V1-ndk_platform.so', 'android.hardware.light-V1-ndk.so'),
    (
        'vendor/bin/hw/vendor.qti.hardware.display.composer-service',
        'vendor/lib/vendor.qti.hardware.display.config-V1-ndk_platform.so',
        'vendor/lib/vendor.qti.hardware.display.config-V2-ndk_platform.so',
        'vendor/lib/vendor.qti.hardware.display.config-V3-ndk_platform.so',
        'vendor/lib/vendor.qti.hardware.display.config-V4-ndk_platform.so',
        'vendor/lib/vendor.qti.hardware.display.config-V5-ndk_platform.so',
        'vendor/lib/vendor.qti.hardware.display.config-V6-ndk_platform.so',
        'vendor/lib/vendor.qti.hardware.display.config-V7-ndk_platform.so',
        'vendor/lib64/vendor.qti.hardware.display.config-V1-ndk_platform.so',
        'vendor/lib64/vendor.qti.hardware.display.config-V2-ndk_platform.so',
        'vendor/lib64/vendor.qti.hardware.display.config-V3-ndk_platform.so',
        'vendor/lib64/vendor.qti.hardware.display.config-V4-ndk_platform.so',
        'vendor/lib64/vendor.qti.hardware.display.config-V5-ndk_platform.so',
        'vendor/lib64/vendor.qti.hardware.display.config-V6-ndk_platform.so',
        'vendor/lib64/vendor.qti.hardware.display.config-V7-ndk_platform.so',
    ): blob_fixup()
        .replace_needed('android.hardware.common-V2-ndk_platform.so', 'android.hardware.common-V2-ndk.so'),
    (
        'odm/lib/libCOppLceTonemapAPI.so',
        'odm/lib64/libCOppLceTonemapAPI.so',
        'odm/lib64/libColorMark.so',
        'odm/lib64/libSuperRaw.so',
        'odm/lib64/libYTCommon.so',
        'odm/lib64/libaps_frame_registration.so',
        'odm/lib64/libyuv2.so',
    ): blob_fixup()
        .replace_needed('libstdc++.so', 'libstdc++_vendor.so'),
    (
        'odm/lib/libVDBlurless.so',
        'odm/lib/libVDSuperPhotoAPI.so',
        'odm/lib/libancbase_rt_fusion.so',
        'odm/lib64/aiframe/libaiboost_qnn_external_delegate.so',
        'odm/lib64/libImageWarpMask.so',
        'odm/lib64/libOPLUS_SCPortrait.so',
        'odm/lib64/libSnpeHta.so',
        'odm/lib64/libVDBlurless.so',
        'odm/lib64/libVDSuperPhotoAPI.so',
        'odm/lib64/libancbase_rt_fusion.so',
        'odm/lib64/libarcsoft_long_exposure_capture.so',
        'odm/lib64/libarcsoft_long_exposure_preview.so',
        'odm/lib64/libarcsoft_turbo_fusion_raw_grf.so',
        'odm/lib64/libarcsoft_videoautozoom.so',
        'odm/lib64/libportrait_repair_symbols_ppl3_ocl.so',
    ): blob_fixup()
        .fix_soname(),
    'odm/lib/libVDBlurlessAPI_v2.so': blob_fixup()
        .clear_symbol_version('remote_register_buf')
        .clear_symbol_version('remote_register_buf_attr'),
    (
        'vendor/etc/qcril_database/upgrade/config/10.0_config.sql',
        'vendor/etc/qcril_database/upgrade/config/11.0_config.sql',
    ): blob_fixup()
        .regex_replace(
            'UPDATE qcril_properties_table SET def_val="1" WHERE property="persist.vendor.radio.poweron_opt";',
            'UPDATE qcril_properties_table SET def_val="0" WHERE property="persist.vendor.radio.poweron_opt";',
        ),
    'vendor/etc/qcril_database/qcrilNr.db': blob_fixup()
        .call(blob_fixup_qcril_db, need_tmp_dir=False),
}

lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    libs_ndk_platform: lib_fixup_vendor,
    'libwifi-hal-qcom': lib_fixup_wifi,
    (
        'android.hardware.graphics.common-V2-ndk',
        'android.hardware.graphics.common-V2-ndk_platform',
        'android.media.audio.common.types-V2-cpp',
        'libmdnssd',
    ): lib_fixup_remove,
}

module = ExtractUtilsModule(
    'coffee',
    'realme',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
