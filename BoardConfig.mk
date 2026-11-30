#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

DEVICE_PATH := device/oplus/ossi

# A/B
AB_OTA_UPDATER := true
AB_OTA_PARTITIONS += \
    boot \
    dtbo \
    odm \
    product \
    recovery \
    system \
    system_ext \
    vbmeta \
    vendor \
    vendor_boot

# Architecture
TARGET_ARCH := arm64
TARGET_ARCH_VARIANT := armv8-2a-dotprod
TARGET_CPU_ABI := arm64-v8a
TARGET_CPU_ABI2 := 
TARGET_CPU_VARIANT := cortex-a76
TARGET_CPU_VARIANT_RUNTIME := cortex-a76

TARGET_2ND_ARCH := arm
TARGET_2ND_ARCH_VARIANT := armv8-2a
TARGET_2ND_CPU_ABI := armeabi-v7a
TARGET_2ND_CPU_ABI2 := armeabi
TARGET_2ND_CPU_VARIANT := cortex-a55
TARGET_2ND_CPU_VARIANT_RUNTIME := cortex-a55

# Bootloader
TARGET_BOOTLOADER_BOARD_NAME := parrot
TARGET_NO_BOOTLOADER := true

# Kernel
BOARD_BOOT_HEADER_VERSION := 4
BOARD_KERNEL_BASE := 0x00000000
BOARD_KERNEL_CMDLINE := video=vfb:640x400,bpp=32,memsize=3072000 printk.devkmsg=on
BOARD_BOOTCONFIG := \
    androidboot.hardware=qcom \
    androidboot.memcg=1 \
    androidboot.usbcontroller=a600000.dwc3 \
    androidboot.init_fatal_reboot_target=recovery \
    androidboot.first_stage_console=2 \
    androidboot.selinux=permissive
BOARD_KERNEL_PAGESIZE := 4096
BOARD_MKBOOTIMG_ARGS += --header_version $(BOARD_BOOT_HEADER_VERSION)
BOARD_KERNEL_IMAGE_NAME := Image
BOARD_INCLUDE_DTB_IN_BOOTIMG := true
BOARD_KERNEL_SEPARATED_DTBO := true
TARGET_KERNEL_CONFIG := gki_defconfig vendor/parrot_GKI.config
TARGET_KERNEL_SOURCE := kernel/oplus/ossi
TARGET_KERNEL_CLANG_PATH := $(abspath .)/prebuilts/clang/kernel/linux-x86/clang-r416183b
TARGET_KERNEL_LIBC_SYSROOT_USE := host
TARGET_KERNEL_ADDITIONAL_FLAGS := CHIPSET_COMPANY=QCOM CROSS_COMPILE=aarch64-linux-gnu-
BOARD_USES_QCOM_MERGE_DTBS_SCRIPT := true
TARGET_MERGE_DTBS_WILDCARD := parrot
TARGET_MERGE_DTBOS_WILDCARD := coffee-23611-parrot-overlay*

TARGET_KERNEL_EXT_MODULE_ROOT := kernel/oplus/ossi-vendor
TARGET_KERNEL_EXT_MODULES := \
    vendor/oplus/kernel/cpu/thermal/horae_shell_temp \
    vendor/oplus/kernel/wifi/oplus_wificapcenter \
    vendor/qcom/opensource/mmrm-driver \
    vendor/qcom/opensource/camera-kernel \
    vendor/qcom/opensource/datarmnet/core \
    vendor/qcom/opensource/datarmnet-ext/shs \
    vendor/qcom/opensource/video-driver \
    vendor/qcom/opensource/display-drivers \
    vendor/oplus/kernel/explorer \
    vendor/qcom/opensource/audio-kernel \
    vendor/qcom/opensource/dataipa/drivers/platform/msm \
    vendor/qcom/opensource/datarmnet-ext/aps \
    vendor/qcom/opensource/datarmnet-ext/offload \
    vendor/qcom/opensource/datarmnet-ext/perf \
    vendor/qcom/opensource/datarmnet-ext/perf_tether \
    vendor/qcom/opensource/datarmnet-ext/sch \
    vendor/qcom/opensource/datarmnet-ext/wlan \
    vendor/qcom/opensource/wlan/qcacld-3.0 \
    vendor/oplus/kernel/cpu/detection \
    vendor/oplus/kernel/cpu/game_opt \
    vendor/oplus/kernel/cpu/sched/task_cpustats \
    vendor/oplus/kernel/cpu/sched/task_load \
    vendor/oplus/kernel/cpu/thermal/oplus_ipa_thermal \
    vendor/oplus/kernel/framework_stability/oplus_stability_helper \
    vendor/oplus/kernel/hans \
    vendor/oplus/kernel/mm/gloom \
    vendor/oplus/kernel/mm/memleak_detect \
    vendor/oplus/kernel/network/data_module \
    vendor/oplus/kernel/network/linkpower_module \
    vendor/oplus/kernel/network/oplus_apps_monitor \
    vendor/oplus/kernel/network/oplus_dns_hook \
    vendor/oplus/kernel/network/oplus_game_first \
    vendor/oplus/kernel/network/oplus_network_tuning \
    vendor/oplus/kernel/network/oplus_qr_scan \
    vendor/oplus/kernel/network/oplus_score \
    vendor/oplus/kernel/network/oplus_stats_calc \
    vendor/oplus/kernel/secureguard/gki2.0/rootguard \
    vendor/oplus/kernel/wifi/oplus_connectivity_routerboost \
    vendor/oplus/kernel/wifi/oplus_connectivity_sla \
    vendor/oplus/kernel/wifi/oplus_wifi_wsa \
    vendor/oplus/secure/common/bsp/drivers/oplus_secure_common

TARGET_MODULE_ALIASES := qca6750.ko:qca_cld3_qca6750.ko

# Kernel - prebuilt toggle (leave empty/unset to build inline from source)
TARGET_FORCE_PREBUILT_KERNEL :=
ifeq ($(TARGET_FORCE_PREBUILT_KERNEL),true)
TARGET_PREBUILT_KERNEL := $(DEVICE_PATH)/prebuilts/kernel
TARGET_PREBUILT_DTB := $(DEVICE_PATH)/prebuilts/dtb.img
BOARD_MKBOOTIMG_ARGS += --dtb $(TARGET_PREBUILT_DTB)
BOARD_INCLUDE_DTB_IN_BOOTIMG := 
BOARD_PREBUILT_DTBOIMAGE := $(DEVICE_PATH)/prebuilts/dtbo.img
BOARD_KERNEL_SEPARATED_DTBO := 

# Kernel modules (prebuilt)
RAMDISK_MODULES_PATH := $(DEVICE_PATH)/prebuilts/modules/vendor_ramdisk
VENDORDLKM_MODULES_PATH := $(DEVICE_PATH)/prebuilts/modules/vendor_dlkm

BOARD_VENDOR_RAMDISK_KERNEL_MODULES := $(wildcard $(RAMDISK_MODULES_PATH)/*.ko)
BOARD_VENDOR_RAMDISK_KERNEL_MODULES_LOAD := $(patsubst %,$(RAMDISK_MODULES_PATH)/%,$(shell cat $(RAMDISK_MODULES_PATH)/modules.load))
BOARD_VENDOR_RAMDISK_RECOVERY_KERNEL_MODULES_LOAD := $(patsubst %,$(RAMDISK_MODULES_PATH)/%,$(shell cat $(RAMDISK_MODULES_PATH)/modules.load.recovery))
BOARD_VENDOR_RAMDISK_KERNEL_MODULES_BLOCKLIST_FILE := $(RAMDISK_MODULES_PATH)/modules.blocklist

BOARD_VENDOR_KERNEL_MODULES := $(wildcard $(VENDORDLKM_MODULES_PATH)/*.ko)
BOARD_VENDOR_KERNEL_MODULES_LOAD := $(patsubst %,$(VENDORDLKM_MODULES_PATH)/%,$(shell cat $(VENDORDLKM_MODULES_PATH)/modules.load))
BOARD_VENDOR_KERNEL_MODULES_BLOCKLIST_FILE := $(VENDORDLKM_MODULES_PATH)/modules.blocklist
else
# Kernel modules (built inline)
MODULES_CONFIG_PATH := $(DEVICE_PATH)/configs/modules
TARGET_AUTO_COLLECT_KERNEL_MODULE_DEPS := true

BOOT_KERNEL_MODULES := $(shell cat $(MODULES_CONFIG_PATH)/modules.load.vendor_boot)
RECOVERY_KERNEL_MODULES := $(shell cat $(MODULES_CONFIG_PATH)/modules.load.recovery)

BOARD_VENDOR_RAMDISK_KERNEL_MODULES_LOAD := $(shell cat $(MODULES_CONFIG_PATH)/modules.load.vendor_boot)
BOARD_RECOVERY_KERNEL_MODULES_LOAD := $(shell cat $(MODULES_CONFIG_PATH)/modules.load.recovery)
BOARD_VENDOR_KERNEL_MODULES_LOAD := $(shell cat $(MODULES_CONFIG_PATH)/modules.load)

BOARD_VENDOR_RAMDISK_KERNEL_MODULES_BLOCKLIST_FILE := $(MODULES_CONFIG_PATH)/modules.blocklist
BOARD_VENDOR_KERNEL_MODULES_BLOCKLIST_FILE := $(MODULES_CONFIG_PATH)/modules.blocklist
endif

# Partitions
BOARD_FLASH_BLOCK_SIZE := 262144 # (BOARD_KERNEL_PAGESIZE * 64)
BOARD_BOOTIMAGE_PARTITION_SIZE := 201326592
BOARD_DTBOIMG_PARTITION_SIZE := 25165824
BOARD_RECOVERYIMAGE_PARTITION_SIZE := 104857600
BOARD_VENDOR_BOOTIMAGE_PARTITION_SIZE := 201326592
BOARD_SUPER_PARTITION_SIZE := 13958643712
BOARD_SUPER_PARTITION_GROUPS := qti_dynamic_partitions
BOARD_QTI_DYNAMIC_PARTITIONS_PARTITION_LIST := \
    odm \
    product \
    system \
    system_ext \
    vendor
BOARD_QTI_DYNAMIC_PARTITIONS_SIZE := 13954449408

BOARD_SYSTEMIMAGE_FILE_SYSTEM_TYPE := erofs
BOARD_USES_METADATA_PARTITION := true

BOARD_USES_VENDORIMAGE := true
BOARD_VENDORIMAGE_FILE_SYSTEM_TYPE := erofs
TARGET_COPY_OUT_VENDOR := vendor

BOARD_USES_PRODUCTIMAGE := true
BOARD_PRODUCTIMAGE_FILE_SYSTEM_TYPE := erofs
TARGET_COPY_OUT_PRODUCT := product

BOARD_USES_SYSTEM_EXTIMAGE := true
BOARD_SYSTEM_EXTIMAGE_FILE_SYSTEM_TYPE := erofs
TARGET_COPY_OUT_SYSTEM_EXT := system_ext

BOARD_USES_ODMIMAGE := true
BOARD_ODMIMAGE_FILE_SYSTEM_TYPE := erofs
TARGET_COPY_OUT_ODM := odm

# Platform
TARGET_BOARD_PLATFORM := parrot

# Properties
TARGET_SYSTEM_PROP += $(DEVICE_PATH)/system.prop
TARGET_VENDOR_PROP += $(DEVICE_PATH)/vendor.prop
TARGET_PRODUCT_PROP += $(DEVICE_PATH)/product.prop
TARGET_SYSTEM_EXT_PROP += $(DEVICE_PATH)/system_ext.prop
TARGET_ODM_PROP += $(DEVICE_PATH)/odm.prop

# Recovery
BOARD_EXCLUDE_KERNEL_FROM_RECOVERY_IMAGE := true
BOARD_RAMDISK_USE_LZ4 := true
TARGET_RECOVERY_FSTAB := $(DEVICE_PATH)/rootdir/etc/fstab.qcom
TARGET_RECOVERY_PIXEL_FORMAT := RGBX_8888
TARGET_USERIMAGES_USE_EXT4 := true
TARGET_USERIMAGES_USE_F2FS := true

# Security patch level
VENDOR_SECURITY_PATCH := 2026-09-01

# Verified Boot
BOARD_AVB_ENABLE := true
BOARD_AVB_MAKE_VBMETA_IMAGE_ARGS += --flags 3
BOARD_AVB_BOOT_KEY_PATH := external/avb/test/data/testkey_rsa4096.pem
BOARD_AVB_BOOT_ALGORITHM := SHA256_RSA4096
BOARD_AVB_BOOT_ROLLBACK_INDEX := 1
BOARD_AVB_BOOT_ROLLBACK_INDEX_LOCATION := 4
BOARD_AVB_DTBO_KEY_PATH := external/avb/test/data/testkey_rsa4096.pem
BOARD_AVB_DTBO_ALGORITHM := SHA256_RSA4096
BOARD_AVB_DTBO_ROLLBACK_INDEX := 1
BOARD_AVB_DTBO_ROLLBACK_INDEX_LOCATION := 3
BOARD_AVB_RECOVERY_KEY_PATH := external/avb/test/data/testkey_rsa4096.pem
BOARD_AVB_RECOVERY_ALGORITHM := SHA256_RSA4096
BOARD_AVB_RECOVERY_ROLLBACK_INDEX := 1
BOARD_AVB_RECOVERY_ROLLBACK_INDEX_LOCATION := 1
BOARD_AVB_VENDOR_BOOT_KEY_PATH := external/avb/test/data/testkey_rsa4096.pem
BOARD_AVB_VENDOR_BOOT_ALGORITHM := SHA256_RSA4096
BOARD_AVB_VENDOR_BOOT_ROLLBACK_INDEX := 1
BOARD_AVB_VENDOR_BOOT_ROLLBACK_INDEX_LOCATION := 6

# VINTF
DEVICE_MANIFEST_FILE += $(DEVICE_PATH)/manifest.xml
DEVICE_FRAMEWORK_COMPATIBILITY_MATRIX_FILE += \
    hardware/oplus/vintf/device_framework_matrix.xml \
    hardware/qcom-caf/common/vendor_framework_compatibility_matrix.xml \
    $(DEVICE_PATH)/framework_compatibility_matrix.xml

# File systems
TARGET_FS_CONFIG_GEN += $(DEVICE_PATH)/config.fs

# HIDL
TARGET_REQUIRES_HIDL_CAS_HAL := false

# Audio (OSS QCOM AudioReach + SoundTrigger HAL)
USE_XML_AUDIO_POLICY_CONF := 1
$(call soong_config_set_bool,android_hardware_audio,run_64bit,true)
$(call soong_config_set,qtiaudio,feature_disabled_dts_eagle,true)
$(call soong_config_set,qtiaudio,feature_gef_support,true)
$(call soong_config_set,qtiaudio,feature_gki,true)
$(call soong_config_set,qtiaudio,feature_hal_v7,true)
$(call soong_config_set,qtiaudio,feature_instance_id,true)
$(call soong_config_set,qtiaudio,feature_mcs,false)
$(call soong_config_set,qtiaudio,feature_pal_hidl,true)
$(call soong_config_set,qtiaudio,feature_sound_trigger,true)
$(call soong_config_set,qtiaudio,feature_sva_multi_stage,true)
$(call soong_config_set,qtiaudio,legacy_headers_namespace,hardware/qcom-caf/sm8450/audio)
$(call soong_config_set,qtiaudio,legacy_libarpal_namespace,hardware/qcom-caf/sm8450/audio)

# SurfaceFlinger
$(call soong_config_set,surfaceflinger,udfps_lib,//hardware/oplus:libudfps_extension.oplus)

# LiveDisplay
$(call soong_config_set_bool,OPLUS_LINEAGE_LIVEDISPLAY_HAL,ENABLE_AF,true)

# Touch
$(call soong_config_set_bool,OPLUS_LINEAGE_TOUCH_HAL,ENABLE_TG,true)

# Omit QTI perfd dlopen/dlsym UAH hooks so libqti-perfd uses native QTI sysfs perflock
$(call soong_config_set_bool,OPLUS_UAH_CLIENT,OMIT_PERFD_HOOKS,true)

# Wi-Fi
BOARD_WLAN_DEVICE := qcwcn
BOARD_HOSTAPD_DRIVER := NL80211
BOARD_HOSTAPD_PRIVATE_LIB := lib_driver_cmd_$(BOARD_WLAN_DEVICE)
BOARD_WPA_SUPPLICANT_DRIVER := NL80211
BOARD_WPA_SUPPLICANT_PRIVATE_LIB := lib_driver_cmd_$(BOARD_WLAN_DEVICE)
WIFI_DRIVER_DEFAULT := qca_cld3
WIFI_DRIVER_STATE_CTRL_PARAM := "/dev/wlan"
WIFI_DRIVER_STATE_ON := "ON"
WIFI_DRIVER_STATE_OFF := "OFF"
WIFI_HIDL_FEATURE_DUAL_INTERFACE := true
WIFI_FEATURE_HOSTAPD_11AX := true
WIFI_FEATURE_SUPPLICANT_11AX := true

# SEPolicy
BOARD_VENDOR_SEPOLICY_DIRS += $(DEVICE_PATH)/sepolicy/vendor
include device/qcom/sepolicy_vndr/SEPolicy.mk
include hardware/oplus/sepolicy/qti/SEPolicy.mk

# Inherit the proprietary files
include vendor/oplus/ossi/BoardConfigVendor.mk
