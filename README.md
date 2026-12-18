# DJI Lito X1 · WA151

**[Справочник](docs/wa151/ru/README.md) · [Handbook](docs/wa151/en/README.md) · [Распаковка](UNPACK-RU.md) · [Extraction](UNPACK-EN.md)**

## 01.00.0700

В набор `0700` входят 41 проверенная расшифровка, XML-манифест и архив открытых системных данных. [Дерево образов](docs/wa151/ru/firmware/0700-tree.md) показывает полную структуру выпуска. В [каталоге](docs/wa151/ru/releases/0700-images.md) имена без ссылок относятся к исходному исследованию. Для сравнения сохранены страницы справочника `0200–0700` с базовой версией `0200`.

This checkout contains 41 verified plaintext files for `0700`, the XML manifest and an archive of open system data. The [image tree](docs/wa151/en/firmware/0700-tree.md) covers the entire release. Unlinked paths in the [catalogue](docs/wa151/en/releases/0700-images.md) refer to the original research workspace. The handbook covers `0200–0700` with `0200` as its baseline.

| Данные · Files | Количество · Count | Байт · Bytes | Источник · Source |
| --- | ---: | ---: | --- |
| [E3](firmware/0700/nested) | 5 | 24 398 112 | 0700 |
| [Sparrow2](firmware/0700/radio) | 5 | 1 826 336 | 0700 |
| [Периферия · Peripherals](firmware/0700/modules) | 10 | 3 942 339 | 0700 |
| [ADS-B · ELF](firmware/0700/ta) | 1 | 128 400 | 0600 |
| [Модели · Models](firmware/0700/ml) | 20 | 81 145 036 | 0200 |
| [XML](firmware/0700/package/wa151.cfg.xml) | 1 | 12 521 | 0700 |
| [Системные данные · Open system data](firmware/0700/ota/0700-open.zip) | 1 | 389 583 238 | 0700 |
| **[SHA-256 · manifest.json](manifest.json)** | **43** | **501 035 982** | |

[Правила сопоставления](docs/wa151/ru/evidence.md) · [How matches were established](docs/wa151/en/evidence.md) · [Все выпуски · Release index](docs/WA151-ARCHITECTURE-2026-12-18.md)

## Быстрый старт · Quick start

Python 3.11+ · Git LFS

```sh
git lfs install
git lfs pull
python -I -B tools/unpack.py verify
python -I -B tools/unpack.py all --out work
python -I -B tools/filesystem.py verify
```

Скрипты проверяют SHA-256 и сохраняют результаты в `work/`. Для [распаковки системных данных](UNPACK-RU.md#ota) нужны Brotli и 7-Zip. Архив `0700-open.zip` содержит 68 элементов. Из `vendor` исключены все 109 защищённых контейнеров. Для 26 из них сохранены проверенные открытые копии отдельно, для остальных 83 расшифровки нет. Исходный пакет, смешанный ZIP `0802` и дубли распакованных файловых систем не включены. Набор предназначен только для изучения.

The scripts check SHA-256 and write results to `work/`. To [extract system data](UNPACK-EN.md#ota), install Brotli and 7-Zip. The `0700-open.zip` archive holds 68 entries. All 109 protected `vendor` containers were excluded. Verified plaintext for 26 is stored separately. The other 83 lack verified plaintext. The original package, mixed `0802` ZIP and duplicate filesystem trees are omitted. This is a research collection and cannot be flashed.

![WA151 0700 image tree](docs/wa151/figures/WA151-0700.png)

The [repository license](LICENSE) applies to original project work. Third-party firmware remains subject to its owners’ rights.
