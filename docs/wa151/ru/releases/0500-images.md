# DJI Lito X1 · 01.00.0500 · Образы

> [В репозитории есть образы 0700](../../../../README.md) · [Распаковка](../../../../UNPACK-RU.md). Остальные пути относятся к исходному исследованию.

[Все версии](../versions.md) · [Релиз](0500.md) · **Образы** · [Программы и настройки](0500-files.md) · [Дерево образов](../firmware/0500-tree.md) · [English](../../en/releases/0500-images.md)

[0200](0200-images.md) · [0300](0300-images.md) · [0400](0400-images.md) · **0500** · [0600](0600-images.md) · [0700](0700-images.md)

Здесь отдельно перечислены образы разделов, защищённые контейнеры и доступные открытые файлы. Размеры даны в байтах. Короткие хеши — первые 12 знаков SHA-256. Прочерк означает, что проверенная расшифровка не найдена ни в одном выпуске.

Базовый каталог — [0200](0200-images.md). В таблицах указан источник каждой заимствованной расшифровки.

## Система и образы разделов

Расшифрованный `0802` содержит ZIP. Файлы `*.raw.img` восстановлены из блочных данных. Остальные пять образов взяты непосредственно из ZIP.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `0802_0500.dec.bin` | 636635726 | `46366ec42933f31c969a2d2d2d6c562443a2bfa2ae1e6aa05f47fd4259ce4805` |
| `system.raw.img` | 603979776 | `190e18980da72a464d3ef8517e880660ff2a17c4e76d25bc0fb75472d9de397f` |
| `vendor.raw.img` | 478146560 | `6141ebfd92c43742cd00202a79c8bc599bdb185e6e7c1544db3c6633b7d4c968` |
| `squashfs.img` | 80392192 | `c35a3890f82e71aa7c8582a727e5a46beef3d6eef451b6d9314d36a26f894dd6` |
| `bootarea.img` | 3334272 | `6d895bb8da214b61af93b5e0bd94858e94ae29af19c8aa169dfb8c7d3209b76e` |
| `normal.img` | 21546016 | `e95bcf53c76a7269389ca0fe3c27a61a8cc34f3de9b6990b7876be5c96a465f3` |
| `scp.img` | 119616 | `ef4ca8e29c430bbf4033cd4fb4ccf90f39f7e9d864c835d32eb7afaa427b7e45` |
| `tos.img` | 570016 | `2d084cb6efb776e1a8b962439c0b72156bcab3a6b6c0966c9068699fd29fe2c7` |

В таблице приведён фактический размер `vendor.raw.img`. Последний нулевой блок восстановлен только в памяти при [проверке диапазонов](../evidence.md).

**Пути в проекте.** `firmware/0500/` · `firmware/500/extracted/`

## Загрузочные образы E3

`bootloader` и `m7firmware` находятся в `bootarea.img` по смещениям `0x400` и `0x150000`. Столбец IMaH показывает точную длину контейнера с заголовком и подписью. Состав и размеры блоков прочитаны из дескрипторов. Подробности приведены в [главе о загрузке](../firmware/boot.md).

| Образ | IMaH | SHA-256… | auth / enc | anti | Блоки | Открытая копия |
| --- | --- | --- | --- | --- | --- | --- |
| `bootloader` | 238112 | `9703affb4bc4` | PRAK / STBE | 0 | BLLK + BLFA | — |
| `m7firmware` | 1958016 | `6c2ebfafb4a5` | PRAK / STBE | 0 | M7FW + REC1 | — |
| `normal` | 21546016 | `e95bcf53c76a` | PRAK / STBE | 0 | KERN, KN01…17, LRFS, LDTB, DTB2, DTB3 | — |
| `tos` | 570016 | `2d084cb6efb7` | PRAK / STBE | 0 | LATF + TZOS | — |
| `scp` | 119616 | `ef4ca8e29c43` | PRAK / STBE | 0 | BLM0 | — |

`M7FW` · 1564106 байт · `REC1` · 393232 байт. Доступны только размеры по заголовку. Дайджесты в таблице относятся к контейнерам.

## Периферийные модули

Расшифровано **10/10**. Учитывается и файл другого выпуска, если совпадают полный SHA-256 подписанного модуля и `md5_unsign`. При нескольких копиях указан самый ранний выпуск с проверенным файлом. Прочерк означает, что подтверждённой расшифровки нет.

| Модуль | Версия | Источник | Файл | Байт | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| mc01 | 01.78.00.04 | `0500` | [`mc01.out`](../../../../firmware/0700/modules/mc01.out) | 64160 | `c6bd3a04cc90df48c3ae722ee3e9522aa10a755e9fa61e50e32ffb5c702fbcdd` |
| mc02 | 01.78.01.14 | [0600](0600-images.md) | [`mc02.out`](../../../../firmware/0700/modules/mc02.out) | 84793 | `8551f18189cfef3cb693b490bfcac57a0aec5b0220dbde667a40162a4a62a4ac` |
| B38P | 97.00.01.26 | [0600](0600-images.md) | `b38p.out` | 208704 | `b40c718780a2837f7d4876250ed88d5d8f963ca747661caff1e76d1ec21c2bc9` |
| B39P | 98.00.01.26 | [0600](0600-images.md) | `B39P.out` | 209904 | `c4c37ffc9ac8787a877d1abac10370e0d05f2c77f9e5a0cda9864162c217357a` |
| B38K | 97.00.05.26 | [0600](0600-images.md) | `B38K.out` | 208704 | `fcd8a18682b25e98a3c75145ec27386b7a7d841c5cec963276e92ea8e205c97e` |
| B39K | 98.00.05.26 | [0600](0600-images.md) | `B39K.out` | 209952 | `beadf51b0ae987eb9b9be9408a97e7c94714bb0cae3311514f1493a5cf29062e` |
| BTPP | 05.00.01.26 | [0600](0600-images.md) | `BTPP.out` | 210880 | `71c41a12f822023ec0c6db721250e4d729df8c3b966445759c69fd557b69fb70` |
| BTPK | 05.00.05.26 | [0600](0600-images.md) | `BTPK.out` | 210880 | `0b6058afd0ec5b593ea433faed5b2ab6f26a3cb4fc5203e203519443b7761e69` |
| uc6580 | 01.05.03.01 | [0600](0600-images.md) | [`uc6580.out`](../../../../firmware/0700/modules/uc6580.out) | 436698 | `df6c15679340bc0debaf251d296a5487cbd50e59484040d371fd13a7da6e227f` |
| bk1661 | 05.26.20.03 | [0600](0600-images.md) | [`bk1661.out`](../../../../firmware/0700/modules/bk1661.out) | 2097184 | `16c3e0321bb97e9163acd9974f7f48b4ac3a0668900f0081d745d90eba2a0624` |

## Sparrow2

Пять открытых потоков и семь извлечённых блоков сверены с `verify.json`. `scp.bin` относится к модему. Образ `scp` из таблицы E3 обслуживает другую подсистему.

| Файл | Байт | plain_cksum | SHA-256 |
| --- | --- | --- | --- |
| `ap.bin` | 361568 | `0x149ea05c` | `c88d0e1e0cefa291b634b3eb2cafbbbcfac788aba2db7833c1424172a23aa3a9` |
| `cp.bin` | 515552 | `0x242db7d9` | `6171dcf97555450ccb13b694ca144ddd833ee9036b4ae04dce4da1a2a584fb7f` |
| `dsp.bin` | 255552 | `0x3b602abb` | `6e04310f609ffd163bb94656c898af19823db8ac1ba94a9da4c50fdd441f32e1` |
| `l1c.bin` | 646432 | `0xad53ef59` | `d50e5cae3b00bc5cf0cd1f04fb76f3f910dc2724fd3b2fd563f072ef2f18a5c6` |
| `scp.bin` | 46208 | `0x590559b3` | `c507634fed4c827590cca5c64408773d6dc7f2cdf10ff3537764698bdd16d483` |

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `ap_BLLK.bin` | 361544 | `5cf9d58869bdf216e29ae834ac7240287990b705ac4f766c37cdee78e25e7625` |
| `cp_BLLK.bin` | 456920 | `d89eec5162cc6197a75fcd660376c01870421b3b7a1f1098d2b617d2a15a5c62` |
| `cp_CP2.bin` | 58612 | `d0fde7fbc6f3eafb6d3f588afa3e29518a7cb191696395dbe8919457af44e258` |
| `dsp_BLLK.bin` | 255552 | `6e04310f609ffd163bb94656c898af19823db8ac1ba94a9da4c50fdd441f32e1` |
| `l1c_BLLK.bin` | 315348 | `5db48f61842108871c15e8c29db493f913a1459daa78524e106b821d2ef24fd1` |
| `l1c_L1C2.bin` | 331064 | `dba2538684da201a1a3eef6b4431975cbfb0dd3c8c1b0c62b7b82af5a2f40001` |
| `scp_BLM0.bin` | 46188 | `9362ef18682cffc65ff14dc9b95fcd96e2589d18eb4da514508c6f7f9da43c9f` |

## Доверенные приложения

Расшифровано **3/4**. В таблице указаны источник и SHA-256 открытого ELF. Хеши контейнеров `.ta` приведены в конце страницы.

| TA | Источник | ELF | Байт | SHA-256 |
| --- | --- | --- | --- | --- |
| FW Verify | [0600](0600-images.md) | `fwverify_0600_plain.elf` | 210632 | `57cd06a7372f4d307e4c3704789e6456d0010c5b1e65f2c40ed40739abca3577` |
| NFZ | — | — | — | — |
| ADS-B | [0200](0200-images.md) | `adsb_ta_plain.elf` | 128400 | `1372d0aad7985281836a399c2abd13ad1b39dd1af613954b2cfc2ade1d72acf9` |
| AMT | [0600](0600-images.md) | `amt_0600_plain.elf` | 287520 | `f8483296928657769d97b3eb794a5fd7a895b6a0dd1720d4573c461366a266b1` |

## Открытые модели и конфигурации

Расшифровано **20/87**. В таблице `vendor` для каждого доступного файла указаны версия-источник и путь к открытой копии.

## Защищённые файлы vendor

Пути заданы относительно `/vendor`. Хеш контейнера охватывает весь файл поставки. У `bootarea.img` метка TBIE относится к вложенному образу. Идентичность содержимого проверена отдельно по полному хешу полезной нагрузки и параметрам IMaH. [Методика](../evidence.md) · [Назначение групп](../firmware/vendor.md).

| Файл | IMaH | Байт | Контейнер · SHA-256… | Источник | Расшифровка | SHA-256… |
| --- | --- | --- | --- | --- | --- | --- |
| `etc/ml/action_caller_sub_graph.prototxt.eng.enc` | STBE | 1600 | `5583cce6f2af` | — | — | — |
| `etc/ml/action_recognition_config.json.eng.enc` | STBE | 1056 | `3cb251f31c9c` | — | — | — |
| `etc/ml/app_cfg.json.eng.enc` | STBE | 3488 | `d2b3a7f9def9` | — | — | — |
| `etc/ml/cnntk.json.eng.enc` | STBE | 1760 | `18932d4d05e3` | — | — | — |
| `etc/ml/dynamic_roi.json.eng.enc` | STBE | 1088 | `e346dd32db8b` | — | — | — |
| `etc/ml/fcm25_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 1856 | `3644ae27a1b7` | — | — | — |
| `etc/ml/fcm25_gray_to_nv12_sub_graph.prototxt.eng.enc` | STBE | 1216 | `d9995cb78ae6` | — | — | — |
| `etc/ml/fcm_main_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 2112 | `e808de1bf6fc` | — | — | — |
| `etc/ml/fcm_scene_classify_sub_graph.prototxt.eng.enc` | STBE | 2240 | `404bf7fd45dc` | — | — | — |
| `etc/ml/fd_sub_graph.prototxt.eng.enc` | STBE | 2816 | `75d3e537c081` | — | — | — |
| `etc/ml/feature_check_sub_graph.prototxt.eng.enc` | STBE | 2272 | `799162cf90ce` | — | — | — |
| `etc/ml/gesture_pose_recog_sub_graph.prototxt.eng.enc` | STBE | 5280 | `33cb4f85856d` | — | — | — |
| `etc/ml/gfe.json.eng.enc` | STBE | 1664 | `a0f13deccd8e` | — | — | — |
| `etc/ml/gray_cam_active_track.json.eng.enc` | STBE | 4160 | `3097b4148dba` | — | — | — |
| `etc/ml/gray_mask_det_sub_graph.prototxt.eng.enc` | STBE | 3552 | `d50c88a3a9a4` | — | — | — |
| `etc/ml/img_extract_sub_graph.prototxt.eng.enc` | STBE | 3232 | `cf404589f0cb` | — | — | — |
| `etc/ml/kpsdesc_extract_sub_graph.prototxt.eng.enc` | STBE | 2912 | `708b274cfa89` | — | — | — |
| `etc/ml/lfe.json.eng.enc` | STBE | 2272 | `5afe8d0c4af2` | — | — | — |
| `etc/ml/main_cam_active_track.json.eng.enc` | STBE | 6400 | `8088a57a18df` | — | — | — |
| `etc/ml/omni.json.eng.enc` | STBE | 960 | `601e7c7055ec` | — | — | — |
| `etc/ml/omni_post_process_sub_graph.prototxt.eng.enc` | STBE | 1248 | `364acbaddc40` | — | — | — |
| `etc/ml/omni_tracking_sub_graph.prototxt.eng.enc` | STBE | 3040 | `2837fe398821` | — | — | — |
| `etc/ml/pose3d.json.eng.enc` | STBE | 1536 | `59e4e1a0dfa2` | — | — | — |
| `etc/ml/pose3d_sub_graph.prototxt.eng.enc` | STBE | 3040 | `68e90394305b` | — | — | — |
| `etc/ml/pose3d_wavehand.json.eng.enc` | STBE | 768 | `6d811b857dea` | — | — | — |
| `etc/ml/pose_preproc_config.json.eng.enc` | STBE | 704 | `bd0246097365` | — | — | — |
| `etc/ml/reid.json.eng.enc` | STBE | 3584 | `4133d7dca360` | — | — | — |
| `etc/ml/reid_car.json.eng.enc` | STBE | 3808 | `d53006253436` | — | — | — |
| `etc/ml/reid_sub_graph.prototxt.eng.enc` | STBE | 2240 | `21ae82fe6cc7` | — | — | — |
| `etc/ml/scene_classify_config.json.eng.enc` | STBE | 736 | `aa00c9705795` | — | — | — |
| `etc/ml/target_proposal_config.json.eng.enc` | STBE | 672 | `523794633841` | — | — | — |
| `etc/ml/tracking_sub_graph.prototxt.eng.enc` | STBE | 9984 | `8c48bfed9360` | — | — | — |
| `etc/ml/vpf_cfg.json.eng.enc` | STBE | 6784 | `07cdf85ec78f` | — | — | — |
| `etc/ml/vpf_frame_manager.json.eng.enc` | STBE | 1184 | `293aa8bb70ba` | — | — | — |
| `etc/ml/vpf_storage.json.eng.enc` | STBE | 4672 | `c26eaf6fd2ab` | — | — | — |
| `etc/ml/vps_client_config.json.eng.enc` | STBE | 1952 | `0483be5c0c14` | — | — | — |
| `etc/ml/wave_action_recognition_sub_graph.prototxt.eng.enc` | STBE | 3360 | `6337ba460d90` | — | — | — |
| `etc/ml/yolov8.json.eng.enc` | STBE | 2144 | `8a2202a7b325` | — | — | — |
| `firmware/dspf/dsp0.fw` | STBE | 8285664 | `09851976e16a` | — | — | — |
| `firmware/dspf/dsp0_no_EC.fw` | STBE | 784160 | `9b3f87eb6ee3` | — | — | — |
| `firmware/dspf/dsp1.fw` | STBE | 8285664 | `886a593931da` | — | — | — |
| `firmware/dspf/dsp1_no_EC.fw` | STBE | 784160 | `2f855a2749fb` | — | — | — |
| `firmware/dspf/dsp2.fw` | STBE | 8285664 | `665521e698ac` | — | — | — |
| `firmware/dspf/dsp2_no_EC.fw` | STBE | 784160 | `299661d127a1` | — | — | — |
| `firmware/dspf/dsp3.fw` | STBE | 8285664 | `f5e21ecd51d9` | — | — | — |
| `firmware/dspf/dsp3_no_EC.fw` | STBE | 784160 | `3effa1e7ff81` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp0.fw` | STBE | 36704 | `2993c99c78d1` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp1.fw` | STBE | 36704 | `5bd7693c3f3c` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp2.fw` | STBE | 36704 | `80e92906dd99` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp3.fw` | STBE | 36704 | `b16f175fabd5` | — | — | — |
| `model/ml/CarReID_E3_deploy_graph.json.eng.enc` | STBE | 1463616 | `a8aae24f07b5` | — | — | — |
| `model/ml/hand_gesture_add_fist_0403_2.json.eng.enc` | STBE | 1115296 | `bb750ba48a0a` | — | — | — |
| `model/ml/handgesture_0515.json.eng.enc` | STBE | 1115296 | `657990ceab93` | — | — | — |
| `model/ml/handgesture_0520.json.eng.enc` | STBE | 1115296 | `32a00b6e8136` | — | — | — |
| `model/ml/net_aesthetic_e3_dsp_case0_graph.json.eng.enc` | STBE | 1946720 | `43a78ec7cc7b` | — | — | — |
| `model/ml/net_main_aesthetics_case0_graph.json.eng.enc` | STBE | 1574400 | `cb8ad5c08f8c` | — | — | — |
| `model/ml/net_pose2d3d_e3_mmx_case0_graph.json.eng.enc` | STBE | 108288 | `4a54c3dfdd05` | — | — | — |
| `model/ml/net_pose2d_e3_mmx_case0_graph.json.eng.enc` | STBE | 4729120 | `2d111bc0835b` | — | — | — |
| `model/ml/net_reid_acc_8_bits_case0_graph.json.eng.enc` | STBE | 1578432 | `f52ee5aa909a` | — | — | — |
| `model/ml/net_scene_classify_case0_graph.json.eng.enc` | STBE | 26023872 | `b5bb55602bec` | — | — | — |
| `model/ml/net_track_search_mmx_case0_graph.json.eng.enc` | STBE | 2511360 | `000b4601efad` | — | — | — |
| `model/ml/net_track_template_mmx_case0_graph.json.eng.enc` | STBE | 1590560 | `ead7f66f90c6` | — | — | — |
| `model/ml/net_vis_1664_512_acc_case0_graph.json.eng.enc` | STBE | 2648992 | `95fdf7de6b56` | — | — | — |
| `model/ml/net_vis_mask_gray_512_acc_case0_graph.json.eng.enc` | STBE | 4180544 | `314f68f72da8` | — | — | — |
| `model/ml/pose2d_rle_resexp10_0320_4.json.eng.enc` | STBE | 10139072 | `ea438f5bd535` | — | — | — |
| `model/ml/pose2d_rle_resexp10_0515.json.eng.enc` | STBE | 10079232 | `9139c3542df2` | — | — | — |
| `model/ml/pose2d_to_3d_250223_1.json.eng.enc` | STBE | 9317568 | `6b0eb3b48e69` | — | — | — |
| `model/ml/re_fd.json.eng.enc` | STBE | 2259360 | `4cecada8e359` | — | — | — |
| `model/ml/release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng.enc` | STBE | 5597056 | `9d620dd98fef` | — | — | — |
| `model/ml/release_gfe_e3mmx_20240128.json.eng.enc` | STBE | 5585344 | `ee5a5c187707` | — | — | — |
| `model/ml/release_gfe_e3mmx_20240318.json.eng.enc` | STBE | 5585088 | `a441dc42adb5` | — | — | — |
| `model/ml/release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng.enc` | STBE | 224192 | `6799b0c5afa6` | — | — | — |
| `model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng.enc` | STBE | 679040 | `e35d110e0cbe` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240305_last.json.eng.enc` | STBE | 78496 | `c23eb310c53d` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240305_nolast.json.eng.enc` | STBE | 210240 | `395385586491` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240621_last.json.eng.enc` | STBE | 79456 | `bbb9792ce544` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240621_nolast.json.eng.enc` | STBE | 219168 | `1fcce819fee6` | — | — | — |
| `model/ml/rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng.enc` | STBE | 4720384 | `efb6d1b1ab8c` | — | — | — |
| `model/ml/yolov8_head_det_acc_little.json.eng.enc` | STBE | 6353152 | `a6406e76ff5f` | — | — | — |
| `model/nnf/model/cnn_depth_big_acc_640X448.json.eng.enc` | STBE | 2539936 | `7ad56b8316b2` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448.json.eng) | `23c863c139e3` |
| `model/nnf/model/cnn_depth_big_acc_640X448_night.json.eng.enc` | STBE | 2448608 | `49411917c9fd` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448_night.json.eng) | `717148e2e4e0` |
| `model/nnf/model/cnn_depth_big_acc_640X640.json.eng.enc` | STBE | 2675072 | `b0f4272d3213` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640.json.eng) | `807553f93071` |
| `model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | STBE | 2586464 | `e4888d30cfc5` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640_night.json.eng) | `217c9ed770a7` |
| `model/nnf/model/cnn_depth_big_acc_large_model_640X448_night.json.eng.enc` | STBE | 8473120 | `bb6fe129eabb` | [0200](0200-images.md) | [`cnn_depth_big_acc_large_model_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_large_model_640X448_night.json.eng) | `63d2ae6f47a1` |
| `model/nnf/model/down_hand_center_detect_320x320.json.eng.enc` | STBE | 1199296 | `34cf34c544b9` | [0200](0200-images.md) | [`down_hand_center_detect_320x320.json.eng`](../../../../firmware/0700/ml/down_hand_center_detect_320x320.json.eng) | `9126e5e47293` |
| `model/nnf/model/down_hand_classify_120x120.json.eng.enc` | STBE | 185376 | `394e98a79850` | [0200](0200-images.md) | [`down_hand_classify_120x120.json.eng`](../../../../firmware/0700/ml/down_hand_classify_120x120.json.eng) | `cb27f54716c7` |
| `model/nnf/model/marker_qat_down.json.eng.enc` | STBE | 355136 | `d5a617335405` | [0200](0200-images.md) | [`marker_qat_down.json.eng`](../../../../firmware/0700/ml/marker_qat_down.json.eng) | `664fcddeb897` |
| `model/nnf/model/net_shadow_down_day_e3.json.eng.enc` | STBE | 1723616 | `a8d7fde609f9` | [0200](0200-images.md) | [`net_shadow_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_shadow_down_day_e3.json.eng) | `cef63aa3ecfa` |
| `model/nnf/model/net_skywater_down_day_e3.json.eng.enc` | STBE | 1842592 | `9c480ae4bae7` | [0200](0200-images.md) | [`net_skywater_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_down_day_e3.json.eng) | `60a3c97f5cfb` |
| `model/nnf/model/net_skywater_down_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1045600 | `114878a39511` | [0200](0200-images.md) | [`net_skywater_down_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_down_qat_e3_acc_case0_graph.json.eng) | `31c7502b86af` |
| `model/nnf/model/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1226592 | `cc9e9fcf039f` | [0200](0200-images.md) | [`net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng) | `3dc13af1806b` |
| `model/nnf/model/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1229088 | `ddf422658b67` | [0200](0200-images.md) | [`net_skywater_fblr_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng) | `cf0ec1d3148f` |
| `model/nnf/model/net_skywater_main_camera_day_e3.json.eng.enc` | STBE | 1748352 | `c86827540e28` | [0200](0200-images.md) | [`net_skywater_main_camera_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_main_camera_day_e3.json.eng) | `c1226af6f672` |
| `model/nnf/model/net_skywater_up_day_e3.json.eng.enc` | STBE | 1842560 | `dba7265d03ef` | [0200](0200-images.md) | [`net_skywater_up_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_up_day_e3.json.eng) | `b2d4f7a41d5b` |
| `model/nnf/model/nnpfr_4032_2268.json.eng.enc` | STBE | 11081504 | `2c6869290f6f` | [0200](0200-images.md) | [`nnpfr_4032_2268.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_2268.json.eng) | `99d6a25f1742` |
| `model/nnf/model/nnpfr_4032_3024.json.eng.enc` | STBE | 14976128 | `db383ff111b0` | [0200](0200-images.md) | [`nnpfr_4032_3024.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_3024.json.eng) | `1406f477b949` |
| `model/nnf/model/nnpfr_4096_2304.json.eng.enc` | STBE | 9876224 | `2b40e5f235c6` | [0200](0200-images.md) | [`nnpfr_4096_2304.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_2304.json.eng) | `132b25ba983a` |
| `model/nnf/model/nnpfr_4096_3072.json.eng.enc` | STBE | 13151296 | `ee8d03915643` | [0200](0200-images.md) | [`nnpfr_4096_3072.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_3072.json.eng) | `f67f7767aa27` |
| `model/nnf/model/parsing.json.eng.enc` | STBE | 950944 | `ca58b823e084` | [0200](0200-images.md) | [`parsing.json.eng`](../../../../firmware/0700/ml/parsing.json.eng) | `27055f8b8b0e` |
| `modem_firmware/sparrow2/ap.img` | TBIE | 362176 | `b147c2cdda34` | `0500` | `ap.bin` | `c88d0e1e0cef` |
| `modem_firmware/sparrow2/bootarea.img` | TBIE | 131072 | `bb356038fa10` | — | — | — |
| `modem_firmware/sparrow2/cp.img` | TBIE | 516192 | `4267d49fc824` | `0500` | `cp.bin` | `6171dcf97555` |
| `modem_firmware/sparrow2/dsp.img` | TBIE | 256160 | `c622081d55c5` | `0500` | `dsp.bin` | `6e04310f609f` |
| `modem_firmware/sparrow2/l1c.img` | TBIE | 647072 | `e3f4556ab0b9` | `0500` | `l1c.bin` | `d50e5cae3b00` |
| `modem_firmware/sparrow2/scp.img` | TBIE | 46816 | `12517499c2d6` | `0500` | `scp.bin` | `c507634fed4c` |
| `ta/09db16c0-873b-4fed-b87ea5d2b86293a2.ta` | STBE | 211584 | `79b95faead26` | [0600](0600-images.md) | `fwverify_0600_plain.elf` | `57cd06a7372f` |
| `ta/789463d1-d97d-4e90-a2f6039376e92644.ta` | STBE | 356256 | `bd7fd24a3fa6` | — | — | — |
| `ta/ad09a153-f7b6-4dea-8d3034d070d0dc73.ta` | STBE | 129344 | `12cf9a8e3234` | [0200](0200-images.md) | `adsb_ta_plain.elf` | `1372d0aad798` |
| `ta/e91c9402-64a0-470f-88e7bf5d3c606b6a.ta` | STBE | 288480 | `02cbafb5e8aa` | [0600](0600-images.md) | `amt_0600_plain.elf` | `f84832969286` |

---

[Оглавление](../README.md) · [Сводка по образам](../versions.md) · [Проверка](../evidence.md)
