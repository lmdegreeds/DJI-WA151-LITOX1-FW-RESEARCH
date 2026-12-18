# Boot images and flight controller

> [0700 checkout](../../../../README.md) · [Extraction](../../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[Contents](../README.md) · 2026-12-18

In the [0200 capture](../releases/0200-images.md), the flight program shares the eMMC boot area with the bootloader. Linux and its initial filesystem reside in the `normal` partition. The images alone cannot establish the Boot ROM verification sequence.

## Five E3 containers in 0200

The table lists lengths in bytes. The IMaH column includes the header, signature and aligned payload. The last column links to the plaintext payload. All five containers specify `PRAK/STBE`, a 384-byte signature and `anti_version=0`.

| Dump | Offset | IMaH | Header | Chunks | Plaintext copy |
| --- | --- | --- | --- | --- | --- |
| `bootarea.img` | `0x400` | 238112 | 256 | BLLK + BLFA | `bootloader_0200.bin` |
| `bootarea.img` | `0x150000` | 1956672 | 256 | M7FW + REC1 | `m7firmware_0200.bin` |
| `normal.img` | `0x0` | 21546016 | 896 | KERN, KN01…17, LRFS, LDTB, DTB2, DTB3 | `normal_0200.bin` |
| `tos.img` | `0x0` | 570016 | 256 | LATF + TZOS | `tos_0200.bin` |
| `scp.img` | `0x0` | 119616 | 224 | BLM0 | `scp_0200.bin` |

The `0200` dumps cover entire partitions. For instance, in the 4,194,304-byte `bootarea.img`, the second container ends at byte offset 3,332,928. Some trailing bytes are nonzero. To compare containers, the [image catalogue](../releases/0200-images.md) shows SHA-256 prefixes calculated over the exact IMaH extents.

## Bootloader and flight program in 0200

The first container holds `BLLK.bin` and a 128-byte `BLFA` chunk. The second has 1,956,032 bytes after its header and signature. `M7FW.bin` occupies 1,562,761 bytes and `REC1.bin` takes 393,232 bytes. Alignment accounts for the remaining 39 bytes.

M7FW contains ARMv7E-M Thumb-2 flight controller code, interrupt vectors, a module table and parameters. It processes inertial data and runs flight logic. Some REC1 records have been parsed. The remaining data is only partly understood.

## Kernel and initial filesystem in 0200

The eighteen `KERN` and `KN01…KN17` chunks form an 18,024,456-byte `kernel.Image`. The kernel itself, the uname capture and the `vermagic` strings of all 53 kernel modules agree on version `5.4.123-rt59-gdbe967c67a62-dirty-ab30090`. The suffix `30090` matches the Android build.

The `LRFS` chunk holds the initial filesystem. `init.rc` defines early startup actions. The `file_fstab_a/b` files map slots to [partitions](storage.md). Mounting makes the service definitions available. `LDTB.dts` is the text representation of one of the three binary device trees. The extracted files also include the kernel configuration and `vdso.so`. Three DTB entries alone cannot establish the number of board variants.

The separate trusted environment image contains `LATF.bin` (37,184 bytes) and `TZOS.bin` (532,192 bytes). The `scp` image yields `BLM0.bin` at 118,988 bytes.

## Changes from 0200

All six releases share the same `bootarea` offsets and chunk names. The table lists lengths from the IMaH descriptors. The last column counts containers with plaintext payloads in the collection. For `0300–0500` the [kernel versions](../versions.md) come from kernel modules. Each release has 53 modules with `5.4.123-rt59`, `preempt_rt` and `aarch64` in their metadata. The `kernel.Image` files confirm the versions for `0200`, `0600` and `0700`.

| Release | M7FW, bytes | M7FW change | REC1 | LRFS | TZOS | Plaintext E3 images |
| --- | --- | --- | --- | --- | --- | --- |
| [0200](../releases/0200-images.md) | 1562761 | 0 | 393232 | 2815488 | 532192 | 5/5 |
| [0300](../releases/0300-images.md) | 1562376 | −385 | 393232 | 2815488 | 532192 | 0/5 |
| [0400](../releases/0400-images.md) | 1564106 | +1345 | 393232 | 2815488 | 532192 | 0/5 |
| [0500](../releases/0500-images.md) | 1564106 | +1345 | 393232 | 2815488 | 532192 | 0/5 |
| [0600](../releases/0600-images.md) | 1564926 | +2165 | 393232 | 2815488 | 532192 | 5/5 |
| [0700](../releases/0700-images.md) | 1564068 | +1307 | 393232 | 2815744 | 502112 | 5/5 |

In the 0700 OTA bootarea, the M7 container now ends at 3,334,240 bytes, the full length of `bootarea.img` inside the OTA. The flight code grew by 1,307 bytes. `REC1` kept its length. The parsed records are available for comparison with `0200`.

All 30 signed E3 containers have distinct full SHA-256 hashes. All 15 available plaintext images also have distinct SHA-256 hashes. Individual chunks can still match across releases. For example, the plaintext `TZOS.bin` in 0200 and 0600 shares SHA-256 `039dc40c54d17abc3a8fad8132cf7b53c5c1df7f8cc905c69b259db5ed2274fa`. Equal `M7FW` lengths in `0400` and `0500` cannot establish identical code without the plaintext copies.

For all five containers, `anti_version` stays at 0 through `0500` and changes to 1 in `0600` and `0700`. Compared with `0200`, TZOS in 0700 shrank by 30,080 bytes and `LRFS` grew by 256 bytes. The bootloader and scp retain their lengths. This leaves normal at 21,546,272 bytes and tos at 539,936 bytes.

The 0700 init.rc adds an `fspurge` stage after log cleanup. Line 70 in the early `init.rc` invokes it separately from the service definitions. The file comparison shows that the kernel configuration and binary device trees match across `0200`, `0600` and `0700`, while the kernel binaries differ.

The unpacked `0700` chunks are available for direct comparison in bootloader, m7firmware, normal, tos and scp.

---

[From package to OTA](package.md) · [Partitions and mounts](storage.md)
