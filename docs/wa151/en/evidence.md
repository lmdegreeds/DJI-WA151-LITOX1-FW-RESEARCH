# Sources and verification

> [0700 checkout](../../../README.md) · [Extraction](../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[Contents](README.md) · 2026-12-18

## How plaintext is attributed

The [0200 main slot](releases/0200-images.md) is the baseline. The [summary](versions.md) counts each verified image once per release. The Source column identifies the release holding the verified plaintext.

- **Peripherals.** Matching requires the same variant, full signed-file SHA-256 and `md5_unsign` in both manifests. The earliest verified `.out` is cited. For `0200`, `mc01` comes from `0500`, while `mc02` and all six batteries come from `0600`.
- **IMaH images.** For E3 and `vendor`, the full ciphertext digest and header must match, including encryption parameters and chunk descriptors. Only the signature, `anti_version` and header-dependent `encr_cksum` may differ. A local plaintext file takes priority, followed by a file with a fully matching header. Size and `plain_cksum` alone are insufficient.
- **Scope.** All 87 ML files in `0300` match `0200`. Only 20 models per release match in `0400–0700`. No matches to preserved plaintext Sparrow2 images were confirmed for `0300` and `0400`. Matching chunks alone cannot establish a whole-image match.

| Group | Files in own release | Additional matches | Coverage across releases |
| --- | --- | --- | --- |
| Peripherals | 21 | 35 | 56/60 |
| TA | 8 | 10 | 18/24 |
| ML · main slot | 87 | 167 | 254/522 |

Counts measure availability per release. One file may match multiple releases. The attribution script uses verified source files only.

## Checking this checkout

Run `python -I -B tools/unpack.py verify` at the repository root to verify the `0700` files. The [extraction guide](../../../UNPACK-EN.md) covers each format. The six-release audit below used the full local collection, including the original encrypted packages.

## Results

| Data | Checks |
| --- | --- |
| 6 tar packages | 12 entries each. Sizes and MD5 values for all 66 signed modules matched the XML. |
| IMaH | Payload SHA-256 digests matched the headers of 6 manifests, 66 modules, 30 boot containers and 654 files in `vendor`. |
| 5 plaintext OTAs | Verified `md5_unsign`, build number, CRCs for all 80 entries and matching SHA-256 digests for all 60 local copies outside `META-INF`. |
| 20 `range_sha1` values | Checked 2 range digests each for `system` and `vendor` in every OTA. Three files required a trailing zero block. |
| 18 491 files | Compared `system`, `vendor` and SquashFS trees. In all 6 releases, paired copies of `dcam_camera3`, `perception` and `service_wlm` matched. |
| 15 plaintext E3 images | Checked payload sizes against IMaH and files against `SHA256SUMS.txt`. Also checked `M7FW` and `REC1` lengths against standalone chunks. |
| 21 `.out` files | Plaintext MD5 digests matched `md5_unsign` in the corresponding module entries. |
| 20 Sparrow2 streams | Compared recorded `plain_cksum` values and checked SHA-256 digests for streams and 28 chunks against `verify.json`. |
| 8 TAs and 174 ML files | Checked ELF64 magic and class on TAs and file SHA-256 digests. Compared two sets of 87 ML files with the extraction report. |

## Block verification

For `0300–0500` the saved `vendor.raw.img` contains 116735 blocks. The `vendor.transfer.list` explicitly requests zeroing `[116735,116736)`. The second `range_sha1` for `vendor` includes 4096 zero bytes supplied in memory. In `0600` and `0700` this block is present in the file. Whole-file digests always refer to bytes as stored on disk.

See the [release index and individual pages](versions.md) for the values. RSA verification against a trusted root key was outside the audit. Windows extraction left empty files in place of some symlinks. Runtime observations come from the `0200` capture.

## Format and security references

The [IMaH parser](https://github.com/o-gs/dji-firmware-tools/blob/master/dji_imah_fwsig.py) helps interpret the header fields. [OP-TEE](https://optee.readthedocs.io/en/stable/general/security_scope.html) and [Android dm-verity](https://source.android.com/docs/security/features/verifiedboot/dm-verity) document the trusted execution boundary and block verification. The [security chapter](security.md) discusses the evidence specific to Lito X1.

---

[WA151 release differences](versions.md) · [Contents](README.md)
