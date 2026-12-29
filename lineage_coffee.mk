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




# Inline MindTheGapps (LineageOS 24 / Android 17)
WITH_GAPPS ?= false
ifeq ($(WITH_GAPPS),true)
$(call inherit-product-if-exists, vendor/gapps/arm64/arm64-vendor.mk)
endif
