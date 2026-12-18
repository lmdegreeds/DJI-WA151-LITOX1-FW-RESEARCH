# DJI Lito X1 · 01.00.0200 · Образы

> [В репозитории есть образы 0700](../../../../README.md) · [Распаковка](../../../../UNPACK-RU.md). Остальные пути относятся к исходному исследованию.

[Все версии](../versions.md) · [Релиз](0200.md) · **Образы** · [Программы и настройки](0200-files.md) · [Дерево образов](../firmware/0200-tree.md) · [English](../../en/releases/0200-images.md)

**0200** · [0300](0300-images.md) · [0400](0400-images.md) · [0500](0500-images.md) · [0600](0600-images.md) · [0700](0700-images.md)

Здесь отдельно перечислены образы разделов, защищённые контейнеры и доступные открытые файлы. Размеры даны в байтах. Короткие хеши — первые 12 знаков SHA-256. Прочерк означает, что проверенная расшифровка не найдена ни в одном выпуске.

## Система и образы разделов

Данные получены из дампа. Размеры ниже охватывают разделы целиком. Открытого ZIP `0802` в коллекции нет.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `system.img` | 603979776 | `9b36486f5402d5a0d1a65042ed17e19990cf79ecd81361c9301111ff88e85417` |
| `vendor.img` | 478150656 | `1857a279f82af160c39438d979c8bfb759c5d653fa92c3bd488b5c199aabcc15` |
| `squashfs.img` | 136314880 | `a1c50e28a5759b962c858f53a38ce6f8a563f5c277ece2872bb812bb3a7afafb` |
| `bootarea.img` | 4194304 | `0b7a88b47ef805c43f4efed2aed910152f4ba405f339fccb993a1015d01b2b4f` |
| `normal.img` | 33554432 | `9a764234508fec4dc274a2fbc2c04e45e10b1ff5ee9cd039273d2fbdff6f6c8e` |
| `scp.img` | 2097152 | `99019b03bec1df5bafb283bbb9c8bdfd11a63a4ac38e9f6c89af4a39d8215d51` |
| `tos.img` | 2097152 | `381cd3be5f11a349d7a8ce4fec316e9d20057903a9d67082c75081d32b1261bb` |

**Пути в проекте.** `firmware/0200/` · `../200/partitions/`

## Загрузочные образы E3

`bootloader` и `m7firmware` находятся в `bootarea.img` по смещениям `0x400` и `0x150000`. Столбец IMaH показывает точную длину контейнера с заголовком и подписью. Состав и размеры блоков прочитаны из дескрипторов. Подробности приведены в [главе о загрузке](../firmware/boot.md).

| Образ | IMaH | SHA-256… | auth / enc | anti | Блоки | Открытая копия |
| --- | --- | --- | --- | --- | --- | --- |
| `bootloader` | 238112 | `270c60be6066` | PRAK / STBE | 0 | BLLK + BLFA | `bootloader_0200.bin` |
| `m7firmware` | 1956672 | `75fec3abf36c` | PRAK / STBE | 0 | M7FW + REC1 | `m7firmware_0200.bin` |
| `normal` | 21546016 | `7e673aa90443` | PRAK / STBE | 0 | KERN, KN01…17, LRFS, LDTB, DTB2, DTB3 | `normal_0200.bin` |
| `tos` | 570016 | `4d2b9fd0169f` | PRAK / STBE | 0 | LATF + TZOS | `tos_0200.bin` |
| `scp` | 119616 | `ddef9a076210` | PRAK / STBE | 0 | BLM0 | `scp_0200.bin` |

`M7FW` · 1562761 байт · `REC1` · 393232 байт. Размеры сверены с отдельными файлами.

### Расшифрованные данные без обёртки

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `bootloader_0200.bin` | 237472 | `002b4af5c54cd72257750c8989490afccdf9f769687085ad99b8ad3f51f4f80d` |
| `m7firmware_0200.bin` | 1956032 | `fc884454e0bb41cec3a397580037e9ee892b77e062e2a170ddb7a561575cfdba` |
| `normal_0200.bin` | 21544736 | `0cfef176de94710ce12d6b0f3e9ac8e128bddc5a05bc8ddb2fd3e2993dd9aeff` |
| `scp_0200.bin` | 119008 | `7030ab15f493fb7835bfb6fad11ed92fbcf79b6ff0ed815315584c6d0a8ea34d` |
| `tos_0200.bin` | 569376 | `9f4b099940faaf39c9cc463b38b835e7bf43c3758099c508ed8afeb4a88a1557` |

### Извлечённые компоненты

`BLLK` и `BLFA` относятся к загрузчику, `M7FW` и `REC1` — к полётному контроллеру. В `normal` входят ядро, деревья устройств и начальная файловая система. В `scp` хранится `BLM0`, в `tos` — `LATF` и `TZOS`.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `bootloader_0200/BLFA.bin` | 128 | `716b2348d8ec97ae65ea002ea7e0c3a872612052ffcb440995f1893e0a723e6f` |
| `bootloader_0200/BLLK.bin` | 237328 | `5ae04e5a39e8a606576f986a2352e62ada77c43185b0fa77484f9c46f456a619` |
| `m7firmware_0200/M7FW.bin` | 1562761 | `2b83aa3c8ee68bb226c9f76fbdc8651a60b93d9ddff03b01a2142044e480c468` |
| `m7firmware_0200/REC1.bin` | 393232 | `76eff345065f25a28a496084afa96fefd3a6b504ed2216021d5f0736335213fb` |
| `m7firmware_0200/REC1.trailing.bin` | 381908 | `a7d8d409b26d36cf9081c24c25f90aa6089bbe4023e0300874efa42d01b930c3` |
| `normal_0200/DTB2.dtb` | 234850 | `3534fcb0cd8b09cd4b3601d099be9253b52798fb0c56a9918d17af42b6a97f44` |
| `normal_0200/DTB2.dts` | 516811 | `9e95b9d3b3b01bb923ed93d58beffdf76a41b6d38101f5c8d64087089f26c282` |
| `normal_0200/DTB3.dtb` | 235001 | `b348d1af06320816b4c26680d4b61ed20e02c8e558cbcc15012df807abf4c9a4` |
| `normal_0200/DTB3.dts` | 516679 | `21ccbe968d22bccf52236f101d48796dfbebb885a8d8415e36f1a7f61766b730` |
| `normal_0200/kernel.ikconfig` | 180637 | `f9dac27c19407af0c5eb17c76f2612ceb3ec454153f44f7f90da9f52183d72c5` |
| `normal_0200/kernel.Image` | 18024456 | `ee6f611e25dba7c8485f49fc73b06bef66f9050decaa2bd27cdef45cb2384cad` |
| `normal_0200/LDTB.dtb` | 234850 | `3534fcb0cd8b09cd4b3601d099be9253b52798fb0c56a9918d17af42b6a97f44` |
| `normal_0200/LDTB.dts` | 516811 | `9e95b9d3b3b01bb923ed93d58beffdf76a41b6d38101f5c8d64087089f26c282` |
| `normal_0200/vdso.so` | 1824 | `dc99b211a0d5cbd0119d4f53da09cd1afe4ae85545d62511e4831466c3518e85` |
| `scp_0200/BLM0.bin` | 118988 | `be212ad307b3aaadce8b58775f44663d963e54654db24582726ad55d874ac822` |
| `tos_0200/LATF.bin` | 37184 | `ffa75c74ef0c5d686ad6a49a25aa659d153a46118b6e62fa79ecba75789a82fa` |
| `tos_0200/TZOS.bin` | 532192 | `039dc40c54d17abc3a8fad8132cf7b53c5c1df7f8cc905c69b259db5ed2274fa` |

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
| `verity_key` | 524 | `4a6e8d5b4cb6b04b76e1612f97eab237e7fb4e9a72bc00a20dc2719ebed8371c` |

</details>

В `analysis` сохранены копия `M7FW` и образ с заголовком. Данные после первых 640 байт образа совпали с расшифрованным `m7firmware`. Эти два файла не увеличивают число самостоятельных расшифровок.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `m7firmware_0200_plain.img` | 1956672 | `8d47ed6f9b1427387a07f766b7ed3a861f56529f6de8ebda364ac841900bd424` |
| `M7FW_0200.bin` | 1562761 | `2b83aa3c8ee68bb226c9f76fbdc8651a60b93d9ddff03b01a2142044e480c468` |

## Периферийные модули

Расшифровано **8/10**. Учитывается и файл другого выпуска, если совпадают полный SHA-256 подписанного модуля и `md5_unsign`. При нескольких копиях указан самый ранний выпуск с проверенным файлом. Прочерк означает, что подтверждённой расшифровки нет.

| Модуль | Версия | Источник | Файл | Байт | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| mc01 | 01.78.00.04 | [0500](0500-images.md) | [`mc01.out`](../../../../firmware/0700/modules/mc01.out) | 64160 | `c6bd3a04cc90df48c3ae722ee3e9522aa10a755e9fa61e50e32ffb5c702fbcdd` |
| mc02 | 01.78.01.14 | [0600](0600-images.md) | [`mc02.out`](../../../../firmware/0700/modules/mc02.out) | 84793 | `8551f18189cfef3cb693b490bfcac57a0aec5b0220dbde667a40162a4a62a4ac` |
| B38P | 97.00.01.26 | [0600](0600-images.md) | `b38p.out` | 208704 | `b40c718780a2837f7d4876250ed88d5d8f963ca747661caff1e76d1ec21c2bc9` |
| B39P | 98.00.01.26 | [0600](0600-images.md) | `B39P.out` | 209904 | `c4c37ffc9ac8787a877d1abac10370e0d05f2c77f9e5a0cda9864162c217357a` |
| B38K | 97.00.05.26 | [0600](0600-images.md) | `B38K.out` | 208704 | `fcd8a18682b25e98a3c75145ec27386b7a7d841c5cec963276e92ea8e205c97e` |
| B39K | 98.00.05.26 | [0600](0600-images.md) | `B39K.out` | 209952 | `beadf51b0ae987eb9b9be9408a97e7c94714bb0cae3311514f1493a5cf29062e` |
| BTPP | 05.00.01.26 | [0600](0600-images.md) | `BTPP.out` | 210880 | `71c41a12f822023ec0c6db721250e4d729df8c3b966445759c69fd557b69fb70` |
| BTPK | 05.00.05.26 | [0600](0600-images.md) | `BTPK.out` | 210880 | `0b6058afd0ec5b593ea433faed5b2ab6f26a3cb4fc5203e203519443b7761e69` |
| uc6580 | 00.01.05.65 | — | — | — | — |
| bk1661 | 05.26.15.06 | — | — | — | — |

## Sparrow2

Для `bootarea.img` модема [сохранился код LK в RAM](../firmware/radio.md). Полный поток `BLLK + BLFA` не подтверждён. В [дереве образов](../firmware/0200-tree.md) это отдельный частичный результат.

Пять открытых потоков и семь извлечённых блоков сверены с `verify.json`. `scp.bin` относится к модему. Образ `scp` из таблицы E3 обслуживает другую подсистему.

| Файл | Байт | plain_cksum | SHA-256 |
| --- | --- | --- | --- |
| `ap.bin` | 361344 | `0x9a593cc3` | `9a2ad342557af143fbeffe813de4709dee4de98617779f64c5d0ec3995e9c53b` |
| `cp.bin` | 515616 | `0xdd71e0aa` | `78ddf1cf7ec7838cc8da1f01ad9a8d96975ca4c02877528a14258408b2ab043f` |
| `dsp.bin` | 255168 | `0x4c3abff6` | `1ef3fb1519e68573a60e7f7eaa6d8ddcf5378e4b498d7b553458eb57e88b452e` |
| `l1c.bin` | 646336 | `0xf151816d` | `80531cef95464597beb4aedded178333085829515136e0226c1ffa4d35e74539` |
| `scp.bin` | 46208 | `0x590559b3` | `c507634fed4c827590cca5c64408773d6dc7f2cdf10ff3537764698bdd16d483` |

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `ap_BLLK.bin` | 361332 | `604ba3e88c1bacc136e5f8b9652a47c50901440002deb33d44eb40a69bfa88bf` |
| `cp_BLLK.bin` | 457016 | `efabc736b353df1e67b85400c16ce9a36ba046e0d60d096d8b81282bac590fcf` |
| `cp_CP2.bin` | 58592 | `716ad6f3ed3d1b2dd13f986947305ae1ba9c12f1abb1209296e73a8a61725172` |
| `dsp_BLLK.bin` | 255168 | `1ef3fb1519e68573a60e7f7eaa6d8ddcf5378e4b498d7b553458eb57e88b452e` |
| `l1c_BLLK.bin` | 315296 | `7abcfef0cafb69e66e16aa41109bd6ae6d54eaf07ab1cef8f12cd709bff09d95` |
| `l1c_L1C2.bin` | 331036 | `804157e03c00789d1e095a9995c693ee15a24d504fbc916108f2c6001d314166` |
| `scp_BLM0.bin` | 46188 | `9362ef18682cffc65ff14dc9b95fcd96e2589d18eb4da514508c6f7f9da43c9f` |

## Доверенные приложения

Расшифровано **4/4**. В таблице указаны источник и SHA-256 открытого ELF. Хеши контейнеров `.ta` приведены в конце страницы.

| TA | Источник | ELF | Байт | SHA-256 |
| --- | --- | --- | --- | --- |
| FW Verify | `0200` | `fwverify_ta_plain.elf` | 210632 | `1c92a3e85ac58b227086a9bad5769bac812fc0d5e0a32a29157bdc23a73f9ec8` |
| NFZ | `0200` | `nfz_ta_plain.elf` | 355312 | `5d641be86fe165975ebef108fcd417acddc7e40248723f6a0b9a38e659bf6e3e` |
| ADS-B | `0200` | `adsb_ta_plain.elf` | 128400 | `1372d0aad7985281836a399c2abd13ad1b39dd1af613954b2cfc2ade1d72acf9` |
| AMT | `0200` | `amt_ta_plain.elf` | 283424 | `3310f03f5b91961bf2892bdeab7e525c03c0e06397610e8bf2a14c663ba92f69` |

У ADS-B в `0200` и `0600` одинаковый ELF. Для `0700` выбран `0600`, поскольку совпадает также заголовок IMaH.

## Открытые модели и конфигурации

Расшифровано **87/87**. В таблице `vendor` для каждого доступного файла указаны версия-источник и путь к открытой копии.

В снимке два комплекта по 87 файлов. К `0200` относится `vendor`. В `vendor_2` другая сборка, `26624`. Её копии выделены отдельно. Размеры и SHA-256 сверены с `_decrypt_report.json`.

<details>
<summary>vendor · 87</summary>

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `vendor/etc/ml/action_caller_sub_graph.prototxt.eng` | 990 | `e543d4b91973f7cd20f62b89fb74f780a4b43d600e5c3fe927996530dd268cc1` |
| `vendor/etc/ml/action_recognition_config.json.eng` | 423 | `3fa5a4a1785dacf5d061cf872037a6214f87b2e4b4f1a8153202421b401d1979` |
| `vendor/etc/ml/app_cfg.json.eng` | 2858 | `3a0d4cc60e0bdb1ca0275df0cca584423a5d02030386d8064d102bcbf78871c8` |
| `vendor/etc/ml/cnntk.json.eng` | 1141 | `54e31c25a083400ef602c34275db86979aa3c4b0a00c24e4736b1df60ef39873` |
| `vendor/etc/ml/dynamic_roi.json.eng` | 459 | `3f5e55b09d554efbe67c55c9b88b479f85437115ec2955aafb8ebcfa0c5c19f9` |
| `vendor/etc/ml/fcm25_aesthetics_sub_graph.prototxt.eng` | 1229 | `3324f701346d0fde302c7d34016a98a55adc8ecaafe2a9ebb5822a9182749595` |
| `vendor/etc/ml/fcm25_gray_to_nv12_sub_graph.prototxt.eng` | 591 | `1c46c8c528cb4b4f64dedaa5a90ccad0cb5114d4815fcc9b7f8ce800d1f4c5e4` |
| `vendor/etc/ml/fcm_main_aesthetics_sub_graph.prototxt.eng` | 1498 | `e7a7497c67aed2a3b66f3dce89902fcc73032283371e6dcd38bbff13863b1846` |
| `vendor/etc/ml/fcm_scene_classify_sub_graph.prototxt.eng` | 1615 | `2d410417c72f9a8bc05f8b2e8a9e47ca125a90dd2fc67edc47108f382852778e` |
| `vendor/etc/ml/fd_sub_graph.prototxt.eng` | 2199 | `198c8280377fa285a042907bf43836488c664b9af85d02769446c71517b07a82` |
| `vendor/etc/ml/feature_check_sub_graph.prototxt.eng` | 1637 | `d31e7e3e5e82ce257eb4f5fef6a7946ce21615c55cfc382d2241ea8eef5bb7f7` |
| `vendor/etc/ml/gesture_pose_recog_sub_graph.prototxt.eng` | 4644 | `b1fb11df98370c013b56b4f51840ee0526a64b53aa7b748eacfc7e8c8cb9c093` |
| `vendor/etc/ml/gfe.json.eng` | 1033 | `d40c9f2a23bdc30dbf0379af5aa1cbf0d993bfe8470971fa76d3beefe7afad10` |
| `vendor/etc/ml/gray_cam_active_track.json.eng` | 3543 | `76146cf045753424e455d2351a77b42a38e4e9d594eba0f5b52d3759f99838d4` |
| `vendor/etc/ml/gray_mask_det_sub_graph.prototxt.eng` | 2928 | `9842e0ba17faabe6496b393b19c34aa41efe5a5bece8a34336e22f990143c20d` |
| `vendor/etc/ml/img_extract_sub_graph.prototxt.eng` | 2610 | `daafb42cd878297c86b36aed6ca532e81de2eec482a678e57c07245a6f1614c3` |
| `vendor/etc/ml/kpsdesc_extract_sub_graph.prototxt.eng` | 2288 | `978130acabbc3e95f923f11b74d4edc58e15f13baa1d163ba16baee7b416187a` |
| `vendor/etc/ml/lfe.json.eng` | 1661 | `2400727b0ce30a4349f2b2652dd9584ab5dbdb716888a5d6eb312c367251618c` |
| `vendor/etc/ml/main_cam_active_track.json.eng` | 5778 | `57ef2f728a3485184c2636252e8689bbe037e3d523f3c955ee65aebe38673f71` |
| `vendor/etc/ml/omni.json.eng` | 343 | `6ecc5ee1f7e5c3ca75a854102c7ec6ddcfbbe512c1a24017fd3ff803b529c6df` |
| `vendor/etc/ml/omni_post_process_sub_graph.prototxt.eng` | 623 | `e8e547dfc67c399426b9758abc1ca8af3ba0242bb5782e02b8ab315ccefccc5c` |
| `vendor/etc/ml/omni_tracking_sub_graph.prototxt.eng` | 2421 | `5a4859fd1b6354c0b2148da2de1c08896222d4c28784a2e7c91c4bdb7a144ad9` |
| `vendor/etc/ml/pose3d.json.eng` | 910 | `a320fa59d18cd7c9169272e9a106470b0f432508f1dfb631357c9f0277710706` |
| `vendor/etc/ml/pose3d_sub_graph.prototxt.eng` | 2411 | `fc943f5a05601a69d47f3ff42400c20a2284f82cea7b2e081f056f2786a835f7` |
| `vendor/etc/ml/pose3d_wavehand.json.eng` | 150 | `4e863a19975ea4995d8e68e16793ac6840208a08c86fe9d7887fee226ae3714a` |
| `vendor/etc/ml/pose_preproc_config.json.eng` | 77 | `9f2d05f552c38210a16a6bff370b8a5df3366cbebed617728d59f7a0af57474b` |
| `vendor/etc/ml/reid.json.eng` | 2953 | `9c9fcb1def0ada4c8369c631cf1eedc0de66984cc5daac17c15315d05d4564ae` |
| `vendor/etc/ml/reid_car.json.eng` | 3198 | `66e33760b330889af95409eef8056ac50677a7e29fa45074cfd0a913c615b9db` |
| `vendor/etc/ml/reid_sub_graph.prototxt.eng` | 1603 | `973651ef4c7659b9246a3231cce07cf60d441866553329b1603332ba52db95a0` |
| `vendor/etc/ml/scene_classify_config.json.eng` | 122 | `165faa626ac033d1f3337df304b434816e3f2e9008d273bec8507384784b5657` |
| `vendor/etc/ml/target_proposal_config.json.eng` | 34 | `3a4954d5c32ac07221d0458e7c1d023ca687dd14469b24c35924947976fc5865` |
| `vendor/etc/ml/tracking_sub_graph.prototxt.eng` | 9355 | `d2f72487780ca22119a6f4db87cab8c8fc020bc0b1adbadc79269f6336a4bc52` |
| `vendor/etc/ml/vpf_cfg.json.eng` | 6152 | `1a9fa2449008c46bd08d118b6c03a15ed0f7d32dbf0cb14ddabdb41fc0579413` |
| `vendor/etc/ml/vpf_frame_manager.json.eng` | 572 | `7c6e314d606446d8c4bc923c6f85975c978d3d87ec79033f06d2ff34fca5e47c` |
| `vendor/etc/ml/vpf_storage.json.eng` | 4050 | `fb017b5d83be3bfe0b0ac69a1dc067e459e0cee3f06fcfec7cce1536bd67b15b` |
| `vendor/etc/ml/vps_client_config.json.eng` | 1329 | `c8852d2cfc68ff63a8baef82315e050e7ed6388667308a27a6030f2f2772db12` |
| `vendor/etc/ml/wave_action_recognition_sub_graph.prototxt.eng` | 2722 | `271e4eae3b932091d2a995eeeeb179be4f20a68f7beab7d2e3151b82b4017783` |
| `vendor/etc/ml/yolov8.json.eng` | 1530 | `e662faf1d10490c718df9c7c3eeac4ebe21260bc5310af267989611abee667e2` |
| `vendor/model/ml/CarReID_E3_deploy_graph.json.eng` | 1463004 | `c4d0ca63d2cda549b4b1893b2c3851ac102acf431e17e8dab5ee9a47cc991503` |
| `vendor/model/ml/hand_gesture_add_fist_0403_2.json.eng` | 1114676 | `adce7d260d012259330d4eacca5043c0ceccf2e0e32ac241eabf0f02806127a6` |
| `vendor/model/ml/handgesture_0515.json.eng` | 1114676 | `ad53d38295c98824a2a0a13e5735c0261432c85f7472381347bc299adfa805a0` |
| `vendor/model/ml/handgesture_0520.json.eng` | 1114676 | `e66436473ce190a2f78bf1e5870f8ef1bf6adc3976416f16d5ddafa129300161` |
| `vendor/model/ml/net_aesthetic_e3_dsp_case0_graph.json.eng` | 1946112 | `ccd6ab3c611ca99a3e6f31acaf7002efd756850db992933e03ed102d48abcedc` |
| `vendor/model/ml/net_main_aesthetics_case0_graph.json.eng` | 1573768 | `9cbd95ab4dfc596931e91501649b27c24781c683a7d602b03b0329d2d4c9ead3` |
| `vendor/model/ml/net_pose2d3d_e3_mmx_case0_graph.json.eng` | 107656 | `e136f5d46860809c896bb4eece377bc879c040854b2c88c3abbf809ebc0bcd17` |
| `vendor/model/ml/net_pose2d_e3_mmx_case0_graph.json.eng` | 4728496 | `3b89c97aadc9421f5bb749a16b44d6da3abd4a5b4746f77c1861dd1564771989` |
| `vendor/model/ml/net_reid_acc_8_bits_case0_graph.json.eng` | 1577800 | `bc10a206fcb24c8aa744174de4bd6753ff783b6b8514842410c236536eb076df` |
| `vendor/model/ml/net_scene_classify_case0_graph.json.eng` | 26023256 | `34b5c8fca6ee6bd76843dfcaed467790dd5d5d069a0c4aec5da5206b8b56c0ec` |
| `vendor/model/ml/net_track_search_mmx_case0_graph.json.eng` | 2510736 | `f15d6afa8f93b373a1837f3d269fa2a78e87cbcc566c82305b579989b25113fb` |
| `vendor/model/ml/net_track_template_mmx_case0_graph.json.eng` | 1589936 | `20739f35d1fe24685e9b6c411966124753bd049e0e6fd2374db2ed434c65d8e4` |
| `vendor/model/ml/net_vis_1664_512_acc_case0_graph.json.eng` | 2648368 | `56176d4a84c1a9faf5266515e425550e0f957988be68ab4081b4e53f432b958e` |
| `vendor/model/ml/net_vis_mask_gray_512_acc_case0_graph.json.eng` | 4179920 | `93015c75e57563a95a57d8dccb482dbcf0850c2389cefde21c4873a18bc09114` |
| `vendor/model/ml/pose2d_rle_resexp10_0320_4.json.eng` | 10138440 | `017bc07dfada5a88060c531a186b93403cc3e19f028d03a0be08954636b40d9f` |
| `vendor/model/ml/pose2d_rle_resexp10_0515.json.eng` | 10078600 | `7c2e3d49885bec031baf1719e15f6be8acd368c0544eb68a63e477ab2c162aa8` |
| `vendor/model/ml/pose2d_to_3d_250223_1.json.eng` | 9316952 | `c3f16f2df9dffa351c2d4d5f1059ad7ef1c1af3cd5800a9acab8deed5cc38137` |
| `vendor/model/ml/re_fd.json.eng` | 2258748 | `12e9f99d241a95134cce42b7d88944b1d21fa0cd2853308d45d65de8f7e808fb` |
| `vendor/model/ml/release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng` | 5596448 | `133188300eabb904531df4a5922422dcb3eb0056938124718852c3ac2ecabe35` |
| `vendor/model/ml/release_gfe_e3mmx_20240128.json.eng` | 5584736 | `0684d182df39d96a2e4dd8dab4ab9b8ca94878e8fd31cc6bc1375a915ee69559` |
| `vendor/model/ml/release_gfe_e3mmx_20240318.json.eng` | 5584456 | `ff1fb657c6ea6160c75d3eff54aed67c89a01f65cf228526a613c3cf3f08d261` |
| `vendor/model/ml/release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng` | 223560 | `e3fc71fe8bd36a7fa9611d1f6508294e9590e2448922d0a6f8e99d1eef5fd0c2` |
| `vendor/model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng` | 678404 | `591ef2c0d5e08dc175165dd80493ebc1210327b13ea1c7244ad3d7cb56cf6a11` |
| `vendor/model/ml/release_lfe_e3mmx_20240305_last.json.eng` | 77886 | `9e84cdeccdfc88d0328cc7b87f3bb73f924e255770d50889cd93aa9af3e7b141` |
| `vendor/model/ml/release_lfe_e3mmx_20240305_nolast.json.eng` | 209612 | `14092cea706419e68f0b55012a2a792385e0855f271afd1640cecbc73db8d437` |
| `vendor/model/ml/release_lfe_e3mmx_20240621_last.json.eng` | 78840 | `f24892f759124cb526048db62bad9c8897c423e2c7b7d4b044e17d77c455daa7` |
| `vendor/model/ml/release_lfe_e3mmx_20240621_nolast.json.eng` | 218536 | `8c9d1fe75dd4589663a07cfde3ec8929ecfdcd78a07bdaeab7df70aaab711f92` |
| `vendor/model/ml/rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng` | 4719756 | `4f6f3c1570c3a58d5a558fd6dcf5c42ee4558a14e29c8288b0f5ab5b37eb9da7` |
| `vendor/model/ml/yolov8_head_det_acc_little.json.eng` | 6352528 | `c46d26a3581caeb2e760eb2ad272ab9e73241acf2bfe93d833eecf569efb6223` |
| [`vendor/model/nnf/model/cnn_depth_big_acc_640X448.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448.json.eng) | 2539328 | `23c863c139e3407a0d6bea48a475d187c12011207a79f0ed7921a74ee2aee99b` |
| [`vendor/model/nnf/model/cnn_depth_big_acc_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448_night.json.eng) | 2447976 | `717148e2e4e06c23cda45e9a87cdaaaa8b162a29754d6e66b90fd61b3e6d5bee` |
| [`vendor/model/nnf/model/cnn_depth_big_acc_640X640.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640.json.eng) | 2674452 | `807553f9307105e892dfe1a540b5b9c6be74cc1e26a8a066d2e3f653207d435c` |
| [`vendor/model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640_night.json.eng) | 2585856 | `217c9ed770a777154ee48e94280e073b07e6c74b8de698d28ae670b40b18bfa3` |
| [`vendor/model/nnf/model/cnn_depth_big_acc_large_model_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_large_model_640X448_night.json.eng) | 8472484 | `63d2ae6f47a1a7b4b7a71991e0c082ed7146ff9ce2c535354e7b3bc6461824ca` |
| [`vendor/model/nnf/model/down_hand_center_detect_320x320.json.eng`](../../../../firmware/0700/ml/down_hand_center_detect_320x320.json.eng) | 1198680 | `9126e5e4729317d5d7fe2eb88bb6a1113165979332c46989fbc668efcbb04fe4` |
| [`vendor/model/nnf/model/down_hand_classify_120x120.json.eng`](../../../../firmware/0700/ml/down_hand_classify_120x120.json.eng) | 184756 | `cb27f54716c7f584c9942668dc478545ac794a03111825ead4010d8239f32662` |
| [`vendor/model/nnf/model/marker_qat_down.json.eng`](../../../../firmware/0700/ml/marker_qat_down.json.eng) | 354520 | `664fcddeb8973260d55810eb6297b01443961a9f432a60c0da50e469e6cc1680` |
| [`vendor/model/nnf/model/net_shadow_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_shadow_down_day_e3.json.eng) | 1722988 | `cef63aa3ecfaf6b97b20357f75c39b50fd5dd7b523a4bfecd729e0389111a410` |
| [`vendor/model/nnf/model/net_skywater_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_down_day_e3.json.eng) | 1841960 | `60a3c97f5cfb986e25a7a3245af1ca1afdb7c1d482ecca2cf81198f5ae162cfc` |
| [`vendor/model/nnf/model/net_skywater_down_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_down_qat_e3_acc_case0_graph.json.eng) | 1044968 | `31c7502b86afba7f89cea24e103358900a634f09d74d4b474573e997c9f96fa5` |
| [`vendor/model/nnf/model/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng) | 1225976 | `3dc13af1806b31c1130dc1cd5786ecae294f93448088dd907ac9ed8af5de08ad` |
| [`vendor/model/nnf/model/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng) | 1228468 | `cf0ec1d3148fb35fe3b0cebf56e4070670fbfb460c06d41df5196e5bea5574af` |
| [`vendor/model/nnf/model/net_skywater_main_camera_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_main_camera_day_e3.json.eng) | 1747724 | `c1226af6f6721af5dc3101bca81971e2fe80081378d9f96b0161962a86cc3ad2` |
| [`vendor/model/nnf/model/net_skywater_up_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_up_day_e3.json.eng) | 1841928 | `b2d4f7a41d5bf015d27e7653ff2d0463d3b6b46efb6eb15b1f1b21613d1eb05a` |
| [`vendor/model/nnf/model/nnpfr_4032_2268.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_2268.json.eng) | 11080868 | `99d6a25f1742ba2f132b33cc074f585650f52ae665737dd286503552c471ff51` |
| [`vendor/model/nnf/model/nnpfr_4032_3024.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_3024.json.eng) | 14975512 | `1406f477b949dfa2ae6167dcb43d631a302f05a7add7e189c9ac6f3991b1d9bf` |
| [`vendor/model/nnf/model/nnpfr_4096_2304.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_2304.json.eng) | 9875588 | `132b25ba983ac76b5435db2ff908603e0acddda35b8031494827ebe883835d6f` |
| [`vendor/model/nnf/model/nnpfr_4096_3072.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_3072.json.eng) | 13150684 | `f67f7767aa2708a0a7aff628119a2807cb0b8ffe807794c8d64b8361d4a38aa1` |
| [`vendor/model/nnf/model/parsing.json.eng`](../../../../firmware/0700/ml/parsing.json.eng) | 950320 | `27055f8b8b0ea0087dc34f5d8285f3ab1a304260a00d2d0cacbca686129760be` |

</details>

<details>
<summary>vendor_2 · 87</summary>

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `vendor_2/etc/ml/action_caller_sub_graph.prototxt.eng` | 990 | `e543d4b91973f7cd20f62b89fb74f780a4b43d600e5c3fe927996530dd268cc1` |
| `vendor_2/etc/ml/action_recognition_config.json.eng` | 423 | `3fa5a4a1785dacf5d061cf872037a6214f87b2e4b4f1a8153202421b401d1979` |
| `vendor_2/etc/ml/app_cfg.json.eng` | 2858 | `3a0d4cc60e0bdb1ca0275df0cca584423a5d02030386d8064d102bcbf78871c8` |
| `vendor_2/etc/ml/cnntk.json.eng` | 1141 | `54e31c25a083400ef602c34275db86979aa3c4b0a00c24e4736b1df60ef39873` |
| `vendor_2/etc/ml/dynamic_roi.json.eng` | 459 | `3f5e55b09d554efbe67c55c9b88b479f85437115ec2955aafb8ebcfa0c5c19f9` |
| `vendor_2/etc/ml/fcm25_aesthetics_sub_graph.prototxt.eng` | 1229 | `3324f701346d0fde302c7d34016a98a55adc8ecaafe2a9ebb5822a9182749595` |
| `vendor_2/etc/ml/fcm25_gray_to_nv12_sub_graph.prototxt.eng` | 591 | `1c46c8c528cb4b4f64dedaa5a90ccad0cb5114d4815fcc9b7f8ce800d1f4c5e4` |
| `vendor_2/etc/ml/fcm_main_aesthetics_sub_graph.prototxt.eng` | 1498 | `e7a7497c67aed2a3b66f3dce89902fcc73032283371e6dcd38bbff13863b1846` |
| `vendor_2/etc/ml/fcm_scene_classify_sub_graph.prototxt.eng` | 1615 | `2d410417c72f9a8bc05f8b2e8a9e47ca125a90dd2fc67edc47108f382852778e` |
| `vendor_2/etc/ml/fd_sub_graph.prototxt.eng` | 2199 | `198c8280377fa285a042907bf43836488c664b9af85d02769446c71517b07a82` |
| `vendor_2/etc/ml/feature_check_sub_graph.prototxt.eng` | 1637 | `d31e7e3e5e82ce257eb4f5fef6a7946ce21615c55cfc382d2241ea8eef5bb7f7` |
| `vendor_2/etc/ml/gesture_pose_recog_sub_graph.prototxt.eng` | 4644 | `b1fb11df98370c013b56b4f51840ee0526a64b53aa7b748eacfc7e8c8cb9c093` |
| `vendor_2/etc/ml/gfe.json.eng` | 1033 | `d40c9f2a23bdc30dbf0379af5aa1cbf0d993bfe8470971fa76d3beefe7afad10` |
| `vendor_2/etc/ml/gray_cam_active_track.json.eng` | 3543 | `76146cf045753424e455d2351a77b42a38e4e9d594eba0f5b52d3759f99838d4` |
| `vendor_2/etc/ml/gray_mask_det_sub_graph.prototxt.eng` | 2928 | `9842e0ba17faabe6496b393b19c34aa41efe5a5bece8a34336e22f990143c20d` |
| `vendor_2/etc/ml/img_extract_sub_graph.prototxt.eng` | 2610 | `daafb42cd878297c86b36aed6ca532e81de2eec482a678e57c07245a6f1614c3` |
| `vendor_2/etc/ml/kpsdesc_extract_sub_graph.prototxt.eng` | 2294 | `e2894e3addee2994bf7d9e38c60baedea3e50a7d8d0e202c288ea1fa430267f8` |
| `vendor_2/etc/ml/lfe.json.eng` | 1661 | `2400727b0ce30a4349f2b2652dd9584ab5dbdb716888a5d6eb312c367251618c` |
| `vendor_2/etc/ml/main_cam_active_track.json.eng` | 5782 | `93b282cea33e4bb17e32000e0c82991e25098a060245f9687bdbfd2e7d5cfba8` |
| `vendor_2/etc/ml/omni.json.eng` | 343 | `6ecc5ee1f7e5c3ca75a854102c7ec6ddcfbbe512c1a24017fd3ff803b529c6df` |
| `vendor_2/etc/ml/omni_post_process_sub_graph.prototxt.eng` | 623 | `e8e547dfc67c399426b9758abc1ca8af3ba0242bb5782e02b8ab315ccefccc5c` |
| `vendor_2/etc/ml/omni_tracking_sub_graph.prototxt.eng` | 2421 | `5a4859fd1b6354c0b2148da2de1c08896222d4c28784a2e7c91c4bdb7a144ad9` |
| `vendor_2/etc/ml/pose3d.json.eng` | 910 | `a320fa59d18cd7c9169272e9a106470b0f432508f1dfb631357c9f0277710706` |
| `vendor_2/etc/ml/pose3d_sub_graph.prototxt.eng` | 2411 | `fc943f5a05601a69d47f3ff42400c20a2284f82cea7b2e081f056f2786a835f7` |
| `vendor_2/etc/ml/pose3d_wavehand.json.eng` | 150 | `4e863a19975ea4995d8e68e16793ac6840208a08c86fe9d7887fee226ae3714a` |
| `vendor_2/etc/ml/pose_preproc_config.json.eng` | 77 | `9f2d05f552c38210a16a6bff370b8a5df3366cbebed617728d59f7a0af57474b` |
| `vendor_2/etc/ml/reid.json.eng` | 2953 | `9c9fcb1def0ada4c8369c631cf1eedc0de66984cc5daac17c15315d05d4564ae` |
| `vendor_2/etc/ml/reid_car.json.eng` | 3198 | `66e33760b330889af95409eef8056ac50677a7e29fa45074cfd0a913c615b9db` |
| `vendor_2/etc/ml/reid_sub_graph.prototxt.eng` | 1603 | `973651ef4c7659b9246a3231cce07cf60d441866553329b1603332ba52db95a0` |
| `vendor_2/etc/ml/scene_classify_config.json.eng` | 122 | `165faa626ac033d1f3337df304b434816e3f2e9008d273bec8507384784b5657` |
| `vendor_2/etc/ml/target_proposal_config.json.eng` | 34 | `3a4954d5c32ac07221d0458e7c1d023ca687dd14469b24c35924947976fc5865` |
| `vendor_2/etc/ml/tracking_sub_graph.prototxt.eng` | 9355 | `d2f72487780ca22119a6f4db87cab8c8fc020bc0b1adbadc79269f6336a4bc52` |
| `vendor_2/etc/ml/vpf_cfg.json.eng` | 6152 | `1a9fa2449008c46bd08d118b6c03a15ed0f7d32dbf0cb14ddabdb41fc0579413` |
| `vendor_2/etc/ml/vpf_frame_manager.json.eng` | 572 | `7c6e314d606446d8c4bc923c6f85975c978d3d87ec79033f06d2ff34fca5e47c` |
| `vendor_2/etc/ml/vpf_storage.json.eng` | 4050 | `fb017b5d83be3bfe0b0ac69a1dc067e459e0cee3f06fcfec7cce1536bd67b15b` |
| `vendor_2/etc/ml/vps_client_config.json.eng` | 1329 | `c8852d2cfc68ff63a8baef82315e050e7ed6388667308a27a6030f2f2772db12` |
| `vendor_2/etc/ml/wave_action_recognition_sub_graph.prototxt.eng` | 2722 | `271e4eae3b932091d2a995eeeeb179be4f20a68f7beab7d2e3151b82b4017783` |
| `vendor_2/etc/ml/yolov8.json.eng` | 1530 | `e662faf1d10490c718df9c7c3eeac4ebe21260bc5310af267989611abee667e2` |
| `vendor_2/model/ml/CarReID_E3_deploy_graph.json.eng` | 1463004 | `c4d0ca63d2cda549b4b1893b2c3851ac102acf431e17e8dab5ee9a47cc991503` |
| `vendor_2/model/ml/hand_gesture_add_fist_0403_2.json.eng` | 1114676 | `adce7d260d012259330d4eacca5043c0ceccf2e0e32ac241eabf0f02806127a6` |
| `vendor_2/model/ml/handgesture_0515.json.eng` | 1114676 | `ad53d38295c98824a2a0a13e5735c0261432c85f7472381347bc299adfa805a0` |
| `vendor_2/model/ml/handgesture_0520.json.eng` | 1114676 | `e66436473ce190a2f78bf1e5870f8ef1bf6adc3976416f16d5ddafa129300161` |
| `vendor_2/model/ml/net_aesthetic_e3_dsp_case0_graph.json.eng` | 1946112 | `ccd6ab3c611ca99a3e6f31acaf7002efd756850db992933e03ed102d48abcedc` |
| `vendor_2/model/ml/net_main_aesthetics_case0_graph.json.eng` | 1573768 | `9cbd95ab4dfc596931e91501649b27c24781c683a7d602b03b0329d2d4c9ead3` |
| `vendor_2/model/ml/net_pose2d3d_e3_mmx_case0_graph.json.eng` | 107656 | `e136f5d46860809c896bb4eece377bc879c040854b2c88c3abbf809ebc0bcd17` |
| `vendor_2/model/ml/net_pose2d_e3_mmx_case0_graph.json.eng` | 4728496 | `3b89c97aadc9421f5bb749a16b44d6da3abd4a5b4746f77c1861dd1564771989` |
| `vendor_2/model/ml/net_reid_acc_8_bits_case0_graph.json.eng` | 1577800 | `bc10a206fcb24c8aa744174de4bd6753ff783b6b8514842410c236536eb076df` |
| `vendor_2/model/ml/net_scene_classify_case0_graph.json.eng` | 26023256 | `34b5c8fca6ee6bd76843dfcaed467790dd5d5d069a0c4aec5da5206b8b56c0ec` |
| `vendor_2/model/ml/net_track_search_mmx_case0_graph.json.eng` | 2510736 | `f15d6afa8f93b373a1837f3d269fa2a78e87cbcc566c82305b579989b25113fb` |
| `vendor_2/model/ml/net_track_template_mmx_case0_graph.json.eng` | 1589936 | `20739f35d1fe24685e9b6c411966124753bd049e0e6fd2374db2ed434c65d8e4` |
| `vendor_2/model/ml/net_vis_1664_512_acc_case0_graph.json.eng` | 2648368 | `56176d4a84c1a9faf5266515e425550e0f957988be68ab4081b4e53f432b958e` |
| `vendor_2/model/ml/net_vis_mask_gray_512_acc_case0_graph.json.eng` | 4179920 | `93015c75e57563a95a57d8dccb482dbcf0850c2389cefde21c4873a18bc09114` |
| `vendor_2/model/ml/pose2d_rle_resexp10_0320_4.json.eng` | 10138440 | `017bc07dfada5a88060c531a186b93403cc3e19f028d03a0be08954636b40d9f` |
| `vendor_2/model/ml/pose2d_rle_resexp10_0515.json.eng` | 10078600 | `7c2e3d49885bec031baf1719e15f6be8acd368c0544eb68a63e477ab2c162aa8` |
| `vendor_2/model/ml/pose2d_to_3d_250223_1.json.eng` | 9316952 | `c3f16f2df9dffa351c2d4d5f1059ad7ef1c1af3cd5800a9acab8deed5cc38137` |
| `vendor_2/model/ml/re_fd.json.eng` | 2258748 | `12e9f99d241a95134cce42b7d88944b1d21fa0cd2853308d45d65de8f7e808fb` |
| `vendor_2/model/ml/release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng` | 5596448 | `133188300eabb904531df4a5922422dcb3eb0056938124718852c3ac2ecabe35` |
| `vendor_2/model/ml/release_gfe_e3mmx_20240128.json.eng` | 5584736 | `0684d182df39d96a2e4dd8dab4ab9b8ca94878e8fd31cc6bc1375a915ee69559` |
| `vendor_2/model/ml/release_gfe_e3mmx_20240318.json.eng` | 5584456 | `ff1fb657c6ea6160c75d3eff54aed67c89a01f65cf228526a613c3cf3f08d261` |
| `vendor_2/model/ml/release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng` | 223560 | `e3fc71fe8bd36a7fa9611d1f6508294e9590e2448922d0a6f8e99d1eef5fd0c2` |
| `vendor_2/model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng` | 232184 | `d799e6289707e94ab06349d41740087d6d17e18015cc7ed918264f36c59671af` |
| `vendor_2/model/ml/release_lfe_e3mmx_20240305_last.json.eng` | 77886 | `9e84cdeccdfc88d0328cc7b87f3bb73f924e255770d50889cd93aa9af3e7b141` |
| `vendor_2/model/ml/release_lfe_e3mmx_20240305_nolast.json.eng` | 209612 | `14092cea706419e68f0b55012a2a792385e0855f271afd1640cecbc73db8d437` |
| `vendor_2/model/ml/release_lfe_e3mmx_20240621_last.json.eng` | 78840 | `f24892f759124cb526048db62bad9c8897c423e2c7b7d4b044e17d77c455daa7` |
| `vendor_2/model/ml/release_lfe_e3mmx_20240621_nolast.json.eng` | 218536 | `8c9d1fe75dd4589663a07cfde3ec8929ecfdcd78a07bdaeab7df70aaab711f92` |
| `vendor_2/model/ml/rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng` | 4719756 | `4f6f3c1570c3a58d5a558fd6dcf5c42ee4558a14e29c8288b0f5ab5b37eb9da7` |
| `vendor_2/model/ml/yolov8_head_det_acc_little.json.eng` | 6352528 | `c46d26a3581caeb2e760eb2ad272ab9e73241acf2bfe93d833eecf569efb6223` |
| `vendor_2/model/nnf/model/cnn_depth_big_acc_640X448.json.eng` | 2539328 | `23c863c139e3407a0d6bea48a475d187c12011207a79f0ed7921a74ee2aee99b` |
| `vendor_2/model/nnf/model/cnn_depth_big_acc_640X448_night.json.eng` | 2447976 | `717148e2e4e06c23cda45e9a87cdaaaa8b162a29754d6e66b90fd61b3e6d5bee` |
| `vendor_2/model/nnf/model/cnn_depth_big_acc_640X640.json.eng` | 2674452 | `807553f9307105e892dfe1a540b5b9c6be74cc1e26a8a066d2e3f653207d435c` |
| `vendor_2/model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng` | 2585856 | `217c9ed770a777154ee48e94280e073b07e6c74b8de698d28ae670b40b18bfa3` |
| `vendor_2/model/nnf/model/cnn_depth_big_acc_large_model_640X448_night.json.eng` | 8472484 | `63d2ae6f47a1a7b4b7a71991e0c082ed7146ff9ce2c535354e7b3bc6461824ca` |
| `vendor_2/model/nnf/model/down_hand_center_detect_320x320.json.eng` | 1198680 | `9126e5e4729317d5d7fe2eb88bb6a1113165979332c46989fbc668efcbb04fe4` |
| `vendor_2/model/nnf/model/down_hand_classify_120x120.json.eng` | 184756 | `cb27f54716c7f584c9942668dc478545ac794a03111825ead4010d8239f32662` |
| `vendor_2/model/nnf/model/marker_qat_down.json.eng` | 354520 | `664fcddeb8973260d55810eb6297b01443961a9f432a60c0da50e469e6cc1680` |
| `vendor_2/model/nnf/model/net_shadow_down_day_e3.json.eng` | 1722988 | `cef63aa3ecfaf6b97b20357f75c39b50fd5dd7b523a4bfecd729e0389111a410` |
| `vendor_2/model/nnf/model/net_skywater_down_day_e3.json.eng` | 1755772 | `2f57bf9d011c8b5be160ac0aece145df66ef7fa9e5d7cefebec4f28109cd0572` |
| `vendor_2/model/nnf/model/net_skywater_down_qat_e3_acc_case0_graph.json.eng` | 1044968 | `31c7502b86afba7f89cea24e103358900a634f09d74d4b474573e997c9f96fa5` |
| `vendor_2/model/nnf/model/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng` | 1225976 | `3dc13af1806b31c1130dc1cd5786ecae294f93448088dd907ac9ed8af5de08ad` |
| `vendor_2/model/nnf/model/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng` | 1228468 | `cf0ec1d3148fb35fe3b0cebf56e4070670fbfb460c06d41df5196e5bea5574af` |
| `vendor_2/model/nnf/model/net_skywater_main_camera_day_e3.json.eng` | 1747724 | `c1226af6f6721af5dc3101bca81971e2fe80081378d9f96b0161962a86cc3ad2` |
| `vendor_2/model/nnf/model/net_skywater_up_day_e3.json.eng` | 1841928 | `b2d4f7a41d5bf015d27e7653ff2d0463d3b6b46efb6eb15b1f1b21613d1eb05a` |
| `vendor_2/model/nnf/model/nnpfr_4032_2268.json.eng` | 11080868 | `99d6a25f1742ba2f132b33cc074f585650f52ae665737dd286503552c471ff51` |
| `vendor_2/model/nnf/model/nnpfr_4032_3024.json.eng` | 14975512 | `1406f477b949dfa2ae6167dcb43d631a302f05a7add7e189c9ac6f3991b1d9bf` |
| `vendor_2/model/nnf/model/nnpfr_4096_2304.json.eng` | 9875588 | `132b25ba983ac76b5435db2ff908603e0acddda35b8031494827ebe883835d6f` |
| `vendor_2/model/nnf/model/nnpfr_4096_3072.json.eng` | 13150684 | `f67f7767aa2708a0a7aff628119a2807cb0b8ffe807794c8d64b8361d4a38aa1` |
| `vendor_2/model/nnf/model/parsing.json.eng` | 950320 | `27055f8b8b0ea0087dc34f5d8285f3ab1a304260a00d2d0cacbca686129760be` |

</details>

## Защищённые файлы vendor

Пути заданы относительно `/vendor`. Хеш контейнера охватывает весь файл поставки. У `bootarea.img` метка TBIE относится к вложенному образу. Идентичность содержимого проверена отдельно по полному хешу полезной нагрузки и параметрам IMaH. [Методика](../evidence.md) · [Назначение групп](../firmware/vendor.md).

| Файл | IMaH | Байт | Контейнер · SHA-256… | Источник | Расшифровка | SHA-256… |
| --- | --- | --- | --- | --- | --- | --- |
| `etc/ml/action_caller_sub_graph.prototxt.eng.enc` | STBE | 1600 | `a84dcccdb992` | `0200` | `action_caller_sub_graph.prototxt.eng` | `e543d4b91973` |
| `etc/ml/action_recognition_config.json.eng.enc` | STBE | 1056 | `bc85fae7f0ff` | `0200` | `action_recognition_config.json.eng` | `3fa5a4a1785d` |
| `etc/ml/app_cfg.json.eng.enc` | STBE | 3488 | `abc29d45160e` | `0200` | `app_cfg.json.eng` | `3a0d4cc60e0b` |
| `etc/ml/cnntk.json.eng.enc` | STBE | 1760 | `5dc2ba1110bb` | `0200` | `cnntk.json.eng` | `54e31c25a083` |
| `etc/ml/dynamic_roi.json.eng.enc` | STBE | 1088 | `1e2cc50e9179` | `0200` | `dynamic_roi.json.eng` | `3f5e55b09d55` |
| `etc/ml/fcm25_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 1856 | `6349632744f5` | `0200` | `fcm25_aesthetics_sub_graph.prototxt.eng` | `3324f701346d` |
| `etc/ml/fcm25_gray_to_nv12_sub_graph.prototxt.eng.enc` | STBE | 1216 | `a3a24f334fcc` | `0200` | `fcm25_gray_to_nv12_sub_graph.prototxt.eng` | `1c46c8c528cb` |
| `etc/ml/fcm_main_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 2112 | `f0cd1c659f12` | `0200` | `fcm_main_aesthetics_sub_graph.prototxt.eng` | `e7a7497c67ae` |
| `etc/ml/fcm_scene_classify_sub_graph.prototxt.eng.enc` | STBE | 2240 | `13b1567a3906` | `0200` | `fcm_scene_classify_sub_graph.prototxt.eng` | `2d410417c72f` |
| `etc/ml/fd_sub_graph.prototxt.eng.enc` | STBE | 2816 | `a409ba2ab8be` | `0200` | `fd_sub_graph.prototxt.eng` | `198c8280377f` |
| `etc/ml/feature_check_sub_graph.prototxt.eng.enc` | STBE | 2272 | `cec02041699c` | `0200` | `feature_check_sub_graph.prototxt.eng` | `d31e7e3e5e82` |
| `etc/ml/gesture_pose_recog_sub_graph.prototxt.eng.enc` | STBE | 5280 | `8b2e9782396b` | `0200` | `gesture_pose_recog_sub_graph.prototxt.eng` | `b1fb11df9837` |
| `etc/ml/gfe.json.eng.enc` | STBE | 1664 | `a8d7219b0ddb` | `0200` | `gfe.json.eng` | `d40c9f2a23bd` |
| `etc/ml/gray_cam_active_track.json.eng.enc` | STBE | 4160 | `ed4a9c2ee760` | `0200` | `gray_cam_active_track.json.eng` | `76146cf04575` |
| `etc/ml/gray_mask_det_sub_graph.prototxt.eng.enc` | STBE | 3552 | `9abd80e376b1` | `0200` | `gray_mask_det_sub_graph.prototxt.eng` | `9842e0ba17fa` |
| `etc/ml/img_extract_sub_graph.prototxt.eng.enc` | STBE | 3232 | `544a9bc19143` | `0200` | `img_extract_sub_graph.prototxt.eng` | `daafb42cd878` |
| `etc/ml/kpsdesc_extract_sub_graph.prototxt.eng.enc` | STBE | 2912 | `aba3b3010ace` | `0200` | `kpsdesc_extract_sub_graph.prototxt.eng` | `978130acabbc` |
| `etc/ml/lfe.json.eng.enc` | STBE | 2272 | `a9f6ada48ae8` | `0200` | `lfe.json.eng` | `2400727b0ce3` |
| `etc/ml/main_cam_active_track.json.eng.enc` | STBE | 6400 | `a8bea9e69136` | `0200` | `main_cam_active_track.json.eng` | `57ef2f728a34` |
| `etc/ml/omni.json.eng.enc` | STBE | 960 | `39c5158ed19a` | `0200` | `omni.json.eng` | `6ecc5ee1f7e5` |
| `etc/ml/omni_post_process_sub_graph.prototxt.eng.enc` | STBE | 1248 | `e3a897debeaa` | `0200` | `omni_post_process_sub_graph.prototxt.eng` | `e8e547dfc67c` |
| `etc/ml/omni_tracking_sub_graph.prototxt.eng.enc` | STBE | 3040 | `d3cdac7617c0` | `0200` | `omni_tracking_sub_graph.prototxt.eng` | `5a4859fd1b63` |
| `etc/ml/pose3d.json.eng.enc` | STBE | 1536 | `6a6ee182f414` | `0200` | `pose3d.json.eng` | `a320fa59d18c` |
| `etc/ml/pose3d_sub_graph.prototxt.eng.enc` | STBE | 3040 | `161a7ccbb563` | `0200` | `pose3d_sub_graph.prototxt.eng` | `fc943f5a0560` |
| `etc/ml/pose3d_wavehand.json.eng.enc` | STBE | 768 | `bd81f8bcb098` | `0200` | `pose3d_wavehand.json.eng` | `4e863a19975e` |
| `etc/ml/pose_preproc_config.json.eng.enc` | STBE | 704 | `a313dd1432e8` | `0200` | `pose_preproc_config.json.eng` | `9f2d05f552c3` |
| `etc/ml/reid.json.eng.enc` | STBE | 3584 | `a36a2b032737` | `0200` | `reid.json.eng` | `9c9fcb1def0a` |
| `etc/ml/reid_car.json.eng.enc` | STBE | 3808 | `6f2283637627` | `0200` | `reid_car.json.eng` | `66e33760b330` |
| `etc/ml/reid_sub_graph.prototxt.eng.enc` | STBE | 2240 | `cad79074a064` | `0200` | `reid_sub_graph.prototxt.eng` | `973651ef4c76` |
| `etc/ml/scene_classify_config.json.eng.enc` | STBE | 736 | `a7972d4fafa4` | `0200` | `scene_classify_config.json.eng` | `165faa626ac0` |
| `etc/ml/target_proposal_config.json.eng.enc` | STBE | 672 | `7845848eb8c1` | `0200` | `target_proposal_config.json.eng` | `3a4954d5c32a` |
| `etc/ml/tracking_sub_graph.prototxt.eng.enc` | STBE | 9984 | `ce9f2ea15527` | `0200` | `tracking_sub_graph.prototxt.eng` | `d2f72487780c` |
| `etc/ml/vpf_cfg.json.eng.enc` | STBE | 6784 | `3866646f1b9c` | `0200` | `vpf_cfg.json.eng` | `1a9fa2449008` |
| `etc/ml/vpf_frame_manager.json.eng.enc` | STBE | 1184 | `003a755bedd9` | `0200` | `vpf_frame_manager.json.eng` | `7c6e314d6064` |
| `etc/ml/vpf_storage.json.eng.enc` | STBE | 4672 | `bba0889ec410` | `0200` | `vpf_storage.json.eng` | `fb017b5d83be` |
| `etc/ml/vps_client_config.json.eng.enc` | STBE | 1952 | `b6c36ef708e4` | `0200` | `vps_client_config.json.eng` | `c8852d2cfc68` |
| `etc/ml/wave_action_recognition_sub_graph.prototxt.eng.enc` | STBE | 3360 | `5a3626dbaeff` | `0200` | `wave_action_recognition_sub_graph.prototxt.eng` | `271e4eae3b93` |
| `etc/ml/yolov8.json.eng.enc` | STBE | 2144 | `311ed49f3925` | `0200` | `yolov8.json.eng` | `e662faf1d104` |
| `firmware/dspf/dsp0.fw` | STBE | 8285664 | `c8018c66ae56` | — | — | — |
| `firmware/dspf/dsp0_no_EC.fw` | STBE | 784160 | `aefd924c1821` | — | — | — |
| `firmware/dspf/dsp1.fw` | STBE | 8285664 | `06edeacaf3b3` | — | — | — |
| `firmware/dspf/dsp1_no_EC.fw` | STBE | 784160 | `0b24b53b1307` | — | — | — |
| `firmware/dspf/dsp2.fw` | STBE | 8285664 | `db81b767b176` | — | — | — |
| `firmware/dspf/dsp2_no_EC.fw` | STBE | 784160 | `54d31800156e` | — | — | — |
| `firmware/dspf/dsp3.fw` | STBE | 8285664 | `635116f33d47` | — | — | — |
| `firmware/dspf/dsp3_no_EC.fw` | STBE | 784160 | `930f8f9c1261` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp0.fw` | STBE | 36704 | `db8e9da80a1e` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp1.fw` | STBE | 36704 | `090844bb9fe1` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp2.fw` | STBE | 36704 | `2d80ead916f1` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp3.fw` | STBE | 36704 | `0352fc6abeb0` | — | — | — |
| `model/ml/CarReID_E3_deploy_graph.json.eng.enc` | STBE | 1463616 | `77e8d52995eb` | `0200` | `CarReID_E3_deploy_graph.json.eng` | `c4d0ca63d2cd` |
| `model/ml/hand_gesture_add_fist_0403_2.json.eng.enc` | STBE | 1115296 | `0f865c4dd4fc` | `0200` | `hand_gesture_add_fist_0403_2.json.eng` | `adce7d260d01` |
| `model/ml/handgesture_0515.json.eng.enc` | STBE | 1115296 | `c65021cb53c0` | `0200` | `handgesture_0515.json.eng` | `ad53d38295c9` |
| `model/ml/handgesture_0520.json.eng.enc` | STBE | 1115296 | `7c7677c3148d` | `0200` | `handgesture_0520.json.eng` | `e66436473ce1` |
| `model/ml/net_aesthetic_e3_dsp_case0_graph.json.eng.enc` | STBE | 1946720 | `8372475a9fc4` | `0200` | `net_aesthetic_e3_dsp_case0_graph.json.eng` | `ccd6ab3c611c` |
| `model/ml/net_main_aesthetics_case0_graph.json.eng.enc` | STBE | 1574400 | `6939fac51288` | `0200` | `net_main_aesthetics_case0_graph.json.eng` | `9cbd95ab4dfc` |
| `model/ml/net_pose2d3d_e3_mmx_case0_graph.json.eng.enc` | STBE | 108288 | `60d1fd81f81f` | `0200` | `net_pose2d3d_e3_mmx_case0_graph.json.eng` | `e136f5d46860` |
| `model/ml/net_pose2d_e3_mmx_case0_graph.json.eng.enc` | STBE | 4729120 | `d68234e50516` | `0200` | `net_pose2d_e3_mmx_case0_graph.json.eng` | `3b89c97aadc9` |
| `model/ml/net_reid_acc_8_bits_case0_graph.json.eng.enc` | STBE | 1578432 | `0fd3304042a1` | `0200` | `net_reid_acc_8_bits_case0_graph.json.eng` | `bc10a206fcb2` |
| `model/ml/net_scene_classify_case0_graph.json.eng.enc` | STBE | 26023872 | `92c5fa1540e9` | `0200` | `net_scene_classify_case0_graph.json.eng` | `34b5c8fca6ee` |
| `model/ml/net_track_search_mmx_case0_graph.json.eng.enc` | STBE | 2511360 | `ecb8ac67eea9` | `0200` | `net_track_search_mmx_case0_graph.json.eng` | `f15d6afa8f93` |
| `model/ml/net_track_template_mmx_case0_graph.json.eng.enc` | STBE | 1590560 | `2bd2dc333a9c` | `0200` | `net_track_template_mmx_case0_graph.json.eng` | `20739f35d1fe` |
| `model/ml/net_vis_1664_512_acc_case0_graph.json.eng.enc` | STBE | 2648992 | `646f4a8ee0f2` | `0200` | `net_vis_1664_512_acc_case0_graph.json.eng` | `56176d4a84c1` |
| `model/ml/net_vis_mask_gray_512_acc_case0_graph.json.eng.enc` | STBE | 4180544 | `5af36494f21b` | `0200` | `net_vis_mask_gray_512_acc_case0_graph.json.eng` | `93015c75e575` |
| `model/ml/pose2d_rle_resexp10_0320_4.json.eng.enc` | STBE | 10139072 | `d3c5103a1ffd` | `0200` | `pose2d_rle_resexp10_0320_4.json.eng` | `017bc07dfada` |
| `model/ml/pose2d_rle_resexp10_0515.json.eng.enc` | STBE | 10079232 | `b0631bec1c39` | `0200` | `pose2d_rle_resexp10_0515.json.eng` | `7c2e3d49885b` |
| `model/ml/pose2d_to_3d_250223_1.json.eng.enc` | STBE | 9317568 | `f953548a3d4b` | `0200` | `pose2d_to_3d_250223_1.json.eng` | `c3f16f2df9df` |
| `model/ml/re_fd.json.eng.enc` | STBE | 2259360 | `9ff6fa0765b4` | `0200` | `re_fd.json.eng` | `12e9f99d241a` |
| `model/ml/release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng.enc` | STBE | 5597056 | `af8fba573f87` | `0200` | `release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng` | `133188300eab` |
| `model/ml/release_gfe_e3mmx_20240128.json.eng.enc` | STBE | 5585344 | `48457e84fec5` | `0200` | `release_gfe_e3mmx_20240128.json.eng` | `0684d182df39` |
| `model/ml/release_gfe_e3mmx_20240318.json.eng.enc` | STBE | 5585088 | `4513419b2603` | `0200` | `release_gfe_e3mmx_20240318.json.eng` | `ff1fb657c6ea` |
| `model/ml/release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng.enc` | STBE | 224192 | `d5a3abfea383` | `0200` | `release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng` | `e3fc71fe8bd3` |
| `model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng.enc` | STBE | 679040 | `1afdadb30ee4` | `0200` | `release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng` | `591ef2c0d5e0` |
| `model/ml/release_lfe_e3mmx_20240305_last.json.eng.enc` | STBE | 78496 | `91437b69b0f6` | `0200` | `release_lfe_e3mmx_20240305_last.json.eng` | `9e84cdeccdfc` |
| `model/ml/release_lfe_e3mmx_20240305_nolast.json.eng.enc` | STBE | 210240 | `b2fb1c30f6d5` | `0200` | `release_lfe_e3mmx_20240305_nolast.json.eng` | `14092cea7064` |
| `model/ml/release_lfe_e3mmx_20240621_last.json.eng.enc` | STBE | 79456 | `11f4a508f4bd` | `0200` | `release_lfe_e3mmx_20240621_last.json.eng` | `f24892f75912` |
| `model/ml/release_lfe_e3mmx_20240621_nolast.json.eng.enc` | STBE | 219168 | `ec1535195cba` | `0200` | `release_lfe_e3mmx_20240621_nolast.json.eng` | `8c9d1fe75dd4` |
| `model/ml/rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng.enc` | STBE | 4720384 | `25c7ac20fa0f` | `0200` | `rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng` | `4f6f3c1570c3` |
| `model/ml/yolov8_head_det_acc_little.json.eng.enc` | STBE | 6353152 | `04e8b8b57696` | `0200` | `yolov8_head_det_acc_little.json.eng` | `c46d26a3581c` |
| `model/nnf/model/cnn_depth_big_acc_640X448.json.eng.enc` | STBE | 2539936 | `48ddfe45b2e1` | `0200` | [`cnn_depth_big_acc_640X448.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448.json.eng) | `23c863c139e3` |
| `model/nnf/model/cnn_depth_big_acc_640X448_night.json.eng.enc` | STBE | 2448608 | `12b0c6096189` | `0200` | [`cnn_depth_big_acc_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448_night.json.eng) | `717148e2e4e0` |
| `model/nnf/model/cnn_depth_big_acc_640X640.json.eng.enc` | STBE | 2675072 | `fb265aa56ab4` | `0200` | [`cnn_depth_big_acc_640X640.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640.json.eng) | `807553f93071` |
| `model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | STBE | 2586464 | `8b46ba706ad7` | `0200` | [`cnn_depth_big_acc_640X640_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640_night.json.eng) | `217c9ed770a7` |
| `model/nnf/model/cnn_depth_big_acc_large_model_640X448_night.json.eng.enc` | STBE | 8473120 | `fab90bc2cce9` | `0200` | [`cnn_depth_big_acc_large_model_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_large_model_640X448_night.json.eng) | `63d2ae6f47a1` |
| `model/nnf/model/down_hand_center_detect_320x320.json.eng.enc` | STBE | 1199296 | `b274ef4817bf` | `0200` | [`down_hand_center_detect_320x320.json.eng`](../../../../firmware/0700/ml/down_hand_center_detect_320x320.json.eng) | `9126e5e47293` |
| `model/nnf/model/down_hand_classify_120x120.json.eng.enc` | STBE | 185376 | `673dd24e4597` | `0200` | [`down_hand_classify_120x120.json.eng`](../../../../firmware/0700/ml/down_hand_classify_120x120.json.eng) | `cb27f54716c7` |
| `model/nnf/model/marker_qat_down.json.eng.enc` | STBE | 355136 | `f90e5c3d4e3e` | `0200` | [`marker_qat_down.json.eng`](../../../../firmware/0700/ml/marker_qat_down.json.eng) | `664fcddeb897` |
| `model/nnf/model/net_shadow_down_day_e3.json.eng.enc` | STBE | 1723616 | `fd235235b2cc` | `0200` | [`net_shadow_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_shadow_down_day_e3.json.eng) | `cef63aa3ecfa` |
| `model/nnf/model/net_skywater_down_day_e3.json.eng.enc` | STBE | 1842592 | `197ae0ec2664` | `0200` | [`net_skywater_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_down_day_e3.json.eng) | `60a3c97f5cfb` |
| `model/nnf/model/net_skywater_down_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1045600 | `f5d5eedec845` | `0200` | [`net_skywater_down_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_down_qat_e3_acc_case0_graph.json.eng) | `31c7502b86af` |
| `model/nnf/model/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1226592 | `bd5717c23dd8` | `0200` | [`net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng) | `3dc13af1806b` |
| `model/nnf/model/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1229088 | `f20639e8752b` | `0200` | [`net_skywater_fblr_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng) | `cf0ec1d3148f` |
| `model/nnf/model/net_skywater_main_camera_day_e3.json.eng.enc` | STBE | 1748352 | `f6be78835005` | `0200` | [`net_skywater_main_camera_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_main_camera_day_e3.json.eng) | `c1226af6f672` |
| `model/nnf/model/net_skywater_up_day_e3.json.eng.enc` | STBE | 1842560 | `519e48eadebd` | `0200` | [`net_skywater_up_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_up_day_e3.json.eng) | `b2d4f7a41d5b` |
| `model/nnf/model/nnpfr_4032_2268.json.eng.enc` | STBE | 11081504 | `5d37437eeab3` | `0200` | [`nnpfr_4032_2268.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_2268.json.eng) | `99d6a25f1742` |
| `model/nnf/model/nnpfr_4032_3024.json.eng.enc` | STBE | 14976128 | `8a0efca5df3c` | `0200` | [`nnpfr_4032_3024.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_3024.json.eng) | `1406f477b949` |
| `model/nnf/model/nnpfr_4096_2304.json.eng.enc` | STBE | 9876224 | `fd99f642c385` | `0200` | [`nnpfr_4096_2304.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_2304.json.eng) | `132b25ba983a` |
| `model/nnf/model/nnpfr_4096_3072.json.eng.enc` | STBE | 13151296 | `a3512f373076` | `0200` | [`nnpfr_4096_3072.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_3072.json.eng) | `f67f7767aa27` |
| `model/nnf/model/parsing.json.eng.enc` | STBE | 950944 | `23d69c9c9a12` | `0200` | [`parsing.json.eng`](../../../../firmware/0700/ml/parsing.json.eng) | `27055f8b8b0e` |
| `modem_firmware/sparrow2/ap.img` | TBIE | 361952 | `10cb63fdb0a6` | `0200` | `ap.bin` | `9a2ad342557a` |
| `modem_firmware/sparrow2/bootarea.img` | TBIE | 131072 | `ab00705770bb` | — | — | — |
| `modem_firmware/sparrow2/cp.img` | TBIE | 516256 | `4cb8f2ac8bb4` | `0200` | `cp.bin` | `78ddf1cf7ec7` |
| `modem_firmware/sparrow2/dsp.img` | TBIE | 255776 | `a6f1bbd316ec` | `0200` | `dsp.bin` | `1ef3fb1519e6` |
| `modem_firmware/sparrow2/l1c.img` | TBIE | 646976 | `79b0e6ecbd6d` | `0200` | `l1c.bin` | `80531cef9546` |
| `modem_firmware/sparrow2/scp.img` | TBIE | 46816 | `dc146e5f80f5` | `0200` | `scp.bin` | `c507634fed4c` |
| `ta/09db16c0-873b-4fed-b87ea5d2b86293a2.ta` | STBE | 211584 | `2255f54ce573` | `0200` | `fwverify_ta_plain.elf` | `1c92a3e85ac5` |
| `ta/789463d1-d97d-4e90-a2f6039376e92644.ta` | STBE | 356256 | `b85bc6bcbe98` | `0200` | `nfz_ta_plain.elf` | `5d641be86fe1` |
| `ta/ad09a153-f7b6-4dea-8d3034d070d0dc73.ta` | STBE | 129344 | `9426960b8f40` | `0200` | `adsb_ta_plain.elf` | `1372d0aad798` |
| `ta/e91c9402-64a0-470f-88e7bf5d3c606b6a.ta` | STBE | 284384 | `80f909a0f09f` | `0200` | `amt_ta_plain.elf` | `3310f03f5b91` |

---

[Оглавление](../README.md) · [Сводка по образам](../versions.md) · [Проверка](../evidence.md)
