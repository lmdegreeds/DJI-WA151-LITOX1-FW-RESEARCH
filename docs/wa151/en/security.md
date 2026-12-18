# Encryption, signing and trusted execution

> [0700 checkout](../../../README.md) · [Extraction](../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[Contents](README.md) · 2026-12-18

The firmware combines confidentiality, authenticity, integrity checking and version policy. Each mechanism addresses a different question.

| Layer | Marker | Scope |
| --- | --- | --- |
| IMaH v2 | `IM*H`, `PRAK` | Project analysis identifies RSA-3072 signing. The observed signature field spans 384 bytes. PRAK labels a verification key role. |
| Payload | SHA-256 | Payload digest in the header. Encrypted images hash ciphertext. |
| `STUE` | AES-CTR | Outer modules including 0802, battery, ESC and GNSS. |
| `STBE` | AES-CTR | E3 boot images, trusted applications, DSP and ML files. |
| `TBIE` | AES-CTR | Sparrow2 software images. The tag gives no evidence of the over-the-air cipher. |
| LOGH v03 | AES-128-CTR | Project analysis links log body protection to the device and AMT. Examined logs contain tar.gz archives. |
| XML / OTA | MD5 · SHA-1 · CRC | Checks for module files, block ranges and ZIP entries respectively. These alone cannot authenticate the publisher. |
| `/system` | dm-verity | Block integrity at read time. Contents remain readable. |
| `antirollback` | `anti_version` | XML policy and per-image fields. The package cannot establish current device counter values. |

Project analysis places AES-ECB at the content-key wrapping layer and CTR on the data. STUE, STBE and TBIE are container identifiers. Algorithm attribution follows code and format analysis. The inventory script independently checks sizes and digests. It does not validate RSA against a trusted root or independently decrypt the images. [IMaH · o-gs](https://github.com/o-gs/dji-firmware-tools/blob/master/dji_imah_fwsig.py) · WA151 · TEE

## Reading a header

`wa151.cfg.sig` has an empty encryption field and readable XML. `0802` specifies STUE. The `normal.img` header is 896 bytes because it has 22 descriptors. `scp.img` has one descriptor and a 224-byte header. The familiar `0x260` payload start applies to the single-descriptor layout with a 384-byte signature.

`vendor` contains 103 STBE containers (87 `.eng.enc` files, 12 `.fw` and 4 `.ta`) and 6 TBIE containers. All 109 specify `PRAK` and a 384-byte signature. ZIP, Brotli, ext4 and SquashFS handle packaging, compression or storage. IMaH headers alone cannot establish whether user data is encrypted at rest.

## Protection by release

All 66 signed modules across the six packages carry `STUE`. Each release has five inner E3 images tagged `STBE`. XML `antirollback` is 0 in `0200–0500` and 1 in `0600–0700`. The same change appears in `anti_version` for `0802` and all five inner images. All six XML manifests set `enforce` to 1.

**Containers and plaintext files**

[0200](releases/0200-images.md) · [0300](releases/0300-images.md) · [0400](releases/0400-images.md) · [0500](releases/0500-images.md) · [0600](releases/0600-images.md) · [0700](releases/0700-images.md)

## OP-TEE trusted applications

Linux clients reach the TEE via `libteec.so`. The device tree declares `linaro,optee-tz`. Project analysis maps the files below to four roles. The table pairs [0200](releases/0200-images.md) containers with their plaintext ELFs. Roles were identified using `0200` and `0600`. [OP-TEE](https://optee.readthedocs.io/en/stable/general/security_scope.html)

| TA | File | Bytes .ta | ELF 0200 · bytes | Client | Role |
| --- | --- | --- | --- | --- | --- |
| FW Verify | `09db16c0-873b-4fed-b87ea5d2b86293a2.ta` | 211584 | 210632 | `libfw_util_ca.so` | Image verification and loading |
| AMT | `e91c9402-64a0-470f-88e7bf5d3c606b6a.ta` | 284384 | 283424 | `libamt_util.so` | Device data, secure storage and logging |
| NFZ | `789463d1-d97d-4e90-a2f6039376e92644.ta` | 356256 | 355312 | `libnfz_util_ca.so` | Geozone data processing |
| ADSB | `ad09a153-f7b6-4dea-8d3034d070d0dc73.ta` | 129344 | 128400 | `libadsb_util.so` | ADS-B cryptographic operations |

RPMB provides replay-protected storage. SELinux constrains process operations. This study does not establish the internal RPMB layout or actual key lifecycle on a particular aircraft. The ADSB TA alone cannot establish receiver presence. [Android dm-verity](https://source.android.com/docs/security/features/verifiedboot/dm-verity)

[Protected vendor file catalogue](firmware/vendor.md) · [Sources and verification](evidence.md)

---

[Protected vendor file catalogue](firmware/vendor.md) · [WA151 release differences](versions.md)
