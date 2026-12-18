# From package to OTA

> [0700 checkout](../../../../README.md) · [Extraction](../../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[Contents](../README.md) · 2026-12-18

All six original packages in `0200–0700` are tar archives with 12 members each, `wa151.cfg.sig` and 11 modules. The manifest has a 224-byte header and a 384-byte signature. Its plaintext XML starts at byte 608 and lists each module's type, version, filename, size and MD5.

**Manifests and changes by release**

[0200](../releases/0200.md) · [0300](../releases/0300.md) · [0400](../releases/0400.md) · [0500](../releases/0500.md) · [0600](../releases/0600.md) · [0700](../releases/0700.md)

The 0200 package is the reference. The signed `0802` and a capture of the installed partitions are available. The first preserved plaintext ZIP is from `0300`.

The main `0802` module has role `WA151_E3` and `is_upgrade_center=true`. Its handler is `libeagle_md_up.so`. Other modules use `libstandard_md_up.so`. The `com_prama1` field gives a communications address that can differ from the module number. For `0802` it is `0x0801`.

## Package 0200

Matching files in other releases provide plaintext for 8 of 10 peripherals. Full plaintext digests appear in the [0200 catalogue](../releases/0200-images.md). Neither `0200` GNSS variant has a confirmed match.

| ID and type | Role | Version | Bytes .sig | Plaintext | Source |
| --- | --- | --- | --- | --- | --- |
| 0802 | WA151_E3 | 00.10.05.31 | 635954400 | — | — |
| 1200 mc01 | ESC0 | 01.78.00.04 | 64768 | [mc01.out](../../../../firmware/0700/modules/mc01.out) | [0500](../releases/0500-images.md) |
| 1200 mc02 | ESC0 | 01.78.01.14 | 85408 | [mc02.out](../../../../firmware/0700/modules/mc02.out) | [0600](../releases/0600-images.md) |
| 1100 B38P | Battery | 97.00.01.26 | 209312 | `b38p.out` | [0600](../releases/0600-images.md) |
| 1100 B39P | Battery | 98.00.01.26 | 210528 | `B39P.out` | [0600](../releases/0600-images.md) |
| 1100 B38K | Battery | 97.00.05.26 | 209312 | `B38K.out` | [0600](../releases/0600-images.md) |
| 1100 B39K | Battery | 98.00.05.26 | 210560 | `B39K.out` | [0600](../releases/0600-images.md) |
| 1100 BTPP | Battery | 05.00.01.26 | 211488 | `BTPP.out` | [0600](../releases/0600-images.md) |
| 1100 BTPK | Battery | 05.00.05.26 | 211488 | `BTPK.out` | [0600](../releases/0600-images.md) |
| 2603 uc6580 | GNSS | 00.01.05.65 | 435200 | — | — |
| 2603 bk1661 | GNSS | 05.26.15.06 | 2097792 | — | — |

The manifest lists six battery firmware variants under `1100` and two motor controller variants under `1200`. Both `2603` files specify `name=GNSS` and `support_multi_hw=true`. The module ID identifies the role and the `type` field distinguishes variants.

## First available ZIP · 0300

The [0300 OTA](../releases/0300.md) contains 16 entries. ZIP entry sizes for `0200` are unknown.

| Archive path | Uncompressed bytes | Role |
| --- | --- | --- |
| `system.patch.dat` | 0 | Empty patch placeholder |
| `vendor.patch.dat` | 0 | Empty patch placeholder |
| `META-INF/com/android/metadata` | 298 | BLOCK type and target build |
| `META-INF/com/google/android/update-binary` | 1778160 | Update executable |
| `META-INF/com/google/android/updater-script` | 4647 | Checks and update instructions |
| `bootarea.img` | 3332544 | Bootloader and flight firmware |
| `compatibility.zip` | 4825 | Compatibility metadata |
| `normal.img` | 21546016 | Linux, early filesystem and device trees |
| `scp.img` | 119616 | E3 subsystem processor |
| `squashfs.img` | 79831040 | Compressed application and library filesystem |
| `system.new.dat.br` | 186267451 | New partition blocks, Brotli |
| `system.transfer.list` | 2664 | Block range operation list |
| `tos.img` | 570016 | Trusted software |
| `vendor.new.dat.br` | 345632261 | New partition blocks, Brotli |
| `vendor.transfer.list` | 626 | Block range operation list |
| `META-INF/com/android/otacert` | 1383 | OTA certificate |

`updater-script` checks `eagle3_wa151`. For `system` and `vendor` it describes block updates under `/dev/block/mirror/*_2` and verifies SHA-1 over ranges. The `*.raw.img` files and `unpacked_*` directories are local reconstructions. `bootloader.img` and `m7firmware.img` come from `bootarea.img`. None of those derived files are among the 16 ZIP members.

**Local evidence**<br>
0200 · tar · `plt_upgrade.rc` · `upgrade.json` · 0300 · extracted

---

[Contents](../README.md) · [Boot images and flight controller](boot.md)
