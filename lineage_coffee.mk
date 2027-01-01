#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

# Inherit from those products. Most specific first.
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Inherit from coffee device
$(call inherit-product, device/realme/coffee/device.mk)

# Inherit Dalvik heap configuration
$(call inherit-product, frameworks/native/build/phone-xhdpi-6144-dalvik-heap.mk)

# Lunaris-AOSP flags
TARGET_BOOT_ANIMATION_RES := 1080
TARGET_CUSTOM_UDFPS := true
WITH_GMS := true
WITH_PIXEL_LAUNCHER := true
USE_REALITY_ENGINE := true
SURFACE_FLINGER_BOOST := true
PRODUCT_MAINLINE_BLUETOOTH_SEPOLICY_DEV_CERTIFICATES := vendor/lineage-priv/keys

# Inherit some common Lineage stuff.
$(call inherit-product, vendor/lineage/config/common_full_phone.mk)

PRODUCT_DEVICE := coffee
PRODUCT_NAME := lineage_coffee
PRODUCT_BRAND := realme
PRODUCT_MODEL := RMX3840
PRODUCT_MANUFACTURER := realme

PRODUCT_GMS_CLIENTID_BASE := android-oppo

PRODUCT_BUILD_PROP_OVERRIDES += \
    BuildDesc="qssi-user 16 BP2A.250605.015 1789142515271 release-keys" \
    BuildFingerprint=realme/RMX3840/RE5C82L1:16/BP2A.250605.015/U.R4T2.317c902-babd36-c22659:user/release-keys \
    DeviceName=RE5C82L1 \
    DeviceProduct=RMX3840 \
    SystemDevice=RE5C82L1 \
    SystemName=RMX3840

$(call soong_config_set,surfaceflinger,frame_rate_category_high,120)
$(call soong_config_set,surfaceflinger,frame_rate_category_min,60)
