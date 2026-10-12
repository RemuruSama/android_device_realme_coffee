#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

# Enable updating of APEXes
$(call inherit-product, $(SRC_TARGET_DIR)/product/updatable_apex.mk)

# A/B
$(call inherit-product, $(SRC_TARGET_DIR)/product/virtual_ab_ota.mk)

PRODUCT_PACKAGES += \
    android.hardware.boot@1.2-impl \
    android.hardware.boot@1.2-impl.recovery \
    android.hardware.boot@1.2-service

PRODUCT_PACKAGES += \
    update_engine \
    update_engine_sideload \
    update_verifier

AB_OTA_POSTINSTALL_CONFIG += \
    RUN_POSTINSTALL_system=true \
    POSTINSTALL_PATH_system=system/bin/otapreopt_script \
    FILESYSTEM_TYPE_system=ext4 \
    POSTINSTALL_OPTIONAL_system=true

AB_OTA_POSTINSTALL_CONFIG += \
    RUN_POSTINSTALL_vendor=true \
    POSTINSTALL_PATH_vendor=bin/checkpoint_gc \
    FILESYSTEM_TYPE_vendor=ext4 \
    POSTINSTALL_OPTIONAL_vendor=true

PRODUCT_PACKAGES += \
    checkpoint_gc \
    otapreopt_script

# API levels
PRODUCT_SHIPPING_API_LEVEL := 33

# CAS
TARGET_REQUIRES_HIDL_CAS_HAL := false
PRODUCT_PACKAGES := $(filter-out android.hardware.cas@1.2-service,$(PRODUCT_PACKAGES))
PRODUCT_PACKAGES_SHIPPING_API_LEVEL_33 := $(filter-out android.hardware.cas@1.2-service,$(PRODUCT_PACKAGES_SHIPPING_API_LEVEL_33))
PRODUCT_PACKAGES += \
    android.hardware.cas@1.2-service-lazy

# fastbootd
PRODUCT_PACKAGES += \
    android.hardware.fastboot@1.1-impl-mock \
    fastbootd

# Health
PRODUCT_PACKAGES += \
    android.hardware.health@2.1-impl \
    android.hardware.health@2.1-service

# NFC
PRODUCT_PACKAGES += \
    nqnfcinfo

# Kernel
PRODUCT_ENABLE_UFFD_GC := true

# Overlays
PRODUCT_ENFORCE_RRO_TARGETS := *

# Partitions
PRODUCT_USE_DYNAMIC_PARTITIONS := true

# Product characteristics
PRODUCT_CHARACTERISTICS := nosdcard

# Rootdir
PRODUCT_PACKAGES += \
    ftm_power_config.sh \
    init.at.class_main.sh \
    init.at.post_boot.sh \
    init.class_main.sh \
    init.crda.sh \
    init.kernel.post_boot-parrot.sh \
    init.kernel.post_boot-ravelin.sh \
    init.kernel.post_boot.sh \
    init.mdm.sh \
    init.qcom.class_core.sh \
    init.qcom.coex.sh \
    init.qcom.early_boot.sh \
    init.qcom.efs.sync.sh \
    init.qcom.post_boot.sh \
    init.qcom.sdio.sh \
    init.qcom.sensors.sh \
    init.qcom.sh \
    init.qcom.usb.sh \
    init.qti.display_boot.sh \
    init.qti.kernel.debug-parrot.sh \
    init.qti.kernel.debug-ravelin.sh \
    init.qti.kernel.debug.sh \
    init.qti.kernel.early_debug-parrot.sh \
    init.qti.kernel.early_debug.sh \
    init.qti.kernel.sh \
    init.qti.media.sh \
    init.qti.qcv.sh \
    init.qti.touch_boot.sh \
    init.qti.write.sh \
    onetracker_period.sh \
    qca6234-service.sh \
    vendor_modprobe.sh \

PRODUCT_PACKAGES += \
    fstab.qcom \
    init.at.qcom.rc \
    init.at.target.rc \
    init.oem_ftm.rc \
    init.qcom.factory.rc \
    init.qcom.rc \
    init.qcom.usb.rc \
    init.qti.kernel.rc \
    init.qti.ufs.rc \
    init.target.rc \
    init.wlan.qcom.rc \
    init.wlan.target.rc \
    vendor.oem_ftm.rc \
    vendor.oem_ftm_svc_disable.rc \
    init.recovery.qcom.rc \
    ueventd.qcom.rc

PRODUCT_COPY_FILES += \
    $(LOCAL_PATH)/rootdir/etc/fstab.qcom:$(TARGET_COPY_OUT_VENDOR_RAMDISK)/first_stage_ramdisk/fstab.qcom

# Atrace
PRODUCT_PACKAGES += \
    android.hardware.atrace@1.0-service

# Media
PRODUCT_PACKAGES += \
    android.hardware.media.omx@1.0-service

# Sensors
PRODUCT_PACKAGES += \
    android.hardware.sensors@2.1-service.multihal

# Vibrator
PRODUCT_PACKAGES += \
    vendor.qti.hardware.vibrator.service.oplus

# Wi-Fi
PRODUCT_PACKAGES += \
    hostapd \
    libwifi-hal-qcom \
    wpa_supplicant

# Compatibility symlinks for prebuilt vendor binaries
PRODUCT_PACKAGES += \
    android.frameworks.stats-V1-ndk_platform.so \
    android.hardware.biometrics.common-V1-ndk_platform.so \
    android.hardware.biometrics.face-V1-ndk_platform.so \
    android.hardware.biometrics.fingerprint-V1-ndk_platform.so \
    android.hardware.common-V2-ndk_platform.so \
    android.hardware.gnss-V1-ndk_platform.so \
    android.hardware.light-V1-ndk_platform.so \
    android.hardware.power-V1-ndk_platform.so \
    android.hardware.power.stats-V1-ndk_platform.so \
    android.hardware.security.keymint-V1-ndk_platform.so \
    android.hardware.security.secureclock-V1-ndk_platform.so \
    android.hardware.security.sharedsecret-V1-ndk_platform.so \
    vendor.oplus.hardware.biometrics.fingerprintpay-V1-ndk_platform.so \
    vendor.oplus.hardware.performance-V2-ndk_platform.so \
    vendor.oplus.hardware.touch-V2-ndk_platform.so \
    vendor.oplus.hardware.touch-V2-ndk_platform.lib32.so

# Soong namespaces
PRODUCT_SOONG_NAMESPACES += \
    $(LOCAL_PATH) \
    hardware/oplus \
    hardware/qcom-caf/wlan \
    hardware/qcom-caf/wlan/qcwcn

# Inherit the proprietary files
$(call inherit-product, vendor/oplus/ossi/ossi-vendor.mk)
