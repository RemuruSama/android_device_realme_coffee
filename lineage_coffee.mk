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

# Enable insecure ADB during bringup/debugging
WITH_ADB_INSECURE := true

# Inherit some common Lineage stuff.
$(call inherit-product, vendor/lineage/config/common_full_phone.mk)

PRODUCT_DEVICE := coffee
PRODUCT_NAME := lineage_coffee
PRODUCT_BRAND := realme
PRODUCT_MODEL := realme 12 Pro+ 5G
PRODUCT_MANUFACTURER := realme

PRODUCT_GMS_CLIENTID_BASE := android-oppo

PRODUCT_BUILD_PROP_OVERRIDES += \
    BuildDesc="RMX3840RU-user 16 BP2A.250605.015 U.317c902-babd36-c2265b release-keys" \
    BuildFingerprint=realme/RMX3840RU/RE5C82L1:16/BP2A.250605.015/U.317c902-babd36-c2265b:user/release-keys

# Enable ADB debugging by default
PRODUCT_SYSTEM_DEFAULT_PROPERTIES += \
    persist.sys.usb.config=adb \
    ro.adb.secure=0 \
    ro.adb.secure.recovery=0



