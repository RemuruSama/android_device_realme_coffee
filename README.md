# Android device tree for the realme 12 Pro+ 5G (`coffee` / `RMX3840`)

LineageOS 23.2 (Android 16) device configuration for the **realme 12 Pro+ 5G** (`coffee`, Qualcomm Snapdragon 7s Gen 2 — `sm7435` / `parrot`).

## Device specifications

| Component | Specification |
| :-------- | :------------ |
| SoC | Qualcomm Snapdragon 7s Gen 2 (SM7435, `parrot`) |
| CPU | 4× Cortex-A78 @ 2.4 GHz + 4× Cortex-A55 @ 1.95 GHz |
| GPU | Adreno 710 |
| Display | 6.7-inch AMOLED, 1080 × 2412, 120 Hz, optical UDFPS |
| Kernel | Inline OSS GKI (`kernel/realme/sm7435` + `kernel/realme/sm7435-modules`) |
| SELinux | Enforcing |

## License

This device tree is licensed under the [Apache License 2.0](LICENSE).

Kernel sources are licensed under GNU GPLv2 in [`android_kernel_realme_sm7435`](https://github.com/ortom-io/android_kernel_realme_sm7435).

Proprietary vendor blobs remain the property of their respective copyright
holders and must be extracted locally using `extract-files.py`.
