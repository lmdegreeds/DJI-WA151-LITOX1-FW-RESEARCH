# Sparrow2, Wi-Fi and Bluetooth

> [0700 checkout](../../../../README.md) · [Extraction](../../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[Contents](../README.md) · 2026-12-18

The reference is the primary slot of Lito X1 release `01.00.0200`. `wlm_cfg.json` identifies the modem as `sparrow2`. Wi-Fi and Bluetooth settings are in `wms.json`.

## Modem files in 0200

The `/vendor/modem_firmware/sparrow2/` directory contains six TBIE images and six SDRH files. Sizes and SHA-256 digests cover whole files. The IMaH header in `bootarea.img` starts at offset `0x400`.

| File | Bytes | Format | Role | SHA-256 |
| --- | --- | --- | --- | --- |
| `ap.img` | 361952 | TBIE · BLLK | Modem application, FreeRTOS | `10cb63fdb0a6810398265d9819b59609cb7ca6657f991bff4b6bc52e24d2d30f` |
| `cp.img` | 516256 | TBIE · BLLK + CP2 | MAC and radio resource management | `4cb8f2ac8bb4b9bbeb8b66fee7ab811413738320ec28e0717ee01926364a55d9` |
| `dsp.img` | 255776 | TBIE · BLLK | Signal processing | `a6f1bbd316ec7a76983e52067a8500e8eda5d5adfa3a6127fe3b49170dfd89d2` |
| `l1c.img` | 646976 | TBIE · BLLK + L1C2 | Physical layer and RF control | `79b0e6ecbd6d854b8a25843b5fcf954221e76ed828deaa334c8a604a4e1d0767` |
| `scp.img` | 46816 | TBIE · BLM0 | Modem subsystem control | `dc146e5f80f5da025d28ee6931306fac16f2029badcffe6b031c214907939e79` |
| `bootarea.img` | 131072 | TBIE · BLLK + BLFA | Modem bootloader in an embedded container | `ab00705770bb3f71b284ff76ed4ed69e12877e052390959ebd1b1c8da86d03f0` |
| `amt.bin` | 428128 | SDRH | AMT data, structure unknown | `a19e4f09ff2abf8e6041d3c752670fc233ffbcdcc15ede1da321609347f4fd28` |
| `pwr.bin` | 123248 | SDRH | Power tables¹ | `8662fe3ef29b55b40ce5befcd8fc5f1cf831a5986cf4c98a0300f85c1c09a7b5` |
| `cp_nvram.bin` | 1120 | SDRH | CP settings¹ | `04993c92ed3cc537bfa85856b765b85285c3da59858757a1e6aa94428039fdc9` |
| `rf_nvram.bin` | 10336 | SDRH | RF settings¹ | `e463d82808f062f09cb3f9bca672bd0970ad6e44ddce22161c0934bcdd580578` |
| `ipc.bin` | 864 | SDRH | Interprocessor communication¹ | `9f753a44a072f6e17b8b76e633314d686df878a0a9a3b274f80ba6550087ae1d` |
| `share_info.bin` | 80 | SDRH | Shared settings¹ | `15b4f6d6b296a86d11fd906db0e6147a093d20349a5708b46affc785b020400f` |

¹ Role inferred from the filename.

`plt.json` lists the original and backup copies of the settings. The load list in `s2_fastboot.json` points to `/cali/sdr/nvram/` for `amt.bin`, `cp_nvram.bin`, `rf_nvram.bin` and `share_info.bin`. It points to `/vendor/modem_firmware/sparrow2/` for the other eight files. Copies in `/cali` may differ in size from those listed above.

## Decrypted images in 0200

All five plaintext images come from `firmware/0200/radio/`. Their sizes and digests match `verify.json`. Each expected `plain_cksum` equals the calculated value. The set lacks a separate plaintext copy of the modem `bootarea.img`.

| Image | Bytes | `plain_cksum` | SHA-256 |
| --- | --- | --- | --- |
| `ap.bin` | 361344 | `0x9a593cc3` | `9a2ad342557af143fbeffe813de4709dee4de98617779f64c5d0ec3995e9c53b` |
| `cp.bin` | 515616 | `0xdd71e0aa` | `78ddf1cf7ec7838cc8da1f01ad9a8d96975ca4c02877528a14258408b2ab043f` |
| `dsp.bin` | 255168 | `0x4c3abff6` | `1ef3fb1519e68573a60e7f7eaa6d8ddcf5378e4b498d7b553458eb57e88b452e` |
| `l1c.bin` | 646336 | `0xf151816d` | `80531cef95464597beb4aedded178333085829515136e0226c1ffa4d35e74539` |
| `scp.bin` | 46208 | `0x590559b3` | `c507634fed4c827590cca5c64408773d6dc7f2cdf10ff3537764698bdd16d483` |

## Sparrow2 bootloader in the 0200 capture

The 163,840-byte RAM capture contains readable LK code. The strings `SPARROW2_WA151_TEST`, `P4KKA_LOCAL` and `Apr 21 2026 04:20:59` identify the build. The [image tree](0200-tree.md) marks this as partial.

The modem `bootarea.img` header lists 87,088 bytes for `BLLK` and 128 for `BLFA`. The expected `BLFA` area of the capture still matches the ciphertext at the same offsets in the original file. The first 87,232 bytes sum to `0xc1783bd5` against an expected `0xe6267dbf`. Five complete modem images and the LK code from memory are available. Full decryption of the sixth image remains unconfirmed.

## Comparison with 0200

Each release links to its image catalogue. The plaintext count covers only the five complete decrypted images listed above. The `5/5` links lead to verification reports. Plaintext copies are unavailable for `0300` and `0400`. Under the [comparison rules](../versions.md), none of their TBIE modem containers matched a container with available plaintext.

| Release | Plaintext | Matches to 0200 by SHA-256 | `ap.img` bytes | `cp.img` bytes | `wms.json` bytes |
| --- | --- | --- | --- | --- | --- |
| [0200](../releases/0200-images.md) | 5/5 | 5/5 | 361952 | 516256 | 1714 |
| [0300](../releases/0300-images.md) | 0/5 | — | 361952 | 516256 | 1714 |
| [0400](../releases/0400-images.md) | 0/5 | — | 362176 | 516192 | 1714 |
| [0500](../releases/0500-images.md) | 5/5 | 1/5 | 362176 | 516192 | 2556 |
| [0600](../releases/0600-images.md) | 5/5 | 1/5 | 363200 | 516192 | 2556 |
| [0700](../releases/0700-images.md) | [5/5](../../../../firmware/0700/radio/verify.json) | 1/5 | 363200 | 516192 | 2556 |

Of the five complete plaintext images, only `scp.bin` matches across releases. The file from `0200` and three later copies share a SHA-256 digest. Their packaged `scp.img` files differ. The `BLM0`, `CP2` and `L1C2` chunks were checked separately. A matching chunk alone does not establish a whole-image match.

| Plaintext file | Source | Identical copies | Bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| `scp.bin` | 0200 | 0500 · 0600 · [0700](../../../../firmware/0700/radio/scp.bin) | 46208 | `c507634fed4c827590cca5c64408773d6dc7f2cdf10ff3537764698bdd16d483` |
| `scp_BLM0.bin` | 0200 | 0500 · 0600 · 0700 | 46188 | `9362ef18682cffc65ff14dc9b95fcd96e2589d18eb4da514508c6f7f9da43c9f` |
| `cp_CP2.bin` | 0500 | 0600 | 58612 | `d0fde7fbc6f3eafb6d3f588afa3e29518a7cb191696395dbe8919457af44e258` |
| `l1c_L1C2.bin` | 0500 | 0600 · 0700 | 331064 | `dba2538684da201a1a3eef6b4431975cbfb0dd3c8c1b0c62b7b82af5a2f40001` |

The source column gives the earliest release with a verified plaintext copy. Each listed release already contains its own copy, counted once. Of the six SDRH files, only pwr.bin in 0700 ([extraction](../../../../UNPACK-EN.md#ota)) differs from `0200`. The `s2_fastboot.json` and `wlm_cfg.json` files match across all six releases.

## Wi-Fi and Bluetooth in 0200

The module list loads `cfg80211.ko` followed by `aic8800m80x2p_fdrv.ko`. Driver version `6.4.3.0` references both D80 and D80X2 image names. Of those images only `fmacfw_8800D80_pcie.bin` ships in this release, at 316076 bytes. Bluetooth settings are in `aicbt.conf`.

Every release has one AIC entry in `wms.json`. In `0300` and 0400 this file matches `0200`. From 0500 onward it includes a 24-entry `ble_recv_whitelist` and a `quick_con_info` section. Digests stay constant for `fmacfw_8800D80_pcie.bin` and `aicbt.conf`, while `aic8800m80x2p_fdrv.ko` has a distinct digest in each release.

**Observed in 0200.** The Android property snapshot shows `service_sdrs_agent`, `service_wlm` and `conn_network` as `running`. The process list includes `cfg80211`, `irq/423-aicwf_p` and `hci0`. The snapshot does not identify which image the driver loaded.

---

[Services and files by function](files.md) · [Protected vendor file catalogue](vendor.md)
