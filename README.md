# DJI Lito X1 · WA151 firmware

[Handbook](docs/wa151/en/README.md) · [Compare versions](docs/wa151/en/versions.md) · [Downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) · [Extraction guide](UNPACK-EN.md)

The handbook follows six firmware versions from `01.00.0200` to `01.00.0700`. The tree below shows the `0200` baseline, Android build `30090`. Its E3 partitions came from a separate main-slot capture. A check mark indicates available data, including verified matches from other versions.

[![WA151 01.00.0200 firmware tree with the update package, E3 and M7 boot images, filesystems and Sparrow2](docs/wa151/figures/WA151-0200.png)](docs/wa151/figures/WA151-0200.png)

[Read the 0200 tree](docs/wa151/en/firmware/0200-tree.md) · [Open the vector diagram](docs/wa151/figures/WA151-0200.svg) · [How matches were verified](docs/wa151/en/evidence.md)

## Firmware downloads

Choose a version on GitHub Releases. Each ZIP can be extracted independently. All archives for a version share one directory, so you can also extract them together. The downloads preserve encrypted images, plaintext files and duplicate filesystem representations where available. They exclude user data, device-specific settings, calibration dumps and logs.

| Version | Downloads | Contents |
| --- | --- | --- |
| [01.00.0200](docs/wa151/en/firmware/0200-tree.md) | [Release assets](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases/tag/v01.00.0200) | Main-slot firmware partitions, filesystem TARs, E3 and Sparrow2 files |
| [01.00.0600](docs/wa151/en/firmware/0600-tree.md) | [Release assets](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases/tag/v01.00.0600) | OTA files, raw system and vendor images, E3 and Sparrow2 files |
| [01.00.0700](docs/wa151/en/firmware/0700-tree.md) | [Release assets](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases/tag/v01.00.0700) | OTA files, raw images, bootloader and M7 images, E3 and Sparrow2 files |

For `0300`, `0400` and `0500`, see the [documentation index](docs/WA151-ARCHITECTURE-2026-12-18.md). The catalogues inventory the original research collection. Some entries have no downloadable file.

Each release includes `SHA256SUMS.txt` for the ZIPs and `FILES.sha256` for their contents. Download the files for one version into a separate folder. Run these checks there with GNU Coreutils, first after downloading and then after extracting.

```sh
sha256sum --check --ignore-missing SHA256SUMS.txt
sha256sum --check --ignore-missing FILES.sha256
```

## Files in the Git checkout

The [0700 catalogue](docs/wa151/en/releases/0700-images.md) links to 41 verified plaintext files, the XML manifest and a reduced archive of open system data. The source column identifies the version that supplied each file.

| Files | Count | Bytes | Source |
| --- | ---: | ---: | --- |
| [E3](firmware/0700/nested) | 5 | 24,398,112 | 0700 |
| [Sparrow2](firmware/0700/radio) | 5 | 1,826,336 | 0700 |
| [Peripherals](firmware/0700/modules) | 10 | 3,942,339 | 0700 |
| [ADS-B ELF](firmware/0700/ta) | 1 | 128,400 | 0600 |
| [ML models](firmware/0700/ml) | 20 | 81,145,036 | 0200 |
| [XML](firmware/0700/package/wa151.cfg.xml) | 1 | 12,521 | 0700 |
| [Open system data](firmware/0700/ota/0700-open.zip) | 1 | 389,583,238 | 0700 |
| **[SHA-256 manifest](manifest.json)** | **43** | **501,035,982** | |

### Extract the checkout

Run these commands at the repository root with Python 3.11 or later and Git LFS installed.

```sh
git lfs install
git lfs pull
python -I -B tools/unpack.py verify
python -I -B tools/unpack.py all --out work
python -I -B tools/filesystem.py verify
```

The scripts verify SHA-256 and write extracted files to `work/`. To [extract system data](UNPACK-EN.md#ota), install Brotli and 7-Zip. The 68 entries in `0700-open.zip` exclude all 109 protected `vendor` containers. Verified plaintext is available separately for 26 of them. The [0700 release](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases/tag/v01.00.0700) includes the full `vendor.raw.img`.

These files are for offline research. The collection is unsuitable for flashing. The [license](LICENSE) covers original project work. Third-party firmware remains subject to its owners’ rights.
