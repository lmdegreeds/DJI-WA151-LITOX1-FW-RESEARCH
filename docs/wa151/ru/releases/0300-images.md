# DJI Lito X1 · 01.00.0300 · Образы

> [В репозитории есть образы 0700](../../../../README.md) · [Распаковка](../../../../UNPACK-RU.md). Остальные пути относятся к исходному исследованию.

[Все версии](../versions.md) · [Релиз](0300.md) · **Образы** · [Программы и настройки](0300-files.md) · [Дерево образов](../firmware/0300-tree.md) · [English](../../en/releases/0300-images.md)

[0200](0200-images.md) · **0300** · [0400](0400-images.md) · [0500](0500-images.md) · [0600](0600-images.md) · [0700](0700-images.md)

Здесь отдельно перечислены образы разделов, защищённые контейнеры и доступные открытые файлы. Размеры даны в байтах. Короткие хеши — первые 12 знаков SHA-256. Прочерк означает, что проверенная расшифровка не найдена ни в одном выпуске.

Базовый каталог — [0200](0200-images.md). В таблицах указан источник каждой заимствованной расшифровки.

## Система и образы разделов

Расшифрованный `0802` содержит ZIP. Файлы `*.raw.img` восстановлены из блочных данных. Остальные пять образов взяты непосредственно из ZIP.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `0802_0300.dec.bin` | 636498483 | `e032b1c4bd6ba31c49366a7ad141f0461de98560f93a6f9bfe49dd3b7983fec1` |
| `system.raw.img` | 603979776 | `d042d97219b50fbecb89545c56f4bcafff07581401c39a91fe939b767bf39274` |
| `vendor.raw.img` | 478146560 | `c890f63ce6ce612510c7beef4bafb9ccda56ac4324910e710ea73eb72c64886d` |
| `squashfs.img` | 79831040 | `49cc98ebeb18ee72e4a092444c8178e2d0c549b0b5417402aad81ea795fa9565` |
| `bootarea.img` | 3332544 | `0302aee2670e095957f8edeae8c5eb0ff744533fd072a0904dc414fe4676f50f` |
| `normal.img` | 21546016 | `1918e071a78c66a1c4f63ae399aaa85f67ec57199f0f34e2e2ceb1e0db9056f1` |
| `scp.img` | 119616 | `d07686630e84a83020a2afe09ba12044e083c50e5ba579880c3a81d95676eaa2` |
| `tos.img` | 570016 | `3c5d79bd3205d23e3aa804b61a98071f49ba4fac1935449db78d6d20055e77a2` |

В таблице приведён фактический размер `vendor.raw.img`. Последний нулевой блок восстановлен только в памяти при [проверке диапазонов](../evidence.md).

**Пути в проекте.** `firmware/0300/` · `firmware/300/extracted/`

## Загрузочные образы E3

`bootloader` и `m7firmware` находятся в `bootarea.img` по смещениям `0x400` и `0x150000`. Столбец IMaH показывает точную длину контейнера с заголовком и подписью. Состав и размеры блоков прочитаны из дескрипторов. Подробности приведены в [главе о загрузке](../firmware/boot.md).

| Образ | IMaH | SHA-256… | auth / enc | anti | Блоки | Открытая копия |
| --- | --- | --- | --- | --- | --- | --- |
| `bootloader` | 238112 | `faa41521546b` | PRAK / STBE | 0 | BLLK + BLFA | — |
| `m7firmware` | 1956288 | `25ae2da70541` | PRAK / STBE | 0 | M7FW + REC1 | — |
| `normal` | 21546016 | `1918e071a78c` | PRAK / STBE | 0 | KERN, KN01…17, LRFS, LDTB, DTB2, DTB3 | — |
| `tos` | 570016 | `3c5d79bd3205` | PRAK / STBE | 0 | LATF + TZOS | — |
| `scp` | 119616 | `d07686630e84` | PRAK / STBE | 0 | BLM0 | — |

`M7FW` · 1562376 байт · `REC1` · 393232 байт. Доступны только размеры по заголовку. Дайджесты в таблице относятся к контейнерам.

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

В `/vendor` сохранились контейнеры TBIE. Отдельные расшифрованные потоки модема для этого выпуска не найдены.

## Доверенные приложения

Расшифровано **3/4**. В таблице указаны источник и SHA-256 открытого ELF. Хеши контейнеров `.ta` приведены в конце страницы.

| TA | Источник | ELF | Байт | SHA-256 |
| --- | --- | --- | --- | --- |
| FW Verify | [0200](0200-images.md) | `fwverify_ta_plain.elf` | 210632 | `1c92a3e85ac58b227086a9bad5769bac812fc0d5e0a32a29157bdc23a73f9ec8` |
| NFZ | — | — | — | — |
| ADS-B | [0200](0200-images.md) | `adsb_ta_plain.elf` | 128400 | `1372d0aad7985281836a399c2abd13ad1b39dd1af613954b2cfc2ade1d72acf9` |
| AMT | [0200](0200-images.md) | `amt_ta_plain.elf` | 283424 | `3310f03f5b91961bf2892bdeab7e525c03c0e06397610e8bf2a14c663ba92f69` |

## Открытые модели и конфигурации

Расшифровано **87/87**. В таблице `vendor` для каждого доступного файла указаны версия-источник и путь к открытой копии.

## Защищённые файлы vendor

Пути заданы относительно `/vendor`. Хеш контейнера охватывает весь файл поставки. У `bootarea.img` метка TBIE относится к вложенному образу. Идентичность содержимого проверена отдельно по полному хешу полезной нагрузки и параметрам IMaH. [Методика](../evidence.md) · [Назначение групп](../firmware/vendor.md).

| Файл | IMaH | Байт | Контейнер · SHA-256… | Источник | Расшифровка | SHA-256… |
| --- | --- | --- | --- | --- | --- | --- |
| `etc/ml/action_caller_sub_graph.prototxt.eng.enc` | STBE | 1600 | `226e8acf0000` | [0200](0200-images.md) | `action_caller_sub_graph.prototxt.eng` | `e543d4b91973` |
| `etc/ml/action_recognition_config.json.eng.enc` | STBE | 1056 | `b849b0e8b8ed` | [0200](0200-images.md) | `action_recognition_config.json.eng` | `3fa5a4a1785d` |
| `etc/ml/app_cfg.json.eng.enc` | STBE | 3488 | `d670cfb00f39` | [0200](0200-images.md) | `app_cfg.json.eng` | `3a0d4cc60e0b` |
| `etc/ml/cnntk.json.eng.enc` | STBE | 1760 | `cc5966127694` | [0200](0200-images.md) | `cnntk.json.eng` | `54e31c25a083` |
| `etc/ml/dynamic_roi.json.eng.enc` | STBE | 1088 | `f2e53b9c5b76` | [0200](0200-images.md) | `dynamic_roi.json.eng` | `3f5e55b09d55` |
| `etc/ml/fcm25_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 1856 | `29e9eba2bc40` | [0200](0200-images.md) | `fcm25_aesthetics_sub_graph.prototxt.eng` | `3324f701346d` |
| `etc/ml/fcm25_gray_to_nv12_sub_graph.prototxt.eng.enc` | STBE | 1216 | `122ca31d7a30` | [0200](0200-images.md) | `fcm25_gray_to_nv12_sub_graph.prototxt.eng` | `1c46c8c528cb` |
| `etc/ml/fcm_main_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 2112 | `62a995815a09` | [0200](0200-images.md) | `fcm_main_aesthetics_sub_graph.prototxt.eng` | `e7a7497c67ae` |
| `etc/ml/fcm_scene_classify_sub_graph.prototxt.eng.enc` | STBE | 2240 | `da7e389561fc` | [0200](0200-images.md) | `fcm_scene_classify_sub_graph.prototxt.eng` | `2d410417c72f` |
| `etc/ml/fd_sub_graph.prototxt.eng.enc` | STBE | 2816 | `978ad7aaf125` | [0200](0200-images.md) | `fd_sub_graph.prototxt.eng` | `198c8280377f` |
| `etc/ml/feature_check_sub_graph.prototxt.eng.enc` | STBE | 2272 | `337c82043350` | [0200](0200-images.md) | `feature_check_sub_graph.prototxt.eng` | `d31e7e3e5e82` |
| `etc/ml/gesture_pose_recog_sub_graph.prototxt.eng.enc` | STBE | 5280 | `8e89f001d58e` | [0200](0200-images.md) | `gesture_pose_recog_sub_graph.prototxt.eng` | `b1fb11df9837` |
| `etc/ml/gfe.json.eng.enc` | STBE | 1664 | `1e38561b0a21` | [0200](0200-images.md) | `gfe.json.eng` | `d40c9f2a23bd` |
| `etc/ml/gray_cam_active_track.json.eng.enc` | STBE | 4160 | `40da840765ce` | [0200](0200-images.md) | `gray_cam_active_track.json.eng` | `76146cf04575` |
| `etc/ml/gray_mask_det_sub_graph.prototxt.eng.enc` | STBE | 3552 | `0dae56dae223` | [0200](0200-images.md) | `gray_mask_det_sub_graph.prototxt.eng` | `9842e0ba17fa` |
| `etc/ml/img_extract_sub_graph.prototxt.eng.enc` | STBE | 3232 | `bef8845ccfea` | [0200](0200-images.md) | `img_extract_sub_graph.prototxt.eng` | `daafb42cd878` |
| `etc/ml/kpsdesc_extract_sub_graph.prototxt.eng.enc` | STBE | 2912 | `99966dedec08` | [0200](0200-images.md) | `kpsdesc_extract_sub_graph.prototxt.eng` | `978130acabbc` |
| `etc/ml/lfe.json.eng.enc` | STBE | 2272 | `11eb7a7c8df9` | [0200](0200-images.md) | `lfe.json.eng` | `2400727b0ce3` |
| `etc/ml/main_cam_active_track.json.eng.enc` | STBE | 6400 | `54ca02fa274f` | [0200](0200-images.md) | `main_cam_active_track.json.eng` | `57ef2f728a34` |
| `etc/ml/omni.json.eng.enc` | STBE | 960 | `3937215f8b2a` | [0200](0200-images.md) | `omni.json.eng` | `6ecc5ee1f7e5` |
| `etc/ml/omni_post_process_sub_graph.prototxt.eng.enc` | STBE | 1248 | `cf2f7e6eb4bb` | [0200](0200-images.md) | `omni_post_process_sub_graph.prototxt.eng` | `e8e547dfc67c` |
| `etc/ml/omni_tracking_sub_graph.prototxt.eng.enc` | STBE | 3040 | `fa4ec441d490` | [0200](0200-images.md) | `omni_tracking_sub_graph.prototxt.eng` | `5a4859fd1b63` |
| `etc/ml/pose3d.json.eng.enc` | STBE | 1536 | `0505357b2c52` | [0200](0200-images.md) | `pose3d.json.eng` | `a320fa59d18c` |
| `etc/ml/pose3d_sub_graph.prototxt.eng.enc` | STBE | 3040 | `4b614f9dd1de` | [0200](0200-images.md) | `pose3d_sub_graph.prototxt.eng` | `fc943f5a0560` |
| `etc/ml/pose3d_wavehand.json.eng.enc` | STBE | 768 | `1d2e1f7650a6` | [0200](0200-images.md) | `pose3d_wavehand.json.eng` | `4e863a19975e` |
| `etc/ml/pose_preproc_config.json.eng.enc` | STBE | 704 | `1216e2dc2bed` | [0200](0200-images.md) | `pose_preproc_config.json.eng` | `9f2d05f552c3` |
| `etc/ml/reid.json.eng.enc` | STBE | 3584 | `24134acaece2` | [0200](0200-images.md) | `reid.json.eng` | `9c9fcb1def0a` |
| `etc/ml/reid_car.json.eng.enc` | STBE | 3808 | `60ef2fe55135` | [0200](0200-images.md) | `reid_car.json.eng` | `66e33760b330` |
| `etc/ml/reid_sub_graph.prototxt.eng.enc` | STBE | 2240 | `d1b319de2654` | [0200](0200-images.md) | `reid_sub_graph.prototxt.eng` | `973651ef4c76` |
| `etc/ml/scene_classify_config.json.eng.enc` | STBE | 736 | `4003b8e27de8` | [0200](0200-images.md) | `scene_classify_config.json.eng` | `165faa626ac0` |
| `etc/ml/target_proposal_config.json.eng.enc` | STBE | 672 | `7efbbbbd16d7` | [0200](0200-images.md) | `target_proposal_config.json.eng` | `3a4954d5c32a` |
| `etc/ml/tracking_sub_graph.prototxt.eng.enc` | STBE | 9984 | `c3690da56384` | [0200](0200-images.md) | `tracking_sub_graph.prototxt.eng` | `d2f72487780c` |
| `etc/ml/vpf_cfg.json.eng.enc` | STBE | 6784 | `ebecdb3ef346` | [0200](0200-images.md) | `vpf_cfg.json.eng` | `1a9fa2449008` |
| `etc/ml/vpf_frame_manager.json.eng.enc` | STBE | 1184 | `c9e968cbf5af` | [0200](0200-images.md) | `vpf_frame_manager.json.eng` | `7c6e314d6064` |
| `etc/ml/vpf_storage.json.eng.enc` | STBE | 4672 | `21409bc87104` | [0200](0200-images.md) | `vpf_storage.json.eng` | `fb017b5d83be` |
| `etc/ml/vps_client_config.json.eng.enc` | STBE | 1952 | `58b5afa2a0d8` | [0200](0200-images.md) | `vps_client_config.json.eng` | `c8852d2cfc68` |
| `etc/ml/wave_action_recognition_sub_graph.prototxt.eng.enc` | STBE | 3360 | `b4cdb7dd9038` | [0200](0200-images.md) | `wave_action_recognition_sub_graph.prototxt.eng` | `271e4eae3b93` |
| `etc/ml/yolov8.json.eng.enc` | STBE | 2144 | `4e0c498b2b49` | [0200](0200-images.md) | `yolov8.json.eng` | `e662faf1d104` |
| `firmware/dspf/dsp0.fw` | STBE | 8285664 | `f794e755b807` | — | — | — |
| `firmware/dspf/dsp0_no_EC.fw` | STBE | 784160 | `88e23d374f97` | — | — | — |
| `firmware/dspf/dsp1.fw` | STBE | 8285664 | `3c3cbdd0a854` | — | — | — |
| `firmware/dspf/dsp1_no_EC.fw` | STBE | 784160 | `e83b2ef2f38c` | — | — | — |
| `firmware/dspf/dsp2.fw` | STBE | 8285664 | `fad40af4e97f` | — | — | — |
| `firmware/dspf/dsp2_no_EC.fw` | STBE | 784160 | `533d918475db` | — | — | — |
| `firmware/dspf/dsp3.fw` | STBE | 8285664 | `c604bb5d5b09` | — | — | — |
| `firmware/dspf/dsp3_no_EC.fw` | STBE | 784160 | `221489c6ba23` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp0.fw` | STBE | 36704 | `940d6b2f9ccd` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp1.fw` | STBE | 36704 | `f403a2940bd3` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp2.fw` | STBE | 36704 | `2d74c334ddbf` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp3.fw` | STBE | 36704 | `37abf00ec9f3` | — | — | — |
| `model/ml/CarReID_E3_deploy_graph.json.eng.enc` | STBE | 1463616 | `18d863c6ae25` | [0200](0200-images.md) | `CarReID_E3_deploy_graph.json.eng` | `c4d0ca63d2cd` |
| `model/ml/hand_gesture_add_fist_0403_2.json.eng.enc` | STBE | 1115296 | `5270a78923af` | [0200](0200-images.md) | `hand_gesture_add_fist_0403_2.json.eng` | `adce7d260d01` |
| `model/ml/handgesture_0515.json.eng.enc` | STBE | 1115296 | `9f9e5697ee44` | [0200](0200-images.md) | `handgesture_0515.json.eng` | `ad53d38295c9` |
| `model/ml/handgesture_0520.json.eng.enc` | STBE | 1115296 | `c3f929b510be` | [0200](0200-images.md) | `handgesture_0520.json.eng` | `e66436473ce1` |
| `model/ml/net_aesthetic_e3_dsp_case0_graph.json.eng.enc` | STBE | 1946720 | `70f14411b1f1` | [0200](0200-images.md) | `net_aesthetic_e3_dsp_case0_graph.json.eng` | `ccd6ab3c611c` |
| `model/ml/net_main_aesthetics_case0_graph.json.eng.enc` | STBE | 1574400 | `15eb07bdf085` | [0200](0200-images.md) | `net_main_aesthetics_case0_graph.json.eng` | `9cbd95ab4dfc` |
| `model/ml/net_pose2d3d_e3_mmx_case0_graph.json.eng.enc` | STBE | 108288 | `b776989f3b49` | [0200](0200-images.md) | `net_pose2d3d_e3_mmx_case0_graph.json.eng` | `e136f5d46860` |
| `model/ml/net_pose2d_e3_mmx_case0_graph.json.eng.enc` | STBE | 4729120 | `9cdeff7c66f3` | [0200](0200-images.md) | `net_pose2d_e3_mmx_case0_graph.json.eng` | `3b89c97aadc9` |
| `model/ml/net_reid_acc_8_bits_case0_graph.json.eng.enc` | STBE | 1578432 | `9bcd45dcc53d` | [0200](0200-images.md) | `net_reid_acc_8_bits_case0_graph.json.eng` | `bc10a206fcb2` |
| `model/ml/net_scene_classify_case0_graph.json.eng.enc` | STBE | 26023872 | `1caff9017841` | [0200](0200-images.md) | `net_scene_classify_case0_graph.json.eng` | `34b5c8fca6ee` |
| `model/ml/net_track_search_mmx_case0_graph.json.eng.enc` | STBE | 2511360 | `c453f06d7c4b` | [0200](0200-images.md) | `net_track_search_mmx_case0_graph.json.eng` | `f15d6afa8f93` |
| `model/ml/net_track_template_mmx_case0_graph.json.eng.enc` | STBE | 1590560 | `0e0da1760eb1` | [0200](0200-images.md) | `net_track_template_mmx_case0_graph.json.eng` | `20739f35d1fe` |
| `model/ml/net_vis_1664_512_acc_case0_graph.json.eng.enc` | STBE | 2648992 | `367832c79d7b` | [0200](0200-images.md) | `net_vis_1664_512_acc_case0_graph.json.eng` | `56176d4a84c1` |
| `model/ml/net_vis_mask_gray_512_acc_case0_graph.json.eng.enc` | STBE | 4180544 | `e896666a6f50` | [0200](0200-images.md) | `net_vis_mask_gray_512_acc_case0_graph.json.eng` | `93015c75e575` |
| `model/ml/pose2d_rle_resexp10_0320_4.json.eng.enc` | STBE | 10139072 | `2b84b96fef73` | [0200](0200-images.md) | `pose2d_rle_resexp10_0320_4.json.eng` | `017bc07dfada` |
| `model/ml/pose2d_rle_resexp10_0515.json.eng.enc` | STBE | 10079232 | `7e48d22e9ce7` | [0200](0200-images.md) | `pose2d_rle_resexp10_0515.json.eng` | `7c2e3d49885b` |
| `model/ml/pose2d_to_3d_250223_1.json.eng.enc` | STBE | 9317568 | `a8a67e669098` | [0200](0200-images.md) | `pose2d_to_3d_250223_1.json.eng` | `c3f16f2df9df` |
| `model/ml/re_fd.json.eng.enc` | STBE | 2259360 | `50c75f617a61` | [0200](0200-images.md) | `re_fd.json.eng` | `12e9f99d241a` |
| `model/ml/release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng.enc` | STBE | 5597056 | `794662fb5355` | [0200](0200-images.md) | `release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng` | `133188300eab` |
| `model/ml/release_gfe_e3mmx_20240128.json.eng.enc` | STBE | 5585344 | `e74f8d5f164e` | [0200](0200-images.md) | `release_gfe_e3mmx_20240128.json.eng` | `0684d182df39` |
| `model/ml/release_gfe_e3mmx_20240318.json.eng.enc` | STBE | 5585088 | `c7a63c309626` | [0200](0200-images.md) | `release_gfe_e3mmx_20240318.json.eng` | `ff1fb657c6ea` |
| `model/ml/release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng.enc` | STBE | 224192 | `1a2767bb2b00` | [0200](0200-images.md) | `release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng` | `e3fc71fe8bd3` |
| `model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng.enc` | STBE | 679040 | `f0582eb13841` | [0200](0200-images.md) | `release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng` | `591ef2c0d5e0` |
| `model/ml/release_lfe_e3mmx_20240305_last.json.eng.enc` | STBE | 78496 | `ddcb0469786e` | [0200](0200-images.md) | `release_lfe_e3mmx_20240305_last.json.eng` | `9e84cdeccdfc` |
| `model/ml/release_lfe_e3mmx_20240305_nolast.json.eng.enc` | STBE | 210240 | `81b1cdccfb01` | [0200](0200-images.md) | `release_lfe_e3mmx_20240305_nolast.json.eng` | `14092cea7064` |
| `model/ml/release_lfe_e3mmx_20240621_last.json.eng.enc` | STBE | 79456 | `2129f1f21d38` | [0200](0200-images.md) | `release_lfe_e3mmx_20240621_last.json.eng` | `f24892f75912` |
| `model/ml/release_lfe_e3mmx_20240621_nolast.json.eng.enc` | STBE | 219168 | `5067405c0f28` | [0200](0200-images.md) | `release_lfe_e3mmx_20240621_nolast.json.eng` | `8c9d1fe75dd4` |
| `model/ml/rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng.enc` | STBE | 4720384 | `4c426ab57471` | [0200](0200-images.md) | `rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng` | `4f6f3c1570c3` |
| `model/ml/yolov8_head_det_acc_little.json.eng.enc` | STBE | 6353152 | `907f870bdca4` | [0200](0200-images.md) | `yolov8_head_det_acc_little.json.eng` | `c46d26a3581c` |
| `model/nnf/model/cnn_depth_big_acc_640X448.json.eng.enc` | STBE | 2539936 | `344ea4df0e48` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448.json.eng) | `23c863c139e3` |
| `model/nnf/model/cnn_depth_big_acc_640X448_night.json.eng.enc` | STBE | 2448608 | `9db5aed7574d` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448_night.json.eng) | `717148e2e4e0` |
| `model/nnf/model/cnn_depth_big_acc_640X640.json.eng.enc` | STBE | 2675072 | `a0d69fd7c508` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640.json.eng) | `807553f93071` |
| `model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | STBE | 2586464 | `42c1ad179920` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640_night.json.eng) | `217c9ed770a7` |
| `model/nnf/model/cnn_depth_big_acc_large_model_640X448_night.json.eng.enc` | STBE | 8473120 | `0ae2a7486268` | [0200](0200-images.md) | [`cnn_depth_big_acc_large_model_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_large_model_640X448_night.json.eng) | `63d2ae6f47a1` |
| `model/nnf/model/down_hand_center_detect_320x320.json.eng.enc` | STBE | 1199296 | `e8b38d66fc9b` | [0200](0200-images.md) | [`down_hand_center_detect_320x320.json.eng`](../../../../firmware/0700/ml/down_hand_center_detect_320x320.json.eng) | `9126e5e47293` |
| `model/nnf/model/down_hand_classify_120x120.json.eng.enc` | STBE | 185376 | `799731b50121` | [0200](0200-images.md) | [`down_hand_classify_120x120.json.eng`](../../../../firmware/0700/ml/down_hand_classify_120x120.json.eng) | `cb27f54716c7` |
| `model/nnf/model/marker_qat_down.json.eng.enc` | STBE | 355136 | `7985591438d5` | [0200](0200-images.md) | [`marker_qat_down.json.eng`](../../../../firmware/0700/ml/marker_qat_down.json.eng) | `664fcddeb897` |
| `model/nnf/model/net_shadow_down_day_e3.json.eng.enc` | STBE | 1723616 | `1432f22b4f2e` | [0200](0200-images.md) | [`net_shadow_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_shadow_down_day_e3.json.eng) | `cef63aa3ecfa` |
| `model/nnf/model/net_skywater_down_day_e3.json.eng.enc` | STBE | 1842592 | `eddb333eedab` | [0200](0200-images.md) | [`net_skywater_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_down_day_e3.json.eng) | `60a3c97f5cfb` |
| `model/nnf/model/net_skywater_down_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1045600 | `4e73c12e7b93` | [0200](0200-images.md) | [`net_skywater_down_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_down_qat_e3_acc_case0_graph.json.eng) | `31c7502b86af` |
| `model/nnf/model/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1226592 | `8a372d1bbd98` | [0200](0200-images.md) | [`net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng) | `3dc13af1806b` |
| `model/nnf/model/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1229088 | `5d6c6e022fb2` | [0200](0200-images.md) | [`net_skywater_fblr_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng) | `cf0ec1d3148f` |
| `model/nnf/model/net_skywater_main_camera_day_e3.json.eng.enc` | STBE | 1748352 | `17fee4f9964c` | [0200](0200-images.md) | [`net_skywater_main_camera_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_main_camera_day_e3.json.eng) | `c1226af6f672` |
| `model/nnf/model/net_skywater_up_day_e3.json.eng.enc` | STBE | 1842560 | `420deea6cef5` | [0200](0200-images.md) | [`net_skywater_up_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_up_day_e3.json.eng) | `b2d4f7a41d5b` |
| `model/nnf/model/nnpfr_4032_2268.json.eng.enc` | STBE | 11081504 | `f727425f3fea` | [0200](0200-images.md) | [`nnpfr_4032_2268.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_2268.json.eng) | `99d6a25f1742` |
| `model/nnf/model/nnpfr_4032_3024.json.eng.enc` | STBE | 14976128 | `2fd823b98837` | [0200](0200-images.md) | [`nnpfr_4032_3024.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_3024.json.eng) | `1406f477b949` |
| `model/nnf/model/nnpfr_4096_2304.json.eng.enc` | STBE | 9876224 | `48d476087db7` | [0200](0200-images.md) | [`nnpfr_4096_2304.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_2304.json.eng) | `132b25ba983a` |
| `model/nnf/model/nnpfr_4096_3072.json.eng.enc` | STBE | 13151296 | `4a35cead8da6` | [0200](0200-images.md) | [`nnpfr_4096_3072.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_3072.json.eng) | `f67f7767aa27` |
| `model/nnf/model/parsing.json.eng.enc` | STBE | 950944 | `4b1e6fa3128a` | [0200](0200-images.md) | [`parsing.json.eng`](../../../../firmware/0700/ml/parsing.json.eng) | `27055f8b8b0e` |
| `modem_firmware/sparrow2/ap.img` | TBIE | 361952 | `1e839077afa1` | — | — | — |
| `modem_firmware/sparrow2/bootarea.img` | TBIE | 131072 | `c718bb33c256` | — | — | — |
| `modem_firmware/sparrow2/cp.img` | TBIE | 516256 | `fe4bddcaa441` | — | — | — |
| `modem_firmware/sparrow2/dsp.img` | TBIE | 255776 | `4a3333772050` | — | — | — |
| `modem_firmware/sparrow2/l1c.img` | TBIE | 646976 | `8fa7e4f08454` | — | — | — |
| `modem_firmware/sparrow2/scp.img` | TBIE | 46816 | `7443b28ca520` | — | — | — |
| `ta/09db16c0-873b-4fed-b87ea5d2b86293a2.ta` | STBE | 211584 | `973c83218c55` | [0200](0200-images.md) | `fwverify_ta_plain.elf` | `1c92a3e85ac5` |
| `ta/789463d1-d97d-4e90-a2f6039376e92644.ta` | STBE | 356256 | `d8b7370584be` | — | — | — |
| `ta/ad09a153-f7b6-4dea-8d3034d070d0dc73.ta` | STBE | 129344 | `37bc24b4c5a8` | [0200](0200-images.md) | `adsb_ta_plain.elf` | `1372d0aad798` |
| `ta/e91c9402-64a0-470f-88e7bf5d3c606b6a.ta` | STBE | 284384 | `8270d4f9d911` | [0200](0200-images.md) | `amt_ta_plain.elf` | `3310f03f5b91` |

---

[Оглавление](../README.md) · [Сводка по образам](../versions.md) · [Проверка](../evidence.md)
