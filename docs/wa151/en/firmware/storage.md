# Partitions and mounts

> [0700 checkout](../../../../README.md) · [Extraction](../../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[Contents](../README.md) · 2026-12-18

In the [0200 capture](../releases/0200-images.md), `mmcblk0` is the internal eMMC device with 61,079,552 KiB (58.25 GiB). Six pairs among the 25 GPT partitions form two sets of system images. The `boot0` and `boot1` areas lie outside GPT.

## Partition map for 0200

Names and numbers come from `by-name.txt`. Sizes come from `partitions.txt` and the dumps. Paired rows give the size of each copy.

| # | Name | MiB | Role |
| --- | --- | --- | --- |
| 1 | `gpt` | 16 | Service area labelled gpt |
| 2 | `env` | 16 | Boot state and slot variables |
| 3 | `panic` | 16 | Crash diagnostics¹ |
| 4 | `cali` | 16 | `/cali`, working calibration data |
| 5 | `cali_raw1` | 2 | Raw calibration data¹ |
| 6 | `factory_raw` | 2 | Raw factory data¹ |
| 7 | `factory` | 16 | `/factory_data`, factory data |
| 8/9 | `scp` / `scp_2` | 2 | E3 auxiliary firmware |
| 10/11 | `tos` / `tos_2` | 2 | Trusted environment |
| 12/13 | `normal` / `normal_2` | 32 | Linux boot image |
| 14/15 | `system` / `system_2` | 576 | `/system`, Android and DJI software |
| 16/17 | `vendor` / `vendor_2` | 456 | `/vendor`, hardware images, TAs, ML |
| 18/19 | `squashfs` / `squashfs_2` | 130 | Compressed filesystem, exposed via `ram0` at runtime |
| 20 | `cache` | 24 | `/cache`, temporary data |
| 21 | `nfz_data` | 64 | `/nfz_data`, writable zone data |
| 22 | `userdata` | 64 | `/data`, service and system state |
| 23 | `blackbox` | 9000 | `/blackbox`, logs and diagnostics |
| 24 | `reserve` | 5000 | Reserved space¹ |
| 25 | `media` | ≈43016 | `InternalStorage`, user recordings |
| boot0/1 | `bootarea` / `bootarea_2` | 4 | BLLK and M7FW |

¹ Inferred from the partition name. `media` is recorded as 44,048,364 KiB. DJI lists 42 GB for users. Partition boundaries, storage units and free space after formatting are distinct measures. [DJI](https://www.dji.com/uk/lito-x1/specs?set_region=GB)

## Slots and mounts in 0200

In `file_fstab_a`, `mmcblk0p14` and `mmcblk0p16` back `/system` and `/vendor`. `file_fstab_b` uses `p15` and `p17`. Both tables specify read-only ext4 with `wait,verify` for `/system` and `wait` for `/vendor`. The partition name list has no `boot_a/boot_b` pair.

`mounts.txt` records `/dev/block/dm-0` on `/system` and `mmcblk0p16` on `/vendor`. The latter agrees with slot A. `fstab.eagle3` defines the `/data`, `/blackbox`, `/cali`, `/cache`, `/factory_data` and `/nfz_data` mounts and the `InternalStorage` label.

The capture shows the `/squashfs/img` filesystem on `/dev/block/ram0`. `plt_squashfs_common.sh` mounts `ram0` when `/proc/squashfs_flag` exists. If the flag is missing or the mounted filesystem lacks the `system` directory, the script creates a link to `/system/`.

## Image sizes compared with 0200

For `0200` the files `system.img`, `vendor.img` and `squashfs.img` cover whole partitions. For `0300–0700` the files are reconstructed ext4 images and OTA SquashFS images. The superblock field `bytes_used` gives a comparable size for the compressed filesystem itself.

All six `squashfs.img` files begin with `SQFS`. The SquashFS 4.0 superblock marked `hsqs` starts at offset `0x2000` and `bytes_used` is at `0x2028` (64-bit little-endian). All sizes below are in bytes. The last column shows the change in `bytes_used` from `0200`.

| Release | system | vendor | squashfs | `bytes_used` | Change from 0200 |
| --- | --- | --- | --- | --- | --- |
| [0200](../releases/0200-images.md) | 603979776 | 478150656 | 136314880 | 79809288 | 0 |
| [0300](../releases/0300-images.md) | 603979776 | 478146560 | 79831040 | 79822061 | +12773 |
| [0400](../releases/0400-images.md) | 603979776 | 478146560 | 80388096 | 80377007 | +567719 |
| [0500](../releases/0500-images.md) | 603979776 | 478146560 | 80392192 | 80382464 | +573176 |
| [0600](../releases/0600-images.md) | 603979776 | 478150656 | 80392192 | 80380930 | +571642 |
| [0700](../releases/0700-images.md) | 603979776 | 478150656 | 80527360 | 80516810 | +707522 |

The compressed filesystem in the 0700 OTA squashfs.img ([extraction](../../../../UNPACK-EN.md#ota)) occupies 707,522 more bytes than in `0200`. The OTA file length includes its header and padding. The `0200` partition dump also covers the remaining space.

In `0300–0500`, `vendor.raw.img` is 4,096 bytes shorter than the `0200` partition. In the 0300 vendor.transfer.list and the next two releases the `zero` operation covers the last block via the range `[116735,116736)`. The [range checks](../evidence.md) account for this block. In `0600` and `0700` the file length again matches the `0200` partition size.

Across all six releases, the SHA-256 hashes of `fstab.eagle3` and `plt_squashfs_common.sh` match their `0200` counterparts. The slot A and slot B tables match the corresponding `0200` files in the two other available unpacked initramfs trees, `0600` and `0700`.

---

[Boot images and flight controller](boot.md) · [Services and files by function](files.md)
