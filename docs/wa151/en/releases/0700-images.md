# DJI Lito X1 · 01.00.0700 · Images

> [0700 checkout](../../../../README.md) · [Extraction](../../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[All releases](../versions.md) · [Release](0700.md) · **Images** · [Programs and settings](0700-files.md) · [Image tree](../firmware/0700-tree.md)

[0200](0200-images.md) · [0300](0300-images.md) · [0400](0400-images.md) · [0500](0500-images.md) · [0600](0600-images.md) · **0700**

Partition images, protected containers and available plaintext files are listed separately. Sizes are in bytes. Short hashes show the first 12 SHA-256 digits. A dash in a plaintext column means no verified match was found across the six releases.

The baseline catalogue is [0200](0200-images.md). Each reused plaintext file has a source release.

**This checkout** includes [open OTA files](../../../../firmware/0700/ota/0700-open.zip), [XML](../../../../firmware/0700/package/wa151.cfg.xml) and [extraction tools](../../../../UNPACK-EN.md). Tables below describe the original collection. The checkout omits the mixed `0802` ZIP and the full `vendor.raw.img`. The [0700 release](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases/tag/v01.00.0700) includes `vendor.raw.img` and the individual OTA files. Verified plaintext is available for 26 protected `vendor` files.

## System and partition images

Decrypted `0802` contains a ZIP. The `*.raw.img` files were reconstructed from block data. The other five images come directly from the ZIP.

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `0802_0700.dec.bin` ([extraction](../../../../UNPACK-EN.md#ota)) | 640695608 | `ac47761f6ca846095b520e8408c15c365b2c3e3b9f1738deda52831fbea86900` |
| `system.raw.img` ([extraction](../../../../UNPACK-EN.md#ota)) | 603979776 | `f3d853a29c6970b748ab7c425835db6bad84c091239df73a58d4fadb42ea7b13` |
| `vendor.raw.img` ([extraction](../../../../UNPACK-EN.md#ota)) | 478150656 | `8364803616dbb98bd0a631be55976d4bc161e803775895cf537e74bfdf5056cc` |
| `squashfs.img` ([extraction](../../../../UNPACK-EN.md#ota)) | 80527360 | `5cb38bc7cd48eb5b9ec3e5859f3b2b2fe8dfdd6824e1166856882b352d88cff5` |
| `bootarea.img` | 3334240 | `544e66c90f401923ffcc21f68a36efac5c950249b5f8ed939f740ad4652bf699` |
| `normal.img` | 21546272 | `3a66112eb9b3023a33dc02f47d784ddbfb0dbcc6b21ba4e961ae08fea8c7fe72` |
| `scp.img` | 119616 | `9f2d8029f5a4452ce9ac88f043ebbb39f31986f810bef2310ccc30eecf45f3fb` |
| `tos.img` | 539936 | `a904964a86ed912d665fb4bb83ae4fcdc5f1085a2efb44f293334ee7b77da924` |

**Project paths.** `firmware/0700/` · `firmware/700/extracted/`

## E3 boot images

`bootarea.img` contains `bootloader` at `0x400` and `m7firmware` at `0x150000`. IMaH lengths include header and signature. Chunk names and sizes come from descriptors. See [boot images](../firmware/boot.md).

| Image | IMaH | SHA-256… | auth / enc | anti | Chunks | Plaintext |
| --- | --- | --- | --- | --- | --- | --- |
| `bootloader` | 238112 | `cdafd6b2e717` | PRAK / STBE | 1 | BLLK + BLFA | [`bootloader_0700.bin`](../../../../firmware/0700/nested/bootloader_0700.bin) |
| `m7firmware` | 1957984 | `f2fe3e3f28d7` | PRAK / STBE | 1 | M7FW + REC1 | [`m7firmware_0700.bin`](../../../../firmware/0700/nested/m7firmware_0700.bin) |
| `normal` | 21546272 | `3a66112eb9b3` | PRAK / STBE | 1 | KERN, KN01…17, LRFS, LDTB, DTB2, DTB3 | [`normal_0700.bin`](../../../../firmware/0700/nested/normal_0700.bin) |
| `tos` | 539936 | `a904964a86ed` | PRAK / STBE | 1 | LATF + TZOS | [`tos_0700.bin`](../../../../firmware/0700/nested/tos_0700.bin) |
| `scp` | 119616 | `9f2d8029f5a4` | PRAK / STBE | 1 | BLM0 | [`scp_0700.bin`](../../../../firmware/0700/nested/scp_0700.bin) |

`M7FW` · 1564068 bytes · `REC1` · 393232 bytes. Both sizes match the individual files.

### Decrypted payloads without wrappers

| File | Bytes | SHA-256 |
| --- | --- | --- |
| [`bootloader_0700.bin`](../../../../firmware/0700/nested/bootloader_0700.bin) | 237472 | `71263bcffd691a8515bd80d753220571fa3f2f5204f5e7ebbe5b1204461f7c8b` |
| [`m7firmware_0700.bin`](../../../../firmware/0700/nested/m7firmware_0700.bin) | 1957344 | `15ac26ca0a0906314f65e05f44bf2a36db3ad713467576013582cd1f20cf728f` |
| [`normal_0700.bin`](../../../../firmware/0700/nested/normal_0700.bin) | 21544992 | `3c7e93f2d9d5d650e2396609334780778cd56e2d8b45775881c96a1ae3713926` |
| [`scp_0700.bin`](../../../../firmware/0700/nested/scp_0700.bin) | 119008 | `9786fc7579bf5be8c2a18f64c3d548f48bfda9fb99d9fa0bba1c6fd1afec73ab` |
| [`tos_0700.bin`](../../../../firmware/0700/nested/tos_0700.bin) | 539296 | `ab0ecd54b1bec2e47665fcf837e36edc87bfb2aac410491ed151efe338db318c` |

### Extracted components

`BLLK` and `BLFA` belong to the bootloader, `M7FW` and `REC1` to the flight controller. `normal` holds the kernel, device trees and early filesystem. `scp` contains `BLM0` and `tos` contains `LATF` and `TZOS`.

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `bootloader_0700/BLFA.bin` | 128 | `263b3b9625d5972e6d0bad02298f06393f69f4ba2ce85b352ea702e2b04e73e8` |
| `bootloader_0700/BLLK.bin` | 237328 | `ba51def6d88c752ad86ab2845e6e1e3b9a15109da119e2924027cd66a7b664c1` |
| `m7firmware_0700/M7FW.bin` | 1564068 | `c0db4d8d5c633bd715d369312d2a5d19dd2957fa37383bff14526b558c7457cc` |
| `m7firmware_0700/REC1.bin` | 393232 | `5e64a897ea96796695015883d5ab77ce1bc8876b51cd4c9be7c8ec4ff9db15cd` |
| `m7firmware_0700/REC1.trailing.bin` | 381832 | `928e377a276abd26d3ffe65ee53fc34394cf909ad948d6d0be68ecf3df63a349` |
| `normal_0700/DTB2.dtb` | 234850 | `3534fcb0cd8b09cd4b3601d099be9253b52798fb0c56a9918d17af42b6a97f44` |
| `normal_0700/DTB2.dts` | 516811 | `9e95b9d3b3b01bb923ed93d58beffdf76a41b6d38101f5c8d64087089f26c282` |
| `normal_0700/DTB3.dtb` | 235001 | `b348d1af06320816b4c26680d4b61ed20e02c8e558cbcc15012df807abf4c9a4` |
| `normal_0700/DTB3.dts` | 516679 | `21ccbe968d22bccf52236f101d48796dfbebb885a8d8415e36f1a7f61766b730` |
| `normal_0700/kernel.ikconfig` | 180637 | `f9dac27c19407af0c5eb17c76f2612ceb3ec454153f44f7f90da9f52183d72c5` |
| `normal_0700/kernel.Image` | 18024456 | `144ed226d36bf306a7fa639327cce138733d413f5a80f27be2255d43f996f284` |
| `normal_0700/LDTB.dtb` | 234850 | `3534fcb0cd8b09cd4b3601d099be9253b52798fb0c56a9918d17af42b6a97f44` |
| `normal_0700/LDTB.dts` | 516811 | `9e95b9d3b3b01bb923ed93d58beffdf76a41b6d38101f5c8d64087089f26c282` |
| `normal_0700/vdso.so` | 1824 | `dc99b211a0d5cbd0119d4f53da09cd1afe4ae85545d62511e4831466c3518e85` |
| `scp_0700/BLM0.bin` | 118988 | `12b53bd75055c601a042b3cdcbbc2806d111ca17ce2b06090be581d7e5795ee4` |
| `tos_0700/LATF.bin` | 37184 | `36ff7583c54a05e4f5fa143f578822f2cdf063214308637f8de86cd1b4849e45` |
| `tos_0700/TZOS.bin` | 502112 | `fcae3c66bc8d155a027f898425d3e966edee8609978d8d580294520b129b1647` |

<details>
<summary>Early filesystem · initramfs (31)</summary>

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `bin.symlink.txt` | 11 | `5a846af391ce716f19f139f6a930063ccec52406e5600593cc832993f0ae494a` |
| `bugreports.symlink.txt` | 50 | `760916c0eec6d69944858fa4f98f324d2e5fb35cce140ae6e54873dabff9dfbf` |
| `d.symlink.txt` | 17 | `5a5c30126e2ec8786a92019cbb9502bb5ae622944e61043e947d44b46a19697a` |
| `default.prop.symlink.txt` | 23 | `958fad083e08fc0c22b1ecf549f95105122504f7df989f789575995d53cf8094` |
| `etc.symlink.txt` | 11 | `fa7072dfb48cf30b766df0ad439ba27d362f4abe061d99c65fb52f0800f14190` |
| `file_fstab_a` | 386 | `456b74cca17809860eaf2f638d2b3b1547b73c66770121bf5e1e0855ddf3a075` |
| `file_fstab_b` | 386 | `66f9ff6690119009590cb6529892aec4eec2adb6851ff45e0330641e57ad764f` |
| `init` | 2255064 | `a60d1ffb2b0bcb94bf4de83ed8669345fb0981890e8afa4f23ef58578cf83ceb` |
| `init.devtmpfs.rc` | 123 | `d8ca237939bb1e556503d9011ecddc3a533a985ec738853eb497a11b6364ae62` |
| `init.environ.plt.rc` | 81 | `df3e3126f7ce355f25f005f132242ac74cd68d2ffac424e94765434de473ffaa` |
| `init.environ.rc` | 349 | `3ea9d09508e10ae4b0172302d4ad4554c786cc6ee7351f4c06fa2db73a80c7c7` |
| `init.rc` | 33913 | `d91fa0dd91c1a37d9575124e85e025f28020b273d883ad808234656b0b05f693` |
| `init.ueventd.rc` | 357 | `b49c21f69dde9e3e17157b71277ef518594b068390d8b08fe1125357570f7d3d` |
| `odm/app.symlink.txt` | 15 | `6baf243aaa7f64a9d4579335978eac8e4a0ef7092b9ecc124931805ee488584c` |
| `odm/bin.symlink.txt` | 15 | `ff48448a8a94508866b1863b25169d2de73d802b9636973cebc80807ee8ef826` |
| `odm/etc.symlink.txt` | 15 | `33c86902a880dbe1b25a9f7471c45237b581485a082477f3c5f981ae2cc71f4d` |
| `odm/firmware.symlink.txt` | 20 | `25802d5eebbceb9864672d96aa88d0b5ea1837bec522de31f737772026a14518` |
| `odm/framework.symlink.txt` | 21 | `010b5a62527a0442a59f113e5c6c76b44a500971acc337c9488505006982c413` |
| `odm/lib.symlink.txt` | 15 | `f3f2c93f9f848c65758789aceaa3332906738e3c4772570333c18c49ebf26721` |
| `odm/lib64.symlink.txt` | 17 | `03d9fef5f2366ae48504de91c07c15d60b0a954b4d0e022a1feacdfbb94b107b` |
| `odm/overlay.symlink.txt` | 19 | `67f67e690ce38cafe7e7877e4e91c60991fb80fe8a2aeb92986b8f857378452a` |
| `odm/priv-app.symlink.txt` | 20 | `b643fcc5122e1374fc35adf921513bc43c1f74a4dcfd1010d201c1f89d5d5447` |
| `product.symlink.txt` | 15 | `c0b274b992ff0d8fb4983152fdc5c9ea78a304d8657620d4a6a50462d5a60bef` |
| `res/keys` | 2791 | `5c07294fc1cf20dbee31a4424426c0940ac52454645b9226c4d9ca55f18ca1fb` |
| `sbin/init_part` | 510064 | `c7949e667735d1e022f459ff99f80c1e978d35fbbc409df2d47f70d4cdc7fbb5` |
| `sbin/ueventd.symlink.txt` | 7 | `2d2c3fd77b6302709fdcb1c427721f83e26e25d13672caa216d6b377e529d9b0` |
| `sbin/watchdogd.symlink.txt` | 7 | `2d2c3fd77b6302709fdcb1c427721f83e26e25d13672caa216d6b377e529d9b0` |
| `sdcard.symlink.txt` | 21 | `3c52a31296303ea9cca68e43d888a3dcf0e5ad7276c183ef68fae7f30815045c` |
| `SYMLINKS.tsv` | 539 | `3536d153f2719fcb96d66ef27b4a167a8597e915a77feff62eb651457b681a72` |
| `ueventd.rc` | 5272 | `93083e76877db3f4a9a29eedfc77cbd7cde68ae8f325c70cbb99540ab84c4389` |
| `verity_key` | 524 | `e96ba1446d586361d7252b70c8af2936186614a7805e2f305dd06e58b89037ab` |

</details>

`analysis` contains a copy of `M7FW` and an image with a header. The data following its first 640 bytes match the decrypted `m7firmware` payload. These files are listed separately as derivatives.

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `m7firmware_0700_plain.img` | 1957984 | `5dcd4809574cde67c3be7e445c07b3b0abe2134f5b49d5317f50c027a4808f16` |
| `M7FW_0700.bin` | 1564068 | `c0db4d8d5c633bd715d369312d2a5d19dd2957fa37383bff14526b558c7457cc` |

## Peripheral modules

**10/10** decrypted. A file from another release counts when the signed module's full SHA-256 and `md5_unsign` both match. Where multiple copies exist, the earliest verified copy is cited. A dash means no verified plaintext is available.

| Module | Version | Source | File | Bytes | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| mc01 | 01.78.00.04 | [0500](0500-images.md) | [`mc01.out`](../../../../firmware/0700/modules/mc01.out) | 64160 | `c6bd3a04cc90df48c3ae722ee3e9522aa10a755e9fa61e50e32ffb5c702fbcdd` |
| mc02 | 01.78.01.14 | [0600](0600-images.md) | [`mc02.out`](../../../../firmware/0700/modules/mc02.out) | 84793 | `8551f18189cfef3cb693b490bfcac57a0aec5b0220dbde667a40162a4a62a4ac` |
| B38P | 97.00.01.27 | `0700` | [`B38P.out`](../../../../firmware/0700/modules/B38P.out) | 208784 | `781b948164860202b922d33766ab2a5ebb31f604cac9e2957b88a1c6c196c0d3` |
| B39P | 98.00.01.27 | `0700` | [`B39P.out`](../../../../firmware/0700/modules/B39P.out) | 209984 | `6e1630b2fd9c6860e77353bf5e190826d975930c104dc8f8e94718e184dc0bfa` |
| B38K | 97.00.05.27 | `0700` | [`B38K.out`](../../../../firmware/0700/modules/B38K.out) | 208784 | `dfdabb464b427d375ade2850fd9c7a2fc21a0d6c665e40fa6c9984808cb497c7` |
| B39K | 98.00.05.27 | `0700` | [`B39K.out`](../../../../firmware/0700/modules/B39K.out) | 210032 | `2dff6ce676d4af44fac7a18a7a5731aaf59ddefebdbef7b657d228a67c15502d` |
| BTPP | 05.00.01.27 | `0700` | [`BTPP.out`](../../../../firmware/0700/modules/BTPP.out) | 210960 | `090cbd6a8b56f0f0b8d2e2485dec2c4e09fbbf32cc0bbf73c0668482b8abe213` |
| BTPK | 05.00.05.27 | `0700` | [`BTPK.out`](../../../../firmware/0700/modules/BTPK.out) | 210960 | `7db5c88a853dd0bad8478b355c3f0da79f120c7ea2168b4c102f9ffcce1ba333` |
| uc6580 | 01.05.03.01 | [0600](0600-images.md) | [`uc6580.out`](../../../../firmware/0700/modules/uc6580.out) | 436698 | `df6c15679340bc0debaf251d296a5487cbd50e59484040d371fd13a7da6e227f` |
| bk1661 | 05.26.20.03 | [0600](0600-images.md) | [`bk1661.out`](../../../../firmware/0700/modules/bk1661.out) | 2097184 | `16c3e0321bb97e9163acd9974f7f48b4ac3a0668900f0081d745d90eba2a0624` |

This release also has local copies of the following files. Each counts once in the table above.

| File | Bytes | SHA-256 |
| --- | --- | --- |
| [`bk1661.out`](../../../../firmware/0700/modules/bk1661.out) | 2097184 | `16c3e0321bb97e9163acd9974f7f48b4ac3a0668900f0081d745d90eba2a0624` |
| [`mc01.out`](../../../../firmware/0700/modules/mc01.out) | 64160 | `c6bd3a04cc90df48c3ae722ee3e9522aa10a755e9fa61e50e32ffb5c702fbcdd` |
| [`mc02.out`](../../../../firmware/0700/modules/mc02.out) | 84793 | `8551f18189cfef3cb693b490bfcac57a0aec5b0220dbde667a40162a4a62a4ac` |
| [`uc6580.out`](../../../../firmware/0700/modules/uc6580.out) | 436698 | `df6c15679340bc0debaf251d296a5487cbd50e59484040d371fd13a7da6e227f` |

## Sparrow2

Five plaintext streams and seven extracted chunks were checked against [`verify.json`](../../../../firmware/0700/radio/verify.json). `scp.bin` belongs to the modem. The E3 `scp` image serves a different subsystem.

| File | Bytes | plain_cksum | SHA-256 |
| --- | --- | --- | --- |
| [`ap.bin`](../../../../firmware/0700/radio/ap.bin) | 362592 | `0x7c22c722` | `4e912fdf6296161534f8ee3a9ffc6e0d4279004c2baaba897df7c7e2b23d281e` |
| [`cp.bin`](../../../../firmware/0700/radio/cp.bin) | 515552 | `0x64e158e6` | `1968f5f939d9a3d6292582e4871ea3373cbb7f3d4acdf12e14001dfbc58d31de` |
| [`dsp.bin`](../../../../firmware/0700/radio/dsp.bin) | 255552 | `0x3b602ac3` | `729483845d3f463ddc79fa0557f2ca2cfe42c14e0eb5fe1be3fb08e9bc345504` |
| [`l1c.bin`](../../../../firmware/0700/radio/l1c.bin) | 646432 | `0xb2570c6f` | `d25fd6d29652faf8b55cfa9c24b38e89f31923e8380e60d2f1090b7e60af17bd` |
| [`scp.bin`](../../../../firmware/0700/radio/scp.bin) | 46208 | `0x590559b3` | `c507634fed4c827590cca5c64408773d6dc7f2cdf10ff3537764698bdd16d483` |

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `ap_BLLK.bin` | 362564 | `a7258598e8741a9c29116958fd14242b44aa7b18e0d4937defa3fba2941f9b6f` |
| `cp_BLLK.bin` | 456920 | `fa0f5975a88976cfac63c5af4e2a924d746a9d3b4145051a15521bfbc1dde5e4` |
| `cp_CP2.bin` | 58612 | `5a4cc3cb962e248a0dfef373bddd5b0c928e28555a6e128b29ec716b96df4ad5` |
| `dsp_BLLK.bin` | 255552 | `729483845d3f463ddc79fa0557f2ca2cfe42c14e0eb5fe1be3fb08e9bc345504` |
| `l1c_BLLK.bin` | 315348 | `8a40e5efbf188a7a60e7011ef9bfa7f0397e72f1bd7a5aa49feac1b195cc4f80` |
| `l1c_L1C2.bin` | 331064 | `dba2538684da201a1a3eef6b4431975cbfb0dd3c8c1b0c62b7b82af5a2f40001` |
| `scp_BLM0.bin` | 46188 | `9362ef18682cffc65ff14dc9b95fcd96e2589d18eb4da514508c6f7f9da43c9f` |

## Trusted applications

**1/4** decrypted. The table gives the source release and plaintext ELF digest. The final table lists the `.ta` container digests.

| TA | Source | ELF | Bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| FW Verify | — | — | — | — |
| NFZ | — | — | — | — |
| ADS-B | [0600](0600-images.md) | [`ad09a153_0600_plain.elf`](../../../../firmware/0700/ta/ad09a153_0600_plain.elf) | 128400 | `1372d0aad7985281836a399c2abd13ad1b39dd1af613954b2cfc2ade1d72acf9` |
| AMT | — | — | — | — |

The ADS-B ELFs in `0200` and `0600` are identical. The `0700` entry uses `0600` because its IMaH header also matches.

## Plaintext models and configurations

**20/87** decrypted. The `vendor` table identifies the source release and plaintext file for every available match.

## Protected vendor files

Paths are relative to `/vendor`. Container digests cover the entire distributed file. For `bootarea.img` the TBIE tag belongs to the embedded image. Content matches use the full payload digest and IMaH parameters. [Method](../evidence.md) · [File groups](../firmware/vendor.md).

| File | IMaH | Bytes | Container · SHA-256… | Source | Plaintext | SHA-256… |
| --- | --- | --- | --- | --- | --- | --- |
| `etc/ml/action_caller_sub_graph.prototxt.eng.enc` | STBE | 1600 | `e4f1638b605d` | — | — | — |
| `etc/ml/action_recognition_config.json.eng.enc` | STBE | 1056 | `3dc49c7a7f50` | — | — | — |
| `etc/ml/app_cfg.json.eng.enc` | STBE | 3488 | `a6d2bcb7ab88` | — | — | — |
| `etc/ml/cnntk.json.eng.enc` | STBE | 1760 | `2ecf4b2773fa` | — | — | — |
| `etc/ml/dynamic_roi.json.eng.enc` | STBE | 1088 | `632ef9296fd9` | — | — | — |
| `etc/ml/fcm25_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 1856 | `46cc63943768` | — | — | — |
| `etc/ml/fcm25_gray_to_nv12_sub_graph.prototxt.eng.enc` | STBE | 1216 | `ffdf4f861d32` | — | — | — |
| `etc/ml/fcm_main_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 2112 | `5322195316d9` | — | — | — |
| `etc/ml/fcm_scene_classify_sub_graph.prototxt.eng.enc` | STBE | 2240 | `851049498706` | — | — | — |
| `etc/ml/fd_sub_graph.prototxt.eng.enc` | STBE | 2816 | `0a8b02596e75` | — | — | — |
| `etc/ml/feature_check_sub_graph.prototxt.eng.enc` | STBE | 2272 | `2158c9862346` | — | — | — |
| `etc/ml/gesture_pose_recog_sub_graph.prototxt.eng.enc` | STBE | 5280 | `4d6e7b0cae4e` | — | — | — |
| `etc/ml/gfe.json.eng.enc` | STBE | 1664 | `9f12b3de1e84` | — | — | — |
| `etc/ml/gray_cam_active_track.json.eng.enc` | STBE | 4160 | `5756069365da` | — | — | — |
| `etc/ml/gray_mask_det_sub_graph.prototxt.eng.enc` | STBE | 3552 | `ae7cf845369e` | — | — | — |
| `etc/ml/img_extract_sub_graph.prototxt.eng.enc` | STBE | 3232 | `f9ca51066b14` | — | — | — |
| `etc/ml/kpsdesc_extract_sub_graph.prototxt.eng.enc` | STBE | 2912 | `eef2022f4ac1` | — | — | — |
| `etc/ml/lfe.json.eng.enc` | STBE | 2272 | `b3af9d45a4fa` | — | — | — |
| `etc/ml/main_cam_active_track.json.eng.enc` | STBE | 6400 | `a947528d1c07` | — | — | — |
| `etc/ml/omni.json.eng.enc` | STBE | 960 | `18afa40cb872` | — | — | — |
| `etc/ml/omni_post_process_sub_graph.prototxt.eng.enc` | STBE | 1248 | `c54319564d78` | — | — | — |
| `etc/ml/omni_tracking_sub_graph.prototxt.eng.enc` | STBE | 3040 | `f5764b675e72` | — | — | — |
| `etc/ml/pose3d.json.eng.enc` | STBE | 1536 | `c7bda6bc210f` | — | — | — |
| `etc/ml/pose3d_sub_graph.prototxt.eng.enc` | STBE | 3040 | `64c48889322a` | — | — | — |
| `etc/ml/pose3d_wavehand.json.eng.enc` | STBE | 768 | `1fae1606ec09` | — | — | — |
| `etc/ml/pose_preproc_config.json.eng.enc` | STBE | 704 | `082c259f7db5` | — | — | — |
| `etc/ml/reid.json.eng.enc` | STBE | 3584 | `f56f2e187f82` | — | — | — |
| `etc/ml/reid_car.json.eng.enc` | STBE | 3808 | `14cb3ba61ca9` | — | — | — |
| `etc/ml/reid_sub_graph.prototxt.eng.enc` | STBE | 2240 | `5674f0f15a60` | — | — | — |
| `etc/ml/scene_classify_config.json.eng.enc` | STBE | 736 | `4c4236bf3dc2` | — | — | — |
| `etc/ml/target_proposal_config.json.eng.enc` | STBE | 672 | `176392b6972f` | — | — | — |
| `etc/ml/tracking_sub_graph.prototxt.eng.enc` | STBE | 9984 | `0d5fb20cd3a3` | — | — | — |
| `etc/ml/vpf_cfg.json.eng.enc` | STBE | 6784 | `e0c700f8bb74` | — | — | — |
| `etc/ml/vpf_frame_manager.json.eng.enc` | STBE | 1184 | `19880b7c0534` | — | — | — |
| `etc/ml/vpf_storage.json.eng.enc` | STBE | 4672 | `db6682bb06ca` | — | — | — |
| `etc/ml/vps_client_config.json.eng.enc` | STBE | 1952 | `5374f7cc0994` | — | — | — |
| `etc/ml/wave_action_recognition_sub_graph.prototxt.eng.enc` | STBE | 3360 | `4de91fdbbc08` | — | — | — |
| `etc/ml/yolov8.json.eng.enc` | STBE | 2144 | `3200b8994957` | — | — | — |
| `firmware/dspf/dsp0.fw` | STBE | 8285664 | `2a82a997e62b` | — | — | — |
| `firmware/dspf/dsp0_no_EC.fw` | STBE | 784160 | `18262e1efdaa` | — | — | — |
| `firmware/dspf/dsp1.fw` | STBE | 8285664 | `e0aa87a9e20b` | — | — | — |
| `firmware/dspf/dsp1_no_EC.fw` | STBE | 784160 | `61581a396ef1` | — | — | — |
| `firmware/dspf/dsp2.fw` | STBE | 8285664 | `9ed91e7e9e27` | — | — | — |
| `firmware/dspf/dsp2_no_EC.fw` | STBE | 784160 | `7de98f9cf665` | — | — | — |
| `firmware/dspf/dsp3.fw` | STBE | 8285664 | `409fab3174a8` | — | — | — |
| `firmware/dspf/dsp3_no_EC.fw` | STBE | 784160 | `83a2c5fe64ce` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp0.fw` | STBE | 36704 | `27a170396788` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp1.fw` | STBE | 36704 | `f9674b7652d9` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp2.fw` | STBE | 36704 | `24c3d436c23d` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp3.fw` | STBE | 36704 | `a44e7f08b8da` | — | — | — |
| `model/ml/CarReID_E3_deploy_graph.json.eng.enc` | STBE | 1463616 | `3b9b7a2dde7a` | — | — | — |
| `model/ml/hand_gesture_add_fist_0403_2.json.eng.enc` | STBE | 1115296 | `5cba43988785` | — | — | — |
| `model/ml/handgesture_0515.json.eng.enc` | STBE | 1115296 | `334c587e02b4` | — | — | — |
| `model/ml/handgesture_0520.json.eng.enc` | STBE | 1115296 | `fc86e814bea1` | — | — | — |
| `model/ml/net_aesthetic_e3_dsp_case0_graph.json.eng.enc` | STBE | 1946720 | `b54811102756` | — | — | — |
| `model/ml/net_main_aesthetics_case0_graph.json.eng.enc` | STBE | 1574400 | `fc750b25b104` | — | — | — |
| `model/ml/net_pose2d3d_e3_mmx_case0_graph.json.eng.enc` | STBE | 108288 | `d9da4135b2f6` | — | — | — |
| `model/ml/net_pose2d_e3_mmx_case0_graph.json.eng.enc` | STBE | 4729120 | `6aafd03d9c0e` | — | — | — |
| `model/ml/net_reid_acc_8_bits_case0_graph.json.eng.enc` | STBE | 1578432 | `382bc255a6be` | — | — | — |
| `model/ml/net_scene_classify_case0_graph.json.eng.enc` | STBE | 26023872 | `b209c59062b8` | — | — | — |
| `model/ml/net_track_search_mmx_case0_graph.json.eng.enc` | STBE | 2511360 | `aaa175663826` | — | — | — |
| `model/ml/net_track_template_mmx_case0_graph.json.eng.enc` | STBE | 1590560 | `beeae64f6ff0` | — | — | — |
| `model/ml/net_vis_1664_512_acc_case0_graph.json.eng.enc` | STBE | 2648992 | `20d44c7a271b` | — | — | — |
| `model/ml/net_vis_mask_gray_512_acc_case0_graph.json.eng.enc` | STBE | 4180544 | `6dd1e9ec6b6e` | — | — | — |
| `model/ml/pose2d_rle_resexp10_0320_4.json.eng.enc` | STBE | 10139072 | `ed3ae7ce58ee` | — | — | — |
| `model/ml/pose2d_rle_resexp10_0515.json.eng.enc` | STBE | 10079232 | `df54b916cf79` | — | — | — |
| `model/ml/pose2d_to_3d_250223_1.json.eng.enc` | STBE | 9317568 | `62fa1ccd7246` | — | — | — |
| `model/ml/re_fd.json.eng.enc` | STBE | 2259360 | `31207f813e70` | — | — | — |
| `model/ml/release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng.enc` | STBE | 5597056 | `5d456ab247c6` | — | — | — |
| `model/ml/release_gfe_e3mmx_20240128.json.eng.enc` | STBE | 5585344 | `d42c7afc54a7` | — | — | — |
| `model/ml/release_gfe_e3mmx_20240318.json.eng.enc` | STBE | 5585088 | `ff6146e91c73` | — | — | — |
| `model/ml/release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng.enc` | STBE | 224192 | `86df6e939984` | — | — | — |
| `model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng.enc` | STBE | 679040 | `0796d6d3baf6` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240305_last.json.eng.enc` | STBE | 78496 | `d44fb3bb7d7d` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240305_nolast.json.eng.enc` | STBE | 210240 | `45573aaf9fe9` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240621_last.json.eng.enc` | STBE | 79456 | `44e59e4df013` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240621_nolast.json.eng.enc` | STBE | 219168 | `72489a2539bc` | — | — | — |
| `model/ml/rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng.enc` | STBE | 4720384 | `d58ea3579994` | — | — | — |
| `model/ml/yolov8_head_det_acc_little.json.eng.enc` | STBE | 6353152 | `f04b28c933b7` | — | — | — |
| `model/nnf/model/cnn_depth_big_acc_640X448.json.eng.enc` | STBE | 2539936 | `0dc81b8a1bdd` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448.json.eng) | `23c863c139e3` |
| `model/nnf/model/cnn_depth_big_acc_640X448_night.json.eng.enc` | STBE | 2448608 | `df28037ae8ee` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448_night.json.eng) | `717148e2e4e0` |
| `model/nnf/model/cnn_depth_big_acc_640X640.json.eng.enc` | STBE | 2675072 | `52fa4716424b` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640.json.eng) | `807553f93071` |
| `model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | STBE | 2586464 | `8e2c19d2ee90` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640_night.json.eng) | `217c9ed770a7` |
| `model/nnf/model/cnn_depth_big_acc_large_model_640X448_night.json.eng.enc` | STBE | 8473120 | `dd1f517ef93d` | [0200](0200-images.md) | [`cnn_depth_big_acc_large_model_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_large_model_640X448_night.json.eng) | `63d2ae6f47a1` |
| `model/nnf/model/down_hand_center_detect_320x320.json.eng.enc` | STBE | 1199296 | `d2a9e893a4ca` | [0200](0200-images.md) | [`down_hand_center_detect_320x320.json.eng`](../../../../firmware/0700/ml/down_hand_center_detect_320x320.json.eng) | `9126e5e47293` |
| `model/nnf/model/down_hand_classify_120x120.json.eng.enc` | STBE | 185376 | `f9b0140dbb35` | [0200](0200-images.md) | [`down_hand_classify_120x120.json.eng`](../../../../firmware/0700/ml/down_hand_classify_120x120.json.eng) | `cb27f54716c7` |
| `model/nnf/model/marker_qat_down.json.eng.enc` | STBE | 355136 | `06cfdd1aab71` | [0200](0200-images.md) | [`marker_qat_down.json.eng`](../../../../firmware/0700/ml/marker_qat_down.json.eng) | `664fcddeb897` |
| `model/nnf/model/net_shadow_down_day_e3.json.eng.enc` | STBE | 1723616 | `f3c1715c3637` | [0200](0200-images.md) | [`net_shadow_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_shadow_down_day_e3.json.eng) | `cef63aa3ecfa` |
| `model/nnf/model/net_skywater_down_day_e3.json.eng.enc` | STBE | 1842592 | `038f32fc4df5` | [0200](0200-images.md) | [`net_skywater_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_down_day_e3.json.eng) | `60a3c97f5cfb` |
| `model/nnf/model/net_skywater_down_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1045600 | `a5db31ddce3c` | [0200](0200-images.md) | [`net_skywater_down_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_down_qat_e3_acc_case0_graph.json.eng) | `31c7502b86af` |
| `model/nnf/model/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1226592 | `9ec34cd228cc` | [0200](0200-images.md) | [`net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng) | `3dc13af1806b` |
| `model/nnf/model/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1229088 | `cb7dc6fcc6d1` | [0200](0200-images.md) | [`net_skywater_fblr_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng) | `cf0ec1d3148f` |
| `model/nnf/model/net_skywater_main_camera_day_e3.json.eng.enc` | STBE | 1748352 | `acc8a4e5aa0f` | [0200](0200-images.md) | [`net_skywater_main_camera_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_main_camera_day_e3.json.eng) | `c1226af6f672` |
| `model/nnf/model/net_skywater_up_day_e3.json.eng.enc` | STBE | 1842560 | `b07575988592` | [0200](0200-images.md) | [`net_skywater_up_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_up_day_e3.json.eng) | `b2d4f7a41d5b` |
| `model/nnf/model/nnpfr_4032_2268.json.eng.enc` | STBE | 11081504 | `3e02b243cac9` | [0200](0200-images.md) | [`nnpfr_4032_2268.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_2268.json.eng) | `99d6a25f1742` |
| `model/nnf/model/nnpfr_4032_3024.json.eng.enc` | STBE | 14976128 | `82003737a6e4` | [0200](0200-images.md) | [`nnpfr_4032_3024.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_3024.json.eng) | `1406f477b949` |
| `model/nnf/model/nnpfr_4096_2304.json.eng.enc` | STBE | 9876224 | `dfbed5d6352e` | [0200](0200-images.md) | [`nnpfr_4096_2304.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_2304.json.eng) | `132b25ba983a` |
| `model/nnf/model/nnpfr_4096_3072.json.eng.enc` | STBE | 13151296 | `228ddbbc9cdc` | [0200](0200-images.md) | [`nnpfr_4096_3072.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_3072.json.eng) | `f67f7767aa27` |
| `model/nnf/model/parsing.json.eng.enc` | STBE | 950944 | `29cd25464cae` | [0200](0200-images.md) | [`parsing.json.eng`](../../../../firmware/0700/ml/parsing.json.eng) | `27055f8b8b0e` |
| `modem_firmware/sparrow2/ap.img` | TBIE | 363200 | `362ae789c354` | `0700` | [`ap.bin`](../../../../firmware/0700/radio/ap.bin) | `4e912fdf6296` |
| `modem_firmware/sparrow2/bootarea.img` | TBIE | 131072 | `4fa8fcd4d869` | — | — | — |
| `modem_firmware/sparrow2/cp.img` | TBIE | 516192 | `827b2b3cba46` | `0700` | [`cp.bin`](../../../../firmware/0700/radio/cp.bin) | `1968f5f939d9` |
| `modem_firmware/sparrow2/dsp.img` | TBIE | 256160 | `6afe8184e07b` | `0700` | [`dsp.bin`](../../../../firmware/0700/radio/dsp.bin) | `729483845d3f` |
| `modem_firmware/sparrow2/l1c.img` | TBIE | 647072 | `5549a2af488d` | `0700` | [`l1c.bin`](../../../../firmware/0700/radio/l1c.bin) | `d25fd6d29652` |
| `modem_firmware/sparrow2/scp.img` | TBIE | 46816 | `6094a2e61b6c` | `0700` | [`scp.bin`](../../../../firmware/0700/radio/scp.bin) | `c507634fed4c` |
| `ta/09db16c0-873b-4fed-b87ea5d2b86293a2.ta` | STBE | 199360 | `be968c3182d3` | — | — | — |
| `ta/789463d1-d97d-4e90-a2f6039376e92644.ta` | STBE | 360384 | `cd0151f3f5bc` | — | — | — |
| `ta/ad09a153-f7b6-4dea-8d3034d070d0dc73.ta` | STBE | 129344 | `3ee7ff265082` | [0600](0600-images.md) | [`ad09a153_0600_plain.elf`](../../../../firmware/0700/ta/ad09a153_0600_plain.elf) | `1372d0aad798` |
| `ta/e91c9402-64a0-470f-88e7bf5d3c606b6a.ta` | STBE | 280352 | `8cbf09d616c6` | — | — | — |

---

[Contents](../README.md) · [Image coverage](../versions.md) · [Verification](../evidence.md)
