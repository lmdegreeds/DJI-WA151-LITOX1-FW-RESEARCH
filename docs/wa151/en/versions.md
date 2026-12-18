# DJI Lito X1 releases · 0200–0700

> [0700 checkout](../../../README.md) · [Extraction](../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[Contents](README.md) · 2026-12-18

Each of the six original tar packages was checked against its manifest and 11 modules. Select a release for the package inventory and comparison with `0200`. The image catalogue shows sizes and digests. The program index explains file roles.

| Release | 0802 | Android build | XML · from | XML · antirollback | Catalogues |
| --- | --- | --- | --- | --- | --- |
| [01.00.0200](releases/0200.md) | 00.10.05.31 | 30090 | 2026/04/23 | 0 | [Tree](firmware/0200-tree.md) · [Images](releases/0200-images.md) · [Files](releases/0200-files.md) |
| [01.00.0300](releases/0300.md) | 00.10.05.42 | 32157 | 2026/06/16 | 0 | [Tree](firmware/0300-tree.md) · [Images](releases/0300-images.md) · [Files](releases/0300-files.md) |
| [01.00.0400](releases/0400.md) | 00.10.11.13 | 34603 | 2026/07/30 | 0 | [Tree](firmware/0400-tree.md) · [Images](releases/0400-images.md) · [Files](releases/0400-files.md) |
| [01.00.0500](releases/0500.md) | 00.10.11.19 | 37756 | 2026/10/19 | 0 | [Tree](firmware/0500-tree.md) · [Images](releases/0500-images.md) · [Files](releases/0500-files.md) |
| [01.00.0600](releases/0600.md) | 00.10.11.25 | 149668 | 2026/11/13 | 1 | [Tree](firmware/0600-tree.md) · [Images](releases/0600-images.md) · [Files](releases/0600-files.md) |
| [01.00.0700](releases/0700.md) | 00.10.14.93 | 41454 | 2026/12/16 | 1 | [Tree](firmware/0700-tree.md) · [Images](releases/0700-images.md) · [Files](releases/0700-files.md) |

**Baseline firmware is [01.00.0200](releases/0200.md).** Its [image catalogue](releases/0200-images.md) covers 8 of 10 peripheral modules, 5 boot images, 5 modem streams, 4 trusted applications and 87 ML files. No verified plaintext is available for the two early GNSS variants.

## Plaintext coverage

Numerators include verified plaintext from other releases with identical image contents. Each image counts once per release. Select a release to see the files, digests and sources.

| Release | System | E3 | 1100 / 1200 / 2603 | Sparrow2 | TA · ELF | ML · vendor |
| --- | --- | --- | --- | --- | --- | --- |
| [0200](releases/0200-images.md) | dump | 5/5 | 8/10 | 5/5 | 4/4 | 87/87 |
| [0300](releases/0300-images.md) | ZIP | 0/5 | 8/10 | 0/5 | 3/4 | 87/87 |
| [0400](releases/0400-images.md) | ZIP | 0/5 | 10/10 | 0/5 | 3/4 | 20/87 |
| [0500](releases/0500-images.md) | ZIP | 0/5 | 10/10 | 5/5 | 3/4 | 20/87 |
| [0600](releases/0600-images.md) | ZIP | 5/5 | 10/10 | 5/5 | 4/4 | 20/87 |
| [0700](releases/0700-images.md) | ZIP | 5/5 | 10/10 | 5/5 | 1/4 | 20/87 |

For [Sparrow2 in 0200](firmware/0200-tree.md), LK code is also available from RAM. The complete `bootarea.img` with `BLFA` remains unconfirmed and is outside the five streams.

## Plaintext sources

Each cell identifies the release holding the selected plaintext. All confirmed E3 and Sparrow2 images are available in their respective releases. A dash means no verified copy was found.

| Release | mc01 | mc02 | 6 batteries | uc6580 | bk1661 |
| --- | --- | --- | --- | --- | --- |
| 0200 | [0500](releases/0500-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | — | — |
| 0300 | [0500](releases/0500-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | — | — |
| 0400 | [0500](releases/0500-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) |
| 0500 | [0500](releases/0500-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) |
| 0600 | [0500](releases/0500-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) |
| 0700 | [0500](releases/0500-images.md) | [0600](releases/0600-images.md) | [0700](releases/0700-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) |

| Release | FW Verify | NFZ | ADS-B | AMT | ML |
| --- | --- | --- | --- | --- | --- |
| 0200 | [0200](releases/0200-images.md) | [0200](releases/0200-images.md) | [0200](releases/0200-images.md) | [0200](releases/0200-images.md) | [0200](releases/0200-images.md) |
| 0300 | [0200](releases/0200-images.md) | — | [0200](releases/0200-images.md) | [0200](releases/0200-images.md) | [0200](releases/0200-images.md) |
| 0400 | [0600](releases/0600-images.md) | — | [0200](releases/0200-images.md) | [0600](releases/0600-images.md) | [0200](releases/0200-images.md) |
| 0500 | [0600](releases/0600-images.md) | — | [0200](releases/0200-images.md) | [0600](releases/0600-images.md) | [0200](releases/0200-images.md) |
| 0600 | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | [0600](releases/0600-images.md) | [0200](releases/0200-images.md) |
| 0700 | — | — | [0600](releases/0600-images.md) | — | [0200](releases/0200-images.md) |

For peripherals the source is the earliest release with a verified `.out` file. For TEE applications and ML the local copy takes priority, followed by a matching header. All 87 ML files in `0300` match `0200`. In `0400–0700`, 20 models match. See [verification](evidence.md) for the identity checks.

For `0200` the collection holds a signed `0802` and a system dump. No plaintext OTA is available. The snapshot's `vendor_2` contains another 87 plaintext models and configurations from a different build. They are listed separately in the [0200 catalogue](releases/0200-images.md).

The five E3 images are `bootloader`, `m7firmware`, `normal`, `scp` and `tos`. Sparrow2 has five streams, `ap`, `cp`, `dsp`, `l1c` and `scp`. The 28 extracted chunks across four releases are listed with their parent streams. Peripherals comprise six battery variants, two motor controllers and two GNSS modules.

## Changes from 0200

| Release | Changed modules | Same | Changed | Added | Removed |
| --- | --- | --- | --- | --- | --- |
| [0200](releases/0200.md) | — | 3081 | 0 | 0 | 0 |
| [0300](releases/0300.md) | `0802` | 2828 | 252 | 1 | 1 |
| [0400](releases/0400.md) | `0802`, `uc6580`, `bk1661` | 2798 | 282 | 1 | 1 |
| [0500](releases/0500.md) | `0802`, `uc6580`, `bk1661` | 2788 | 292 | 1 | 1 |
| [0600](releases/0600.md) | `0802`, `uc6580`, `bk1661` | 2786 | 294 | 2 | 1 |
| [0700](releases/0700.md) | `0802`, `B38P`, `B39P`, `B38K`, `B39K`, `BTPP`, `BTPK`, `uc6580`, `bk1661` | 2782 | 298 | 5 | 1 |

The last four columns cover paths in `system`, `vendor` and SquashFS. Whole files are compared, including signatures. A new signature can change the file digest while leaving the payload unchanged.

## Release highlights

**[0200](releases/0200.md)** · This is the baseline. The tar contains a signed `0802`. System files and process observations come from the captured system, using partitions without the `_2` suffix. The collection has no standalone decrypted OTA ZIP for this release.

**[0300](releases/0300.md)** · This is the first preserved plaintext OTA in the series. `perception` grew by 3424 bytes. The Android build changed while the kernel source revision in `vermagic` stayed the same. Headers and ciphertext are available for the five inner images.

**[0400](releases/0400.md)** · Both GNSS variants changed from `0300`. Update libraries in `/system` changed, including `libeagle_md_up.so`. The `perception` file grew by 1,622,080 bytes. Kernel modules now carry revision `d9936bfab0f2`.

**[0500](releases/0500.md)** · Compared with `0400`, only `0802` changed among the 11 signed modules. The `perception` digest matches the previous release. `wms.json` gained `ble_recv_whitelist` and `quick_con_info`. All five modem images and all ten peripheral modules have verified plaintext.

**[0600](releases/0600.md)** · This is the first release with `antirollback=1` in the XML. `country_boundary.bin` appears in `/vendor/nfz`. All ten plaintext peripheral modules, five inner images and four trusted application ELFs are available. The `0802` filename contains `20261112` and `from` gives the next day.

**[0700](releases/0700.md)** · Six battery variants changed from `0600`. `/system` gained `fspurge` and cleanup configuration. The `TZOS` chunk shrank by 30,080 bytes. TEE application wrappers are present in `/vendor/ta`. The ADS-B ELF from `0600` matches this release.

## Component sizes and versions

| Release | Linux · git | M7FW | perception | wms.json | TZOS |
| --- | --- | --- | --- | --- | --- |
| 0200 | dbe967c67a62 | 1562761 | 76109192 | 1714 | 532192 |
| 0300 | dbe967c67a62 | 1562376 | 76112616 | 1714 | 532192 |
| 0400 | d9936bfab0f2 | 1564106 | 77734696 | 1714 | 532192 |
| 0500 | d9936bfab0f2 | 1564106 | 77734696 | 2556 | 532192 |
| 0600 | d9936bfab0f2 | 1564926 | 77775752 | 2556 | 532192 |
| 0700 | da7878776b30 | 1564068 | 78016664 | 2556 | 502112 |

The last four columns are byte counts. `M7FW` and `TZOS` lengths come from IMaH descriptors. Separate plaintext files for these chunks are missing for `0300–0500`. Android build numbers do not establish release order.

## Tar packages

| Release | Bytes | SHA-256 |
| --- | --- | --- |
| 0200 | 639928320 | `c09ea45243d2248c05cd80f7e460d095dbbdc715c75e4517222c7441bb0dad20` |
| 0300 | 640471040 | `0193626949c0c00a629579786ba8d602100d6ad2683ba949e4dc7e76ba8090d9` |
| 0400 | 641116160 | `adf069da42b6f31fea4f41129fddf527be89e6dce4b080dfc98af86d76b7f486` |
| 0500 | 640614400 | `0740c7922504da0ffd80884c844f9406e9ee36e8fb9c851b9fa5ccf8a9c11eaf` |
| 0600 | 644208640 | `d5a745a38c35a080c4f40a6dbbbee8e8a35243a4c227536f12c446c8d8afb76b` |
| 0700 | 644669440 | `5bf633cbfa4d595eb520ff0787f49447bd6d6a7bd5f68fdb7947d3699c8348dc` |

## 0802 · ZIP

| Release | Bytes | SHA-256 |
| --- | --- | --- |
| 0300 | 636498483 | `e032b1c4bd6ba31c49366a7ad141f0461de98560f93a6f9bfe49dd3b7983fec1` |
| 0400 | 637142003 | `964228f79906241fd89bbfbda0a13c458087cfc484c333b1502fb93ab9fa83a2` |
| 0500 | 636635726 | `46366ec42933f31c969a2d2d2d6c562443a2bfa2ae1e6aa05f47fd4259ce4805` |
| 0600 | 640228000 | `56c3f597bf43b82cfeed35debcd6293108ddbfa2b33e14aa20a2378142e4f137` |
| 0700 ([extraction](../../../UNPACK-EN.md#ota)) | 640695608 | `ac47761f6ca846095b520e8408c15c365b2c3e3b9f1738deda52831fbea86900` |

Only `mc01` and `mc02` match across the signed files in `0200` and `0700`. XML `from` dates alone cannot establish public availability by region.

[Security](security.md) · [Sources and verification](evidence.md)
