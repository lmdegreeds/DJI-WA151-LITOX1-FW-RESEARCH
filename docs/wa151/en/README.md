# DJI Lito X1 firmware · WA151

> [0700 checkout](../../../README.md) · [Extraction](../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[WA151](../../WA151-ARCHITECTURE-2026-12-18.md) · 2026-12-18

## Baseline firmware 01.00.0200

[Package contents](releases/0200.md) · [Image catalogue](releases/0200-images.md) · [Programs and settings](releases/0200-files.md)

The reference is the original package and main-slot capture for `0200`, Android build `30090`. All five E3 boot images, five Sparrow2 streams, four trusted applications and 87 ML files are available. Identical decrypted copies of eight of the ten peripherals are available in `0500` and `0600`.

## Firmware image trees

[0200](firmware/0200-tree.md) · [0300](firmware/0300-tree.md) · [0400](firmware/0400-tree.md) · [0500](firmware/0500-tree.md) · [0600](firmware/0600-tree.md) · [0700](firmware/0700-tree.md)

Green checks mark available plaintext and blue half circles indicate partial coverage. The system tree for `0200` comes from a partition capture.

## Releases compared with 0200

[Compare six releases and see which plaintext images are available](versions.md)

| Release | System | Images and components | Files by function |
| --- | --- | --- | --- |
| [01.00.0200](releases/0200.md) | Partition capture | [Image catalogue](releases/0200-images.md) | [Programs and settings](releases/0200-files.md) |
| [01.00.0300](releases/0300.md) | Android BLOCK OTA | [Image catalogue](releases/0300-images.md) | [Programs and settings](releases/0300-files.md) |
| [01.00.0400](releases/0400.md) | Android BLOCK OTA | [Image catalogue](releases/0400-images.md) | [Programs and settings](releases/0400-files.md) |
| [01.00.0500](releases/0500.md) | Android BLOCK OTA | [Image catalogue](releases/0500-images.md) | [Programs and settings](releases/0500-files.md) |
| [01.00.0600](releases/0600.md) | Android BLOCK OTA | [Image catalogue](releases/0600-images.md) | [Programs and settings](releases/0600-files.md) |
| [01.00.0700](releases/0700.md) | Android BLOCK OTA | [Image catalogue](releases/0700-images.md) | [Programs and settings](releases/0700-files.md) |

## Available evidence for 0200

The package contains `wa151.cfg.sig` and 11 signed modules. The partition capture establishes the installed layout. No plaintext ZIP for `0200` is available. The [OTA chapter](firmware/package.md) uses the `0300` ZIP.

```text
01.00.0200
├── V01.00.0200_wa151_dji_system.bin
│   ├── wa151.cfg.sig → XML
│   ├── 0802 WA151_E3 · 00.10.05.31
│   ├── 1100 · 6 battery variants
│   ├── 1200 · mc01, mc02
│   └── 2603 · uc6580, bk1661
└── Partition capture
    ├── bootarea → BLLK + BLFA, M7FW + REC1
    ├── normal → Linux + initramfs + DTB
    ├── scp → BLM0
    ├── tos → LATF + TZOS
    ├── system → services and settings
    ├── vendor → Sparrow2, TAs, ML models
    └── squashfs → programs and libraries
```

## Handbook chapters

| Chapter | What it covers |
| --- | --- |
| [Update package and OTA](firmware/package.md) | Manifest, module variants and all 16 files in the OTA. |
| [Boot images and flight controller](firmware/boot.md) | Locations of the bootloader, M7FW, Linux kernel and trusted OS. |
| [Partitions and mounts](firmware/storage.md) | How update files map to slots and paths on a running system. |
| [Services and files by function](firmware/files.md) | Service startup, camera, data processing, connectivity and diagnostics. |
| [Sparrow2, Wi-Fi and Bluetooth](firmware/radio.md) | Modem images, calibration data and driver loading. |
| [Protected vendor file catalogue](firmware/vendor.md) | Paths, container types, sizes and digests for 109 files. |
| [Encryption, signing and trusted execution](security.md) | Roles of IMaH, AES, RSA, dm-verity and rollback protection. |
| [WA151 release differences](versions.md) | Package comparisons, plaintext coverage and SHA-256 digests. |
| [Sources and verification](evidence.md) | How to reproduce the checks using local files. |

## Reading the notation

`0200` stands for `01.00.0200`. Individual modules have their own versions. Paths beginning with `/` refer to the aircraft filesystem. Package files establish what shipped. The `0200` capture shows which services were running at the time. A program’s presence in the package alone cannot establish that it ran.

Links point to local project evidence or external sources.

---

[Update package and OTA](firmware/package.md)
