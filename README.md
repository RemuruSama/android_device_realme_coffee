# Android device tree for realme 12 Pro+ 5G (`coffee` / `RMX3840`)

LineageOS 23.2 (Android 16) device configuration for **realme 12 Pro+ 5G** (`coffee`, Snapdragon 7s Gen 2 / `sm7435` / `parrot`).

## Device Specifications

| Feature | Specification |
| --- | --- |
| SoC | Qualcomm Snapdragon 7s Gen 2 (SM7435 / `parrot`) |
| CPU | 4× Cortex-A78 @ 2.4 GHz + 4× Cortex-A55 @ 1.95 GHz |
| GPU | Adreno 710 |
| Display | 6.7" AMOLED, 1080×2412, 120 Hz, optical UDFPS |
| Kernel | Inline OSS GKI (`kernel/realme/sm7435` + `kernel/realme/sm7435-modules`) |
| SELinux | Enforcing |

## Building

### 1. Initialize LineageOS 23.2 and add the local manifest

```bash
repo init -u https://github.com/LineageOS/android.git -b lineage-23.2 --git-lfs
git clone https://github.com/ortom-io/local_manifests -b lineage-23.2 .repo/local_manifests
repo sync -c --no-clone-bundle --no-tags -j$(nproc --all)
```

### 2. Extract proprietary vendor blobs

Proprietary OEM/Qualcomm binaries are **not** included in this repository. Extract them from a stock ColorOS / realme UI firmware dump (or directly from a device running stock firmware):

```bash
cd device/realme/coffee
./extract-files.py /path/to/stock/dump
```

### 3. Build LineageOS

```bash
source build/envsetup.sh
breakfast coffee
mka bacon
```

## Branches

- `lineage-23.2` — Main LineageOS 23.2 bring-up branch (inline OSS kernel, CAF HALs, SELinux enforcing)
- `kernel-bringup` — Inline OSS kernel and CAF migration history
- Historical bring-up branches (`master`, `rollback-working`, `stable-pre-fingerprint`, `wip-fingerprint`, `fix-modem-sensors`, `wip-latest`) are preserved for reference.

## License

This device tree is licensed under the **Apache License 2.0** (see [LICENSE](LICENSE)).
Kernel sources are licensed under **GNU GPLv2** in [`android_kernel_realme_sm7435`](https://github.com/ortom-io/android_kernel_realme_sm7435).
Proprietary vendor blobs remain the property of their respective copyright holders and must be extracted locally using `extract-files.py`.
