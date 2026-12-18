# DJI Lito X1 · 01.00.0600 · Образы

> [В репозитории есть образы 0700](../../../../README.md) · [Распаковка](../../../../UNPACK-RU.md). Остальные пути относятся к исходному исследованию.

[Все версии](../versions.md) · [Релиз](0600.md) · **Образы** · [Программы и настройки](0600-files.md) · [Дерево образов](../firmware/0600-tree.md) · [English](../../en/releases/0600-images.md)

[0200](0200-images.md) · [0300](0300-images.md) · [0400](0400-images.md) · [0500](0500-images.md) · **0600** · [0700](0700-images.md)

Здесь отдельно перечислены образы разделов, защищённые контейнеры и доступные открытые файлы. Размеры даны в байтах. Короткие хеши — первые 12 знаков SHA-256. Прочерк означает, что проверенная расшифровка не найдена ни в одном выпуске.

Базовый каталог — [0200](0200-images.md). В таблицах указан источник каждой заимствованной расшифровки.

## Система и образы разделов

Расшифрованный `0802` содержит ZIP. Файлы `*.raw.img` восстановлены из блочных данных. Остальные пять образов взяты непосредственно из ZIP.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `0802_0600.dec.bin` | 640228000 | `56c3f597bf43b82cfeed35debcd6293108ddbfa2b33e14aa20a2378142e4f137` |
| `system.raw.img` | 603979776 | `8dff6fe1ffd049daff3932ac24438a07803c63912c362776b32d55c16510b621` |
| `vendor.raw.img` | 478150656 | `0332e1c3b421d8d298fe039e5c0afaa1aa23b0c97c899c618ba86e2e283efc0b` |
| `squashfs.img` | 80392192 | `67f73b63e6046b568154cee4d22d3bc2cce161fa78c02b850f2ccad8412d6d21` |
| `bootarea.img` | 3335072 | `e29ae67d1b10ede3a191be0aeb8fcf53fb2a991690049f7fc7f3f3beddb44457` |
| `normal.img` | 21546016 | `43806ed6fc3e7739de11512516b14bfcfa9a8752ed5fb376ffc5a9861cc0d547` |
| `scp.img` | 119616 | `5bfe318e8c335f61de700e90d95876bb6b7f26c214daf1e0974e6d1cad005f1f` |
| `tos.img` | 570016 | `5b7498adcf2f02e190e08d65ce4a18a6e84950c86ad67fde1c193821473f37f4` |

**Пути в проекте.** `firmware/0600/` · `firmware/600/extracted/`

## Загрузочные образы E3

`bootloader` и `m7firmware` находятся в `bootarea.img` по смещениям `0x400` и `0x150000`. Столбец IMaH показывает точную длину контейнера с заголовком и подписью. Состав и размеры блоков прочитаны из дескрипторов. Подробности приведены в [главе о загрузке](../firmware/boot.md).

| Образ | IMaH | SHA-256… | auth / enc | anti | Блоки | Открытая копия |
| --- | --- | --- | --- | --- | --- | --- |
| `bootloader` | 238112 | `b3c3f1794494` | PRAK / STBE | 1 | BLLK + BLFA | `bootloader_0600.bin` |
| `m7firmware` | 1958816 | `445719146d95` | PRAK / STBE | 1 | M7FW + REC1 | `m7firmware_0600.bin` |
| `normal` | 21546016 | `43806ed6fc3e` | PRAK / STBE | 1 | KERN, KN01…17, LRFS, LDTB, DTB2, DTB3 | `normal_0600.bin` |
| `tos` | 570016 | `5b7498adcf2f` | PRAK / STBE | 1 | LATF + TZOS | `tos_0600.bin` |
| `scp` | 119616 | `5bfe318e8c33` | PRAK / STBE | 1 | BLM0 | `scp_0600.bin` |

`M7FW` · 1564926 байт · `REC1` · 393232 байт. Размеры сверены с отдельными файлами.

### Расшифрованные данные без обёртки

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `bootloader_0600.bin` | 237472 | `5be9e6f0be18c502149f0f5ca9f5f3aaf24423ef2993202b79e1365dcd14e969` |
| `m7firmware_0600.bin` | 1958176 | `1f3d3682771212d0b3f283c8fc97f77273534144394f1769b55da5c092d4b4d7` |
| `normal_0600.bin` | 21544736 | `03e12b996f3e3d0ce16db1541e06eb66c9f9a21415becd40691161d047177b42` |
| `scp_0600.bin` | 119008 | `b55d2aae7f0c6ddc61a96db3c9ab3f0b40501c9ec442387afe04359752ce3c00` |
| `tos_0600.bin` | 569376 | `59e5781fd7489f99a4c7d4990cfaffc2d30d7e31e9fc09dceb1b8e1cc8af458e` |

### Извлечённые компоненты

`BLLK` и `BLFA` относятся к загрузчику, `M7FW` и `REC1` — к полётному контроллеру. В `normal` входят ядро, деревья устройств и начальная файловая система. В `scp` хранится `BLM0`, в `tos` — `LATF` и `TZOS`.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `bootloader_0600/BLFA.bin` | 128 | `4fa6c28f1425cb25d2a8fbded0488feda9d0bb66fd662dc2bb4e049c4fdd6b57` |
| `bootloader_0600/BLLK.bin` | 237328 | `9576cd5ff98afee138c87f00c1390ad75de66eeea5972fb5b1edf37a03cef875` |
| `m7firmware_0600/M7FW.bin` | 1564926 | `9feb5032dc2661e330374bd4b157a61f6e91c4881da329209980357cfbf67524` |
| `m7firmware_0600/REC1.bin` | 393232 | `91a07545073cfa2a5e410c0bfb46bee2fdeeb429791dc118f5fd82fc49cf9769` |
| `m7firmware_0600/REC1.trailing.bin` | 381832 | `d805a905c2ced9e749818ccac9bb65ce98533f2251a309178fa54e5eb040c65c` |
| `normal_0600/DTB2.dtb` | 234850 | `3534fcb0cd8b09cd4b3601d099be9253b52798fb0c56a9918d17af42b6a97f44` |
| `normal_0600/DTB2.dts` | 516811 | `9e95b9d3b3b01bb923ed93d58beffdf76a41b6d38101f5c8d64087089f26c282` |
| `normal_0600/DTB3.dtb` | 235001 | `b348d1af06320816b4c26680d4b61ed20e02c8e558cbcc15012df807abf4c9a4` |
| `normal_0600/DTB3.dts` | 516679 | `21ccbe968d22bccf52236f101d48796dfbebb885a8d8415e36f1a7f61766b730` |
| `normal_0600/kernel.ikconfig` | 180637 | `f9dac27c19407af0c5eb17c76f2612ceb3ec454153f44f7f90da9f52183d72c5` |
| `normal_0600/kernel.Image` | 18024456 | `52feaace624832f81f28c07930190042fed393b176224772bc726f0f63f57ee2` |
| `normal_0600/LDTB.dtb` | 234850 | `3534fcb0cd8b09cd4b3601d099be9253b52798fb0c56a9918d17af42b6a97f44` |
| `normal_0600/LDTB.dts` | 516811 | `9e95b9d3b3b01bb923ed93d58beffdf76a41b6d38101f5c8d64087089f26c282` |
| `normal_0600/vdso.so` | 1824 | `dc99b211a0d5cbd0119d4f53da09cd1afe4ae85545d62511e4831466c3518e85` |
| `scp_0600/BLM0.bin` | 118988 | `71d993fa49385f55f2252ef66e84306a5b310f3cc9ab7f35b6f7c447d45b97ad` |
| `tos_0600/LATF.bin` | 37184 | `48f40427d60c5aa99b89722caa6d9ef4695234c566051ea97af0f429bb3dbd8a` |
| `tos_0600/TZOS.bin` | 532192 | `039dc40c54d17abc3a8fad8132cf7b53c5c1df7f8cc905c69b259db5ed2274fa` |

<details>
<summary>Начальная файловая система · initramfs (31)</summary>

| Файл | Байт | SHA-256 |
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
| `init.rc` | 33606 | `e8252876ec51037342ba6776550100188ee9e6d39a5d0a78a4cd4f28ee07bb55` |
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
| `verity_key` | 524 | `d5f881f412e0793e44ddbc7917c92e48ad24fdfa6b8a1b7c5be4bbe5ebd9b08e` |

</details>

В `analysis` сохранены копия `M7FW` и образ с заголовком. Данные после первых 640 байт образа совпали с расшифрованным `m7firmware`. Эти два файла не увеличивают число самостоятельных расшифровок.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `m7firmware_0600_plain.img` | 1958816 | `f58910cfe103d86164a24ee5fd107c8d04d17c685add302228c0431986084c3d` |
| `M7FW_0600.bin` | 1564926 | `9feb5032dc2661e330374bd4b157a61f6e91c4881da329209980357cfbf67524` |

## Периферийные модули

Расшифровано **10/10**. Учитывается и файл другого выпуска, если совпадают полный SHA-256 подписанного модуля и `md5_unsign`. При нескольких копиях указан самый ранний выпуск с проверенным файлом. Прочерк означает, что подтверждённой расшифровки нет.

| Модуль | Версия | Источник | Файл | Байт | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| mc01 | 01.78.00.04 | [0500](0500-images.md) | [`mc01.out`](../../../../firmware/0700/modules/mc01.out) | 64160 | `c6bd3a04cc90df48c3ae722ee3e9522aa10a755e9fa61e50e32ffb5c702fbcdd` |
| mc02 | 01.78.01.14 | `0600` | [`mc02.out`](../../../../firmware/0700/modules/mc02.out) | 84793 | `8551f18189cfef3cb693b490bfcac57a0aec5b0220dbde667a40162a4a62a4ac` |
| B38P | 97.00.01.26 | `0600` | `b38p.out` | 208704 | `b40c718780a2837f7d4876250ed88d5d8f963ca747661caff1e76d1ec21c2bc9` |
| B39P | 98.00.01.26 | `0600` | `B39P.out` | 209904 | `c4c37ffc9ac8787a877d1abac10370e0d05f2c77f9e5a0cda9864162c217357a` |
| B38K | 97.00.05.26 | `0600` | `B38K.out` | 208704 | `fcd8a18682b25e98a3c75145ec27386b7a7d841c5cec963276e92ea8e205c97e` |
| B39K | 98.00.05.26 | `0600` | `B39K.out` | 209952 | `beadf51b0ae987eb9b9be9408a97e7c94714bb0cae3311514f1493a5cf29062e` |
| BTPP | 05.00.01.26 | `0600` | `BTPP.out` | 210880 | `71c41a12f822023ec0c6db721250e4d729df8c3b966445759c69fd557b69fb70` |
| BTPK | 05.00.05.26 | `0600` | `BTPK.out` | 210880 | `0b6058afd0ec5b593ea433faed5b2ab6f26a3cb4fc5203e203519443b7761e69` |
| uc6580 | 01.05.03.01 | `0600` | [`uc6580.out`](../../../../firmware/0700/modules/uc6580.out) | 436698 | `df6c15679340bc0debaf251d296a5487cbd50e59484040d371fd13a7da6e227f` |
| bk1661 | 05.26.20.03 | `0600` | [`bk1661.out`](../../../../firmware/0700/modules/bk1661.out) | 2097184 | `16c3e0321bb97e9163acd9974f7f48b4ac3a0668900f0081d745d90eba2a0624` |

В каталоге этого выпуска также сохранены идентичные копии. Каждая из них учтена в таблице один раз.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `mc01.out` | 64160 | `c6bd3a04cc90df48c3ae722ee3e9522aa10a755e9fa61e50e32ffb5c702fbcdd` |

## Sparrow2

Пять открытых потоков и семь извлечённых блоков сверены с `verify.json`. `scp.bin` относится к модему. Образ `scp` из таблицы E3 обслуживает другую подсистему.

| Файл | Байт | plain_cksum | SHA-256 |
| --- | --- | --- | --- |
| `ap.bin` | 362592 | `0xbddc5017` | `fa1313eefcec05a204ddc2021fb91bcb518a3b308fdc58eece3ba00609ec25c8` |
| `cp.bin` | 515552 | `0x3629c1db` | `c8b4a285fac07150c9af7f39749eb7acce4f6354d113b0d99ce061e7c0ab4784` |
| `dsp.bin` | 255552 | `0x3b602abc` | `88b7564f3771dd711fd5a5bc99cf0d4d64e6b430029ef04e4c95c7616c5cdbd7` |
| `l1c.bin` | 646432 | `0xb751f960` | `55aed2a2fb19dd23713a60370e991e987dfde5029abf885c22a79f027aa29c2a` |
| `scp.bin` | 46208 | `0x590559b3` | `c507634fed4c827590cca5c64408773d6dc7f2cdf10ff3537764698bdd16d483` |

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `ap_BLLK.bin` | 362576 | `a1cc4711cefac4d2fc4a05911cb50cd3f853d878856e2cfddacfa06f4601b68d` |
| `cp_BLLK.bin` | 456920 | `fd42607fc786df377458be457080149dbbc447679c42d151fbd42300f381fa17` |
| `cp_CP2.bin` | 58612 | `d0fde7fbc6f3eafb6d3f588afa3e29518a7cb191696395dbe8919457af44e258` |
| `dsp_BLLK.bin` | 255552 | `88b7564f3771dd711fd5a5bc99cf0d4d64e6b430029ef04e4c95c7616c5cdbd7` |
| `l1c_BLLK.bin` | 315348 | `3ed63fff49c06ed6d26bdd5b8475b7b3c2a447a3370eeec03dbe72a43cf07b6d` |
| `l1c_L1C2.bin` | 331064 | `dba2538684da201a1a3eef6b4431975cbfb0dd3c8c1b0c62b7b82af5a2f40001` |
| `scp_BLM0.bin` | 46188 | `9362ef18682cffc65ff14dc9b95fcd96e2589d18eb4da514508c6f7f9da43c9f` |

## Доверенные приложения

Расшифровано **4/4**. В таблице указаны источник и SHA-256 открытого ELF. Хеши контейнеров `.ta` приведены в конце страницы.

| TA | Источник | ELF | Байт | SHA-256 |
| --- | --- | --- | --- | --- |
| FW Verify | `0600` | `fwverify_0600_plain.elf` | 210632 | `57cd06a7372f4d307e4c3704789e6456d0010c5b1e65f2c40ed40739abca3577` |
| NFZ | `0600` | `nfz_0600_plain.elf` | 359424 | `bdbc3b81da34f6007c34caa3612672019bddf1b3a9cec66b62e565cfcabe519e` |
| ADS-B | `0600` | [`ad09a153_0600_plain.elf`](../../../../firmware/0700/ta/ad09a153_0600_plain.elf) | 128400 | `1372d0aad7985281836a399c2abd13ad1b39dd1af613954b2cfc2ade1d72acf9` |
| AMT | `0600` | `amt_0600_plain.elf` | 287520 | `f8483296928657769d97b3eb794a5fd7a895b6a0dd1720d4573c461366a266b1` |

У ADS-B в `0200` и `0600` одинаковый ELF. Для `0700` выбран `0600`, поскольку совпадает также заголовок IMaH.

## Открытые модели и конфигурации

Расшифровано **20/87**. В таблице `vendor` для каждого доступного файла указаны версия-источник и путь к открытой копии.

## Защищённые файлы vendor

Пути заданы относительно `/vendor`. Хеш контейнера охватывает весь файл поставки. У `bootarea.img` метка TBIE относится к вложенному образу. Идентичность содержимого проверена отдельно по полному хешу полезной нагрузки и параметрам IMaH. [Методика](../evidence.md) · [Назначение групп](../firmware/vendor.md).

| Файл | IMaH | Байт | Контейнер · SHA-256… | Источник | Расшифровка | SHA-256… |
| --- | --- | --- | --- | --- | --- | --- |
| `etc/ml/action_caller_sub_graph.prototxt.eng.enc` | STBE | 1600 | `a3a03108a47e` | — | — | — |
| `etc/ml/action_recognition_config.json.eng.enc` | STBE | 1056 | `a21fc0c0a20f` | — | — | — |
| `etc/ml/app_cfg.json.eng.enc` | STBE | 3488 | `7f649373203b` | — | — | — |
| `etc/ml/cnntk.json.eng.enc` | STBE | 1760 | `6ab11cbbec98` | — | — | — |
| `etc/ml/dynamic_roi.json.eng.enc` | STBE | 1088 | `e84c386abb06` | — | — | — |
| `etc/ml/fcm25_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 1856 | `8701ae749ad8` | — | — | — |
| `etc/ml/fcm25_gray_to_nv12_sub_graph.prototxt.eng.enc` | STBE | 1216 | `70e3ec17a574` | — | — | — |
| `etc/ml/fcm_main_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 2112 | `049e0c6fde91` | — | — | — |
| `etc/ml/fcm_scene_classify_sub_graph.prototxt.eng.enc` | STBE | 2240 | `4beabb5721a7` | — | — | — |
| `etc/ml/fd_sub_graph.prototxt.eng.enc` | STBE | 2816 | `b43fc24d9030` | — | — | — |
| `etc/ml/feature_check_sub_graph.prototxt.eng.enc` | STBE | 2272 | `48898c61867a` | — | — | — |
| `etc/ml/gesture_pose_recog_sub_graph.prototxt.eng.enc` | STBE | 5280 | `a2be95fd1219` | — | — | — |
| `etc/ml/gfe.json.eng.enc` | STBE | 1664 | `689c0e72e14e` | — | — | — |
| `etc/ml/gray_cam_active_track.json.eng.enc` | STBE | 4160 | `9202d004ba9a` | — | — | — |
| `etc/ml/gray_mask_det_sub_graph.prototxt.eng.enc` | STBE | 3552 | `8284df5120bc` | — | — | — |
| `etc/ml/img_extract_sub_graph.prototxt.eng.enc` | STBE | 3232 | `dce8ddb1a24a` | — | — | — |
| `etc/ml/kpsdesc_extract_sub_graph.prototxt.eng.enc` | STBE | 2912 | `09d4d96dd7aa` | — | — | — |
| `etc/ml/lfe.json.eng.enc` | STBE | 2272 | `0bf128f770ba` | — | — | — |
| `etc/ml/main_cam_active_track.json.eng.enc` | STBE | 6400 | `75ee7ddbc767` | — | — | — |
| `etc/ml/omni.json.eng.enc` | STBE | 960 | `80f590f57f4c` | — | — | — |
| `etc/ml/omni_post_process_sub_graph.prototxt.eng.enc` | STBE | 1248 | `51d7fd619538` | — | — | — |
| `etc/ml/omni_tracking_sub_graph.prototxt.eng.enc` | STBE | 3040 | `84d3c91f2b12` | — | — | — |
| `etc/ml/pose3d.json.eng.enc` | STBE | 1536 | `8b648807b124` | — | — | — |
| `etc/ml/pose3d_sub_graph.prototxt.eng.enc` | STBE | 3040 | `62d30dfdc143` | — | — | — |
| `etc/ml/pose3d_wavehand.json.eng.enc` | STBE | 768 | `6914857e43b1` | — | — | — |
| `etc/ml/pose_preproc_config.json.eng.enc` | STBE | 704 | `c24bc12f058c` | — | — | — |
| `etc/ml/reid.json.eng.enc` | STBE | 3584 | `0084b6e05883` | — | — | — |
| `etc/ml/reid_car.json.eng.enc` | STBE | 3808 | `27f6ed29d276` | — | — | — |
| `etc/ml/reid_sub_graph.prototxt.eng.enc` | STBE | 2240 | `228383f23eb2` | — | — | — |
| `etc/ml/scene_classify_config.json.eng.enc` | STBE | 736 | `41f944d16e24` | — | — | — |
| `etc/ml/target_proposal_config.json.eng.enc` | STBE | 672 | `8f3789c8d024` | — | — | — |
| `etc/ml/tracking_sub_graph.prototxt.eng.enc` | STBE | 9984 | `c3f0bac3e037` | — | — | — |
| `etc/ml/vpf_cfg.json.eng.enc` | STBE | 6784 | `2a8ef417ca97` | — | — | — |
| `etc/ml/vpf_frame_manager.json.eng.enc` | STBE | 1184 | `0af581b0ee15` | — | — | — |
| `etc/ml/vpf_storage.json.eng.enc` | STBE | 4672 | `cd86df30552e` | — | — | — |
| `etc/ml/vps_client_config.json.eng.enc` | STBE | 1952 | `a27385c054ae` | — | — | — |
| `etc/ml/wave_action_recognition_sub_graph.prototxt.eng.enc` | STBE | 3360 | `e58be6364b27` | — | — | — |
| `etc/ml/yolov8.json.eng.enc` | STBE | 2144 | `00e1faf00244` | — | — | — |
| `firmware/dspf/dsp0.fw` | STBE | 8285664 | `7cdb5d1234d0` | — | — | — |
| `firmware/dspf/dsp0_no_EC.fw` | STBE | 784160 | `1ad9894d899e` | — | — | — |
| `firmware/dspf/dsp1.fw` | STBE | 8285664 | `1251fcd17933` | — | — | — |
| `firmware/dspf/dsp1_no_EC.fw` | STBE | 784160 | `95a489f765d0` | — | — | — |
| `firmware/dspf/dsp2.fw` | STBE | 8285664 | `491579c246f8` | — | — | — |
| `firmware/dspf/dsp2_no_EC.fw` | STBE | 784160 | `fb8854bd343e` | — | — | — |
| `firmware/dspf/dsp3.fw` | STBE | 8285664 | `da6948df7db2` | — | — | — |
| `firmware/dspf/dsp3_no_EC.fw` | STBE | 784160 | `b27c84fb70ec` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp0.fw` | STBE | 36704 | `ec5f3cc1c5b0` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp1.fw` | STBE | 36704 | `7c7027080f5c` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp2.fw` | STBE | 36704 | `067fb8efb0e8` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp3.fw` | STBE | 36704 | `7972397054d4` | — | — | — |
| `model/ml/CarReID_E3_deploy_graph.json.eng.enc` | STBE | 1463616 | `5a83832e4a4f` | — | — | — |
| `model/ml/hand_gesture_add_fist_0403_2.json.eng.enc` | STBE | 1115296 | `4e59a48de203` | — | — | — |
| `model/ml/handgesture_0515.json.eng.enc` | STBE | 1115296 | `f43256d42a7c` | — | — | — |
| `model/ml/handgesture_0520.json.eng.enc` | STBE | 1115296 | `d94db3f27778` | — | — | — |
| `model/ml/net_aesthetic_e3_dsp_case0_graph.json.eng.enc` | STBE | 1946720 | `ba492d718cb1` | — | — | — |
| `model/ml/net_main_aesthetics_case0_graph.json.eng.enc` | STBE | 1574400 | `79e262876aa8` | — | — | — |
| `model/ml/net_pose2d3d_e3_mmx_case0_graph.json.eng.enc` | STBE | 108288 | `76485e0ed134` | — | — | — |
| `model/ml/net_pose2d_e3_mmx_case0_graph.json.eng.enc` | STBE | 4729120 | `7085619a432b` | — | — | — |
| `model/ml/net_reid_acc_8_bits_case0_graph.json.eng.enc` | STBE | 1578432 | `2491801d229a` | — | — | — |
| `model/ml/net_scene_classify_case0_graph.json.eng.enc` | STBE | 26023872 | `438b36500440` | — | — | — |
| `model/ml/net_track_search_mmx_case0_graph.json.eng.enc` | STBE | 2511360 | `2f95791252f0` | — | — | — |
| `model/ml/net_track_template_mmx_case0_graph.json.eng.enc` | STBE | 1590560 | `d459a639ecc8` | — | — | — |
| `model/ml/net_vis_1664_512_acc_case0_graph.json.eng.enc` | STBE | 2648992 | `d91c716c8529` | — | — | — |
| `model/ml/net_vis_mask_gray_512_acc_case0_graph.json.eng.enc` | STBE | 4180544 | `b97b622ca236` | — | — | — |
| `model/ml/pose2d_rle_resexp10_0320_4.json.eng.enc` | STBE | 10139072 | `b81290e1fe59` | — | — | — |
| `model/ml/pose2d_rle_resexp10_0515.json.eng.enc` | STBE | 10079232 | `fe8bd205df49` | — | — | — |
| `model/ml/pose2d_to_3d_250223_1.json.eng.enc` | STBE | 9317568 | `ae5313910467` | — | — | — |
| `model/ml/re_fd.json.eng.enc` | STBE | 2259360 | `0d830ea06747` | — | — | — |
| `model/ml/release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng.enc` | STBE | 5597056 | `2dc0aedc986a` | — | — | — |
| `model/ml/release_gfe_e3mmx_20240128.json.eng.enc` | STBE | 5585344 | `08c13361185f` | — | — | — |
| `model/ml/release_gfe_e3mmx_20240318.json.eng.enc` | STBE | 5585088 | `a67d53999b6d` | — | — | — |
| `model/ml/release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng.enc` | STBE | 224192 | `cc89d5812380` | — | — | — |
| `model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng.enc` | STBE | 679040 | `d8e1ac643c3c` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240305_last.json.eng.enc` | STBE | 78496 | `1446ad8dbf75` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240305_nolast.json.eng.enc` | STBE | 210240 | `a08de7fc3b8f` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240621_last.json.eng.enc` | STBE | 79456 | `5dffecde67af` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240621_nolast.json.eng.enc` | STBE | 219168 | `e0a1b6af7492` | — | — | — |
| `model/ml/rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng.enc` | STBE | 4720384 | `3e99dd2ae484` | — | — | — |
| `model/ml/yolov8_head_det_acc_little.json.eng.enc` | STBE | 6353152 | `5a9f9e223c68` | — | — | — |
| `model/nnf/model/cnn_depth_big_acc_640X448.json.eng.enc` | STBE | 2539936 | `5ecedfc8c8f8` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448.json.eng) | `23c863c139e3` |
| `model/nnf/model/cnn_depth_big_acc_640X448_night.json.eng.enc` | STBE | 2448608 | `493d4d8570e2` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448_night.json.eng) | `717148e2e4e0` |
| `model/nnf/model/cnn_depth_big_acc_640X640.json.eng.enc` | STBE | 2675072 | `63a72ce02895` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640.json.eng) | `807553f93071` |
| `model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | STBE | 2586464 | `d8ccb255df0d` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640_night.json.eng) | `217c9ed770a7` |
| `model/nnf/model/cnn_depth_big_acc_large_model_640X448_night.json.eng.enc` | STBE | 8473120 | `7e348e0278a8` | [0200](0200-images.md) | [`cnn_depth_big_acc_large_model_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_large_model_640X448_night.json.eng) | `63d2ae6f47a1` |
| `model/nnf/model/down_hand_center_detect_320x320.json.eng.enc` | STBE | 1199296 | `ba7b983b3c75` | [0200](0200-images.md) | [`down_hand_center_detect_320x320.json.eng`](../../../../firmware/0700/ml/down_hand_center_detect_320x320.json.eng) | `9126e5e47293` |
| `model/nnf/model/down_hand_classify_120x120.json.eng.enc` | STBE | 185376 | `612fd1e747b3` | [0200](0200-images.md) | [`down_hand_classify_120x120.json.eng`](../../../../firmware/0700/ml/down_hand_classify_120x120.json.eng) | `cb27f54716c7` |
| `model/nnf/model/marker_qat_down.json.eng.enc` | STBE | 355136 | `b0f095e0e938` | [0200](0200-images.md) | [`marker_qat_down.json.eng`](../../../../firmware/0700/ml/marker_qat_down.json.eng) | `664fcddeb897` |
| `model/nnf/model/net_shadow_down_day_e3.json.eng.enc` | STBE | 1723616 | `89e0502c49be` | [0200](0200-images.md) | [`net_shadow_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_shadow_down_day_e3.json.eng) | `cef63aa3ecfa` |
| `model/nnf/model/net_skywater_down_day_e3.json.eng.enc` | STBE | 1842592 | `ef5bf3ce80b9` | [0200](0200-images.md) | [`net_skywater_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_down_day_e3.json.eng) | `60a3c97f5cfb` |
| `model/nnf/model/net_skywater_down_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1045600 | `72121e635a01` | [0200](0200-images.md) | [`net_skywater_down_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_down_qat_e3_acc_case0_graph.json.eng) | `31c7502b86af` |
| `model/nnf/model/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1226592 | `adc0f7e9c14b` | [0200](0200-images.md) | [`net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng) | `3dc13af1806b` |
| `model/nnf/model/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1229088 | `5f3fbec3d9f4` | [0200](0200-images.md) | [`net_skywater_fblr_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng) | `cf0ec1d3148f` |
| `model/nnf/model/net_skywater_main_camera_day_e3.json.eng.enc` | STBE | 1748352 | `37b540f26ddb` | [0200](0200-images.md) | [`net_skywater_main_camera_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_main_camera_day_e3.json.eng) | `c1226af6f672` |
| `model/nnf/model/net_skywater_up_day_e3.json.eng.enc` | STBE | 1842560 | `45dfb75aa397` | [0200](0200-images.md) | [`net_skywater_up_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_up_day_e3.json.eng) | `b2d4f7a41d5b` |
| `model/nnf/model/nnpfr_4032_2268.json.eng.enc` | STBE | 11081504 | `76094449d210` | [0200](0200-images.md) | [`nnpfr_4032_2268.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_2268.json.eng) | `99d6a25f1742` |
| `model/nnf/model/nnpfr_4032_3024.json.eng.enc` | STBE | 14976128 | `59b06b67e5fb` | [0200](0200-images.md) | [`nnpfr_4032_3024.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_3024.json.eng) | `1406f477b949` |
| `model/nnf/model/nnpfr_4096_2304.json.eng.enc` | STBE | 9876224 | `ca7b7f292bef` | [0200](0200-images.md) | [`nnpfr_4096_2304.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_2304.json.eng) | `132b25ba983a` |
| `model/nnf/model/nnpfr_4096_3072.json.eng.enc` | STBE | 13151296 | `f6ac3c988fe0` | [0200](0200-images.md) | [`nnpfr_4096_3072.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_3072.json.eng) | `f67f7767aa27` |
| `model/nnf/model/parsing.json.eng.enc` | STBE | 950944 | `fbd0fd245c32` | [0200](0200-images.md) | [`parsing.json.eng`](../../../../firmware/0700/ml/parsing.json.eng) | `27055f8b8b0e` |
| `modem_firmware/sparrow2/ap.img` | TBIE | 363200 | `c4d5dcce96c8` | `0600` | `ap.bin` | `fa1313eefcec` |
| `modem_firmware/sparrow2/bootarea.img` | TBIE | 131072 | `f60f9ac259d6` | — | — | — |
| `modem_firmware/sparrow2/cp.img` | TBIE | 516192 | `8d0c92204829` | `0600` | `cp.bin` | `c8b4a285fac0` |
| `modem_firmware/sparrow2/dsp.img` | TBIE | 256160 | `5dc41d75aaec` | `0600` | `dsp.bin` | `88b7564f3771` |
| `modem_firmware/sparrow2/l1c.img` | TBIE | 647072 | `4c0666f589d2` | `0600` | `l1c.bin` | `55aed2a2fb19` |
| `modem_firmware/sparrow2/scp.img` | TBIE | 46816 | `fee3252f13e3` | `0600` | `scp.bin` | `c507634fed4c` |
| `ta/09db16c0-873b-4fed-b87ea5d2b86293a2.ta` | STBE | 211584 | `8e6936b7e0a4` | `0600` | `fwverify_0600_plain.elf` | `57cd06a7372f` |
| `ta/789463d1-d97d-4e90-a2f6039376e92644.ta` | STBE | 360384 | `f553a041c89a` | `0600` | `nfz_0600_plain.elf` | `bdbc3b81da34` |
| `ta/ad09a153-f7b6-4dea-8d3034d070d0dc73.ta` | STBE | 129344 | `922bc3bad577` | `0600` | [`ad09a153_0600_plain.elf`](../../../../firmware/0700/ta/ad09a153_0600_plain.elf) | `1372d0aad798` |
| `ta/e91c9402-64a0-470f-88e7bf5d3c606b6a.ta` | STBE | 288480 | `6a730a2aace5` | `0600` | `amt_0600_plain.elf` | `f84832969286` |

---

[Оглавление](../README.md) · [Сводка по образам](../versions.md) · [Проверка](../evidence.md)
