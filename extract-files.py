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
    'hardware/qcom-caf/sm8450',
    'hardware/qcom-caf/sm8450/audio',
    'hardware/qcom-caf/sm8450/data-ipa-cfg-mgr',
    'hardware/qcom-caf/wlan',
    'hardware/qcom-caf/wlan/qcwcn',
    'vendor/qcom/opensource/audio-hal/st-hal-ar-legacy',
    'vendor/qcom/opensource/commonsys/display',
    'vendor/qcom/opensource/commonsys-intf/display',
    'vendor/qcom/opensource/dataservices',
]

libs_ndk_platform = (
    'android.frameworks.stats-V1-ndk_platform',
    'android.hardware.biometrics.common-V1-ndk_platform',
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
    'odm/etc/camera/CameraHWConfiguration.config': blob_fixup()
        .regex_replace(
            'SystemCamera =  0;  0;  1;  1;  1;',
            'SystemCamera =  0;  0;  0;  0;  1;',
        ),
    'odm/etc/init/occe_create.rc': blob_fixup()
        .binary_regex_replace(
            rb'(?s)/\*.*?\*/\s*',
            b'# Copyright (C), Oplus\n\n',
        )
        .binary_regex_replace(
            rb'\nmkdir ',
            b'\n    mkdir ',
        ),
    'odm/bin/hw/android.hardware.power.stats-impl.oplus': blob_fixup()
        .replace_needed('android.hardware.power.stats-V1-ndk_platform.so', 'android.hardware.power.stats-V1-ndk.so'),
    'odm/bin/hw/vendor.oplus.hardware.biometrics.fingerprint@2.1-service_uff': blob_fixup()
        .replace_needed('android.hardware.biometrics.fingerprint-V1-ndk_platform.so', 'android.hardware.biometrics.fingerprint-V1-ndk.so')
        .replace_needed('android.hardware.biometrics.common-V1-ndk_platform.so', 'android.hardware.biometrics.common-V1-ndk.so')
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so')
        .add_needed('libshims_fingerprint.oplus.so')
        .add_needed('libshims_aidl_fingerprint_v1.oplus.so'),
    'odm/bin/hw/vendor.oplus.hardware.charger-V11-service': blob_fixup()
        .add_needed('libbase_shim.so'),
    (
        'vendor/lib/libmidasserviceintf_aidl.so',
        'vendor/lib64/libmidasserviceintf_aidl.so',
    ): blob_fixup()
        .replace_needed('android.frameworks.stats-V1-ndk_platform.so', 'android.frameworks.stats-V1-ndk.so'),
    (
        'odm/bin/hw/HbpCtrlClient',
        'odm/bin/hw/vendor-oplus-hardware-touch-V2-service',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.touch-V2-ndk_platform.so', 'vendor.oplus.hardware.touch-V2-ndk.so'),
    'odm/bin/touchDaemon': blob_fixup()
        .replace_needed('vendor.oplus.hardware.touch-V2-ndk_platform.so', 'vendor.oplus.hardware.touch-V2-ndk.so')
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    'odm/bin/hw/vendor.oplus.hardware.cryptoeng@1.0-service': blob_fixup()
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
        'vendor/bin/hw/vendor.qti.camera.provider@2.7-service_64',
        'vendor/bin/poweropt-service',
        'vendor/lib/camx.device@3.4-ext-impl.so',
        'vendor/lib/camx.device@3.5-ext-impl.so',
        'vendor/lib/camx.device@3.6-ext-impl.so',
        'vendor/lib/camx.provider@2.4-external.so',
        'vendor/lib/camx.provider@2.4-impl.so',
        'vendor/lib/camx.provider@2.4-legacy.so',
        'vendor/lib/camx.provider@2.5-external.so',
        'vendor/lib/camx.provider@2.5-legacy.so',
        'vendor/lib/camx.provider@2.6-legacy.so',
        'vendor/lib/camx.provider@2.7-legacy.so',
        'vendor/lib/libdpps.so',
        'vendor/lib/libgamepoweroptfeature.so',
        'vendor/lib/libpowercallback.so',
        'vendor/lib/libpowercore.so',
        'vendor/lib/libpsmoptfeature.so',
        'vendor/lib/libsnapdragoncolor-manager.so',
        'vendor/lib/libvendorscenariopoweroptfeature.so',
        'vendor/lib/libvideooptfeature.so',
        'vendor/lib64/camx.device@3.4-ext-impl.so',
        'vendor/lib64/camx.device@3.5-ext-impl.so',
        'vendor/lib64/camx.device@3.6-ext-impl.so',
        'vendor/lib64/camx.provider@2.4-external.so',
        'vendor/lib64/camx.provider@2.4-impl.so',
        'vendor/lib64/camx.provider@2.4-legacy.so',
        'vendor/lib64/camx.provider@2.5-external.so',
        'vendor/lib64/camx.provider@2.5-legacy.so',
        'vendor/lib64/camx.provider@2.6-legacy.so',
        'vendor/lib64/camx.provider@2.7-legacy.so',
        'vendor/lib64/libapengine.so',
        'vendor/lib64/libdpps.so',
        'vendor/lib64/libgamepoweroptfeature.so',
        'vendor/lib64/liblearningmodule.so',
        'vendor/lib64/libpowercallback.so',
        'vendor/lib64/libpowercore.so',
        'vendor/lib64/libpsmoptfeature.so',
        'vendor/lib64/libsnapdragoncolor-manager.so',
        'vendor/lib64/libstandbyfeature.so',
        'vendor/lib64/libvendorscenariopoweroptfeature.so',
        'vendor/lib64/libvideooptfeature.so',
    ): blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    (
        'vendor/bin/hw/android.hardware.gnss-aidl-service-qti',
        'vendor/lib/hw/android.hardware.gnss-aidl-impl-qti.so',
        'vendor/lib64/hw/android.hardware.gnss-aidl-impl-qti.so',
        'vendor/lib64/libgarden.so',
        'vendor/lib64/libgarden_haltests_e2e.so',
    ): blob_fixup()
        .replace_needed('android.hardware.gnss-V1-ndk_platform.so', 'android.hardware.gnss-V1-ndk.so'),
    'vendor/lib64/vendor.libdpmframework.so': blob_fixup()
        .add_needed('libhidlbase_shim.so'),
    (
        'vendor/bin/hw/android.hardware.security.keymint-service-qti',
        'vendor/lib/libqtikeymint.so',
        'vendor/lib64/libqtikeymint.so',
    ): blob_fixup()
        .add_needed('android.hardware.security.rkp-V3-ndk.so')
        .replace_needed('android.hardware.security.keymint-V1-ndk_platform.so', 'android.hardware.security.keymint-V1-ndk.so')
        .replace_needed('android.hardware.security.secureclock-V1-ndk_platform.so', 'android.hardware.security.secureclock-V1-ndk.so')
        .replace_needed('android.hardware.security.sharedsecret-V1-ndk_platform.so', 'android.hardware.security.sharedsecret-V1-ndk.so'),
    (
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
        .clear_symbol_version('remote_handle_close')
        .clear_symbol_version('remote_handle_invoke')
        .clear_symbol_version('remote_handle_open')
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
