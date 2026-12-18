# Extracting WA151 01.00.0700 plaintext images

[Home](README.md) · [Image catalogue](docs/wa151/en/releases/0700-images.md)

Run these commands at the repository root with Python 3.11 or later. The main tool uses the standard library and runs no firmware code. Run `git lfs pull` after cloning. All 43 inputs take 477.8 MiB. Extracting the 41 plaintext files adds about 105.3 MiB. The system archive is handled separately.

```sh
python -I -B tools/unpack.py verify
python -I -B tools/unpack.py all --out work
```

The first command checks sizes and SHA-256 digests against the [manifest](manifest.json). The second repeats the checks and creates five directories. Choose a new `--out` for another run. The individual commands below create separate subdirectories.

## E3

```sh
python -I -B tools/unpack.py e3 --out selected
```

The [E3 module](tools/e3.py) uses a fixed layout for the five `0700` plaintext streams. Offsets start at the beginning of each payload. The tool produces 49 files in `selected/e3/` without needing the original IMaH headers.

| Input | Output |
| --- | --- |
| `bootloader_0700.bin` | `BLLK.bin` and `BLFA.bin` |
| `m7firmware_0700.bin` | `M7FW.bin`, `REC1.bin` and derived records |
| `normal_0700.bin` | Kernel, IKCONFIG, vDSO, three DTBs and initramfs |
| `scp_0700.bin` | `BLM0.bin` |
| `tos_0700.bin` | `LATF.bin` and `TZOS.bin` |

Initramfs links are recorded in `*.symlink.txt` and `SYMLINKS.tsv`. The 150 entries in `REC1.records.tsv` are candidates. The last two overlap field data. Use `REC1.bin` for exact boundaries.

## Sparrow2

```sh
python -I -B tools/unpack.py radio --out selected
```

The [tool](tools/unpack.py) checks five streams and seven chunks against [verify.json](firmware/0700/radio/verify.json). In `selected/radio/` it saves the four BLLK chunks from AP, CP, DSP and L1C plus CP2, L1C2 and the SCP BLM0. It drops trailing alignment bytes. No complete plaintext modem `bootarea.img` has been verified for `0700`.

## Peripherals

```sh
python -I -B tools/unpack.py peripherals --out selected
```

The [peripheral module](tools/peripherals.py) verifies ten `.out` files and records types, sizes and SHA-256 digests in `selected/peripherals/manifest.json`. It extracts four UC6580 segments and assembles `uc6580/application.bin` from seven LZO blocks. The tool checks Adler-32 and the final SHA-256 digest. The application is 425,568 bytes. For `mc01`, `mc02`, BK1661 and six battery modules, use the original `.out` files. Further extraction of those nine files is unverified.

## ADS-B trusted application

```sh
python -I -B tools/unpack.py ta --out selected
```

The verified ELF comes from `0600`. The tool saves three `PT_LOAD` segments in `selected/ta/`, with a record of their addresses, flags, file sizes and memory sizes. Each binary contains only the original file bytes. Zero-filled memory is omitted.

## ML models

```sh
python -I -B tools/unpack.py ml --out selected
```

Twenty of the 87 files match `0200`. Each `selected/ml/<name>.json.eng/` contains `header.bin`, the original `graph.json` and `tail.bin` with all remaining bytes, including alignment. The 12-byte header holds the little-endian marker `0x12345600` followed by an eight-byte JSON length. Concatenating the three outputs in order reconstructs the original stream. The tool preserves the binary tail without interpreting it.

## OTA

The [release manifest](firmware/0700/package/wa151.cfg.xml) was extracted from `wa151.cfg.sig`. The [0700-open.zip](firmware/0700/ota/0700-open.zip) archive was built for research and differs from the original `0802`. The [entry list](firmware/0700/ota/ota-files.json) gives sizes and SHA-256 digests for all 68 entries.

```sh
git lfs pull
python -I -B tools/filesystem.py verify
python -m pip install Brotli
python -B tools/filesystem.py all --extract
```

The [script](tools/filesystem.py) writes to `work/fs/`. A full filesystem extraction adds about 1.6 GiB. Use a fresh `--out` directory for another run. Replace `all` with a single task to select specific data.

| Task | Result |
| --- | --- |
| `metadata` | Four META-INF files and `compatibility.zip`. No update code is run. |
| `system` | Rebuilds ext4 from `system.new.dat.br` using `system.transfer.list`. Requires Brotli. |
| `squashfs` | Extracts `squashfs.img`. |
| `vendor` | Restores 59 open files including six SDRH files. Protected IMaH containers and the ext4 journal are excluded. The full `vendor.raw.img` is available in the [0700 release](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases/tag/v01.00.0700). |
| `sdrh` | Only the six Sparrow2 data files. Checks SDRH headers and lengths. |
| `blocks` | Only the three `system.*` entries, including the empty `system.patch.dat`. |

`all` combines the first four tasks without duplication. For `system` and `squashfs` add `--extract` to expand verified images with 7-Zip supporting Ext and SquashFS. Tested with 7-Zip 26.04. Supply `--seven-zip "path to 7z.exe"` if needed. The 168 symlinks are recorded in `system-symlinks.json` without creating links on the host. A 7-Zip warning about data beyond the ext4 volume refers to trailing data in `system`. The digest covers the entire image.

Use `e3` for plaintext boot images. For verified plaintext originating in protected `vendor` containers, use `radio`, `ml` and `ta`. The original ZIP, signed modules, `vendor.new.dat.br` and encrypted images are unnecessary.

## Provenance

The manifest records the actual source copy in `source_release`. For identical peripherals, `first_verified` preserves the earliest confirmed match. See the [matching rules](docs/wa151/en/evidence.md). SHA-256 checks establish agreement with the project manifest. They do not authenticate the original DJI signature.
