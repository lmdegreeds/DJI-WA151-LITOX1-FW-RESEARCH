# DJI Lito X1 · 01.00.0400 · Образы

> [В репозитории есть образы 0700](../../../../README.md) · [Распаковка](../../../../UNPACK-RU.md). Остальные пути относятся к исходному исследованию.

[Все версии](../versions.md) · [Релиз](0400.md) · **Образы** · [Программы и настройки](0400-files.md) · [Дерево образов](../firmware/0400-tree.md) · [English](../../en/releases/0400-images.md)

[0200](0200-images.md) · [0300](0300-images.md) · **0400** · [0500](0500-images.md) · [0600](0600-images.md) · [0700](0700-images.md)

Здесь отдельно перечислены образы разделов, защищённые контейнеры и доступные открытые файлы. Размеры даны в байтах. Короткие хеши — первые 12 знаков SHA-256. Прочерк означает, что проверенная расшифровка не найдена ни в одном выпуске.

Базовый каталог — [0200](0200-images.md). В таблицах указан источник каждой заимствованной расшифровки.

## Система и образы разделов

Расшифрованный `0802` содержит ZIP. Файлы `*.raw.img` восстановлены из блочных данных. Остальные пять образов взяты непосредственно из ZIP.

| Файл | Байт | SHA-256 |
| --- | --- | --- |
| `0802_0400.dec.bin` | 637142003 | `964228f79906241fd89bbfbda0a13c458087cfc484c333b1502fb93ab9fa83a2` |
| `system.raw.img` | 603979776 | `4e09a8d9d91d82b6ec505ddfccc6180ab59d9fe5293bf673906390cc031ec055` |
| `vendor.raw.img` | 478146560 | `10ca823c010f3b76933ba335ca60dfb0476c08c11fe3035b7cdee21fec826463` |
| `squashfs.img` | 80388096 | `f3eaae0545d881d34572a10517ffb9fea088cab98ceb4cd7dda3b7aaeb334ce9` |
| `bootarea.img` | 3334272 | `a1ae1669ece0a5db477c746da2d055cda38ccc03a69ed3173679648c4dd06751` |
| `normal.img` | 21546016 | `8d62fe6304e5526bd061b08b3364d25a57f99be8aa1cc3ec56260aec1977e0fd` |
| `scp.img` | 119616 | `b563495a20e0a0adf36ec2d148a42ddf1753cce1c5e39f66f70edd9db26e33b8` |
| `tos.img` | 570016 | `0a24215d40754d9463e05f5297eb09153b0b9f1a8bcb32c2bb83c9a4a333df2e` |

В таблице приведён фактический размер `vendor.raw.img`. Последний нулевой блок восстановлен только в памяти при [проверке диапазонов](../evidence.md).

**Пути в проекте.** `firmware/0400/` · `firmware/400/extracted/`

## Загрузочные образы E3

`bootloader` и `m7firmware` находятся в `bootarea.img` по смещениям `0x400` и `0x150000`. Столбец IMaH показывает точную длину контейнера с заголовком и подписью. Состав и размеры блоков прочитаны из дескрипторов. Подробности приведены в [главе о загрузке](../firmware/boot.md).

| Образ | IMaH | SHA-256… | auth / enc | anti | Блоки | Открытая копия |
| --- | --- | --- | --- | --- | --- | --- |
| `bootloader` | 238112 | `6baeb60b4171` | PRAK / STBE | 0 | BLLK + BLFA | — |
| `m7firmware` | 1958016 | `c7bbbbb98d5e` | PRAK / STBE | 0 | M7FW + REC1 | — |
| `normal` | 21546016 | `8d62fe6304e5` | PRAK / STBE | 0 | KERN, KN01…17, LRFS, LDTB, DTB2, DTB3 | — |
| `tos` | 570016 | `0a24215d4075` | PRAK / STBE | 0 | LATF + TZOS | — |
| `scp` | 119616 | `b563495a20e0` | PRAK / STBE | 0 | BLM0 | — |

`M7FW` · 1564106 байт · `REC1` · 393232 байт. Доступны только размеры по заголовку. Дайджесты в таблице относятся к контейнерам.

## Периферийные модули

Расшифровано **10/10**. Учитывается и файл другого выпуска, если совпадают полный SHA-256 подписанного модуля и `md5_unsign`. При нескольких копиях указан самый ранний выпуск с проверенным файлом. Прочерк означает, что подтверждённой расшифровки нет.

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
| uc6580 | 01.05.03.01 | [0600](0600-images.md) | [`uc6580.out`](../../../../firmware/0700/modules/uc6580.out) | 436698 | `df6c15679340bc0debaf251d296a5487cbd50e59484040d371fd13a7da6e227f` |
| bk1661 | 05.26.20.03 | [0600](0600-images.md) | [`bk1661.out`](../../../../firmware/0700/modules/bk1661.out) | 2097184 | `16c3e0321bb97e9163acd9974f7f48b4ac3a0668900f0081d745d90eba2a0624` |

## Sparrow2

В `/vendor` сохранились контейнеры TBIE. Отдельные расшифрованные потоки модема для этого выпуска не найдены.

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
| `etc/ml/action_caller_sub_graph.prototxt.eng.enc` | STBE | 1600 | `ad42e4e1dc17` | — | — | — |
| `etc/ml/action_recognition_config.json.eng.enc` | STBE | 1056 | `00f68abff3c7` | — | — | — |
| `etc/ml/app_cfg.json.eng.enc` | STBE | 3488 | `d4be200206f2` | — | — | — |
| `etc/ml/cnntk.json.eng.enc` | STBE | 1760 | `76d1c3fdf00c` | — | — | — |
| `etc/ml/dynamic_roi.json.eng.enc` | STBE | 1088 | `ed950fb94a6e` | — | — | — |
| `etc/ml/fcm25_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 1856 | `6c8212623a14` | — | — | — |
| `etc/ml/fcm25_gray_to_nv12_sub_graph.prototxt.eng.enc` | STBE | 1216 | `2f6647d73b19` | — | — | — |
| `etc/ml/fcm_main_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 2112 | `b7b193d51650` | — | — | — |
| `etc/ml/fcm_scene_classify_sub_graph.prototxt.eng.enc` | STBE | 2240 | `e7987a3791e8` | — | — | — |
| `etc/ml/fd_sub_graph.prototxt.eng.enc` | STBE | 2816 | `95489bfed622` | — | — | — |
| `etc/ml/feature_check_sub_graph.prototxt.eng.enc` | STBE | 2272 | `701c59bd8897` | — | — | — |
| `etc/ml/gesture_pose_recog_sub_graph.prototxt.eng.enc` | STBE | 5280 | `d32188f94156` | — | — | — |
| `etc/ml/gfe.json.eng.enc` | STBE | 1664 | `1f2ac9a7649e` | — | — | — |
| `etc/ml/gray_cam_active_track.json.eng.enc` | STBE | 4160 | `b4c80fea4e13` | — | — | — |
| `etc/ml/gray_mask_det_sub_graph.prototxt.eng.enc` | STBE | 3552 | `8cb3915cbca0` | — | — | — |
| `etc/ml/img_extract_sub_graph.prototxt.eng.enc` | STBE | 3232 | `b43a2fe96ec2` | — | — | — |
| `etc/ml/kpsdesc_extract_sub_graph.prototxt.eng.enc` | STBE | 2912 | `fd065675dc45` | — | — | — |
| `etc/ml/lfe.json.eng.enc` | STBE | 2272 | `0dedbadd1fa4` | — | — | — |
| `etc/ml/main_cam_active_track.json.eng.enc` | STBE | 6400 | `0ac2473c4afd` | — | — | — |
| `etc/ml/omni.json.eng.enc` | STBE | 960 | `03d16ff251d4` | — | — | — |
| `etc/ml/omni_post_process_sub_graph.prototxt.eng.enc` | STBE | 1248 | `c4d28b9d64d7` | — | — | — |
| `etc/ml/omni_tracking_sub_graph.prototxt.eng.enc` | STBE | 3040 | `1bbcb3aa6e92` | — | — | — |
| `etc/ml/pose3d.json.eng.enc` | STBE | 1536 | `03601d228d54` | — | — | — |
| `etc/ml/pose3d_sub_graph.prototxt.eng.enc` | STBE | 3040 | `6ceb19f5b471` | — | — | — |
| `etc/ml/pose3d_wavehand.json.eng.enc` | STBE | 768 | `ca921d735bba` | — | — | — |
| `etc/ml/pose_preproc_config.json.eng.enc` | STBE | 704 | `9b68e314b9b4` | — | — | — |
| `etc/ml/reid.json.eng.enc` | STBE | 3584 | `b479ffb839c8` | — | — | — |
| `etc/ml/reid_car.json.eng.enc` | STBE | 3808 | `f43c67902287` | — | — | — |
| `etc/ml/reid_sub_graph.prototxt.eng.enc` | STBE | 2240 | `0faa553901db` | — | — | — |
| `etc/ml/scene_classify_config.json.eng.enc` | STBE | 736 | `d70d07278291` | — | — | — |
| `etc/ml/target_proposal_config.json.eng.enc` | STBE | 672 | `53f619e96b95` | — | — | — |
| `etc/ml/tracking_sub_graph.prototxt.eng.enc` | STBE | 9984 | `546db0556987` | — | — | — |
| `etc/ml/vpf_cfg.json.eng.enc` | STBE | 6784 | `fce669004302` | — | — | — |
| `etc/ml/vpf_frame_manager.json.eng.enc` | STBE | 1184 | `03a4f9df48b5` | — | — | — |
| `etc/ml/vpf_storage.json.eng.enc` | STBE | 4672 | `3fc97a0927f6` | — | — | — |
| `etc/ml/vps_client_config.json.eng.enc` | STBE | 1952 | `8b60d813894f` | — | — | — |
| `etc/ml/wave_action_recognition_sub_graph.prototxt.eng.enc` | STBE | 3360 | `966b8ed895f3` | — | — | — |
| `etc/ml/yolov8.json.eng.enc` | STBE | 2144 | `d4c01961c9ee` | — | — | — |
| `firmware/dspf/dsp0.fw` | STBE | 8285664 | `ad33ddd0d859` | — | — | — |
| `firmware/dspf/dsp0_no_EC.fw` | STBE | 784160 | `666fa8e4da63` | — | — | — |
| `firmware/dspf/dsp1.fw` | STBE | 8285664 | `30448a432db8` | — | — | — |
| `firmware/dspf/dsp1_no_EC.fw` | STBE | 784160 | `c091a3517c7b` | — | — | — |
| `firmware/dspf/dsp2.fw` | STBE | 8285664 | `d4f0131b7f77` | — | — | — |
| `firmware/dspf/dsp2_no_EC.fw` | STBE | 784160 | `f20f72be6b3a` | — | — | — |
| `firmware/dspf/dsp3.fw` | STBE | 8285664 | `8998d79efd37` | — | — | — |
| `firmware/dspf/dsp3_no_EC.fw` | STBE | 784160 | `c900f4b75026` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp0.fw` | STBE | 36704 | `5f198e5ee3a4` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp1.fw` | STBE | 36704 | `c35b7d4ff8d0` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp2.fw` | STBE | 36704 | `df8723b9480a` | — | — | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp3.fw` | STBE | 36704 | `69c44023cdf6` | — | — | — |
| `model/ml/CarReID_E3_deploy_graph.json.eng.enc` | STBE | 1463616 | `da297be7427c` | — | — | — |
| `model/ml/hand_gesture_add_fist_0403_2.json.eng.enc` | STBE | 1115296 | `86001b2592f9` | — | — | — |
| `model/ml/handgesture_0515.json.eng.enc` | STBE | 1115296 | `6dee3bf38521` | — | — | — |
| `model/ml/handgesture_0520.json.eng.enc` | STBE | 1115296 | `0d4e32057edd` | — | — | — |
| `model/ml/net_aesthetic_e3_dsp_case0_graph.json.eng.enc` | STBE | 1946720 | `88b627cf6ade` | — | — | — |
| `model/ml/net_main_aesthetics_case0_graph.json.eng.enc` | STBE | 1574400 | `02e7f0c0b6ea` | — | — | — |
| `model/ml/net_pose2d3d_e3_mmx_case0_graph.json.eng.enc` | STBE | 108288 | `64a78a75a9a3` | — | — | — |
| `model/ml/net_pose2d_e3_mmx_case0_graph.json.eng.enc` | STBE | 4729120 | `46a15a33d576` | — | — | — |
| `model/ml/net_reid_acc_8_bits_case0_graph.json.eng.enc` | STBE | 1578432 | `0ffdaa434c66` | — | — | — |
| `model/ml/net_scene_classify_case0_graph.json.eng.enc` | STBE | 26023872 | `b5d8f21294aa` | — | — | — |
| `model/ml/net_track_search_mmx_case0_graph.json.eng.enc` | STBE | 2511360 | `0fb8166cae2f` | — | — | — |
| `model/ml/net_track_template_mmx_case0_graph.json.eng.enc` | STBE | 1590560 | `484794f0ca56` | — | — | — |
| `model/ml/net_vis_1664_512_acc_case0_graph.json.eng.enc` | STBE | 2648992 | `572c5c82cbd8` | — | — | — |
| `model/ml/net_vis_mask_gray_512_acc_case0_graph.json.eng.enc` | STBE | 4180544 | `88e1c9e9208d` | — | — | — |
| `model/ml/pose2d_rle_resexp10_0320_4.json.eng.enc` | STBE | 10139072 | `ae9e251530e8` | — | — | — |
| `model/ml/pose2d_rle_resexp10_0515.json.eng.enc` | STBE | 10079232 | `81e6bfe61ddc` | — | — | — |
| `model/ml/pose2d_to_3d_250223_1.json.eng.enc` | STBE | 9317568 | `aeeb8f429851` | — | — | — |
| `model/ml/re_fd.json.eng.enc` | STBE | 2259360 | `285d1c049a69` | — | — | — |
| `model/ml/release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng.enc` | STBE | 5597056 | `62dfb368ad32` | — | — | — |
| `model/ml/release_gfe_e3mmx_20240128.json.eng.enc` | STBE | 5585344 | `5bf71a1d2c5b` | — | — | — |
| `model/ml/release_gfe_e3mmx_20240318.json.eng.enc` | STBE | 5585088 | `24a680fc8bbe` | — | — | — |
| `model/ml/release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng.enc` | STBE | 224192 | `95510bc5d8e3` | — | — | — |
| `model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng.enc` | STBE | 679040 | `7f01edccce28` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240305_last.json.eng.enc` | STBE | 78496 | `4364dd03ebfd` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240305_nolast.json.eng.enc` | STBE | 210240 | `4f259e283563` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240621_last.json.eng.enc` | STBE | 79456 | `e10765969079` | — | — | — |
| `model/ml/release_lfe_e3mmx_20240621_nolast.json.eng.enc` | STBE | 219168 | `69b525862ebb` | — | — | — |
| `model/ml/rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng.enc` | STBE | 4720384 | `d92c95fe84c4` | — | — | — |
| `model/ml/yolov8_head_det_acc_little.json.eng.enc` | STBE | 6353152 | `2887955d2adf` | — | — | — |
| `model/nnf/model/cnn_depth_big_acc_640X448.json.eng.enc` | STBE | 2539936 | `2742f9f4db8b` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448.json.eng) | `23c863c139e3` |
| `model/nnf/model/cnn_depth_big_acc_640X448_night.json.eng.enc` | STBE | 2448608 | `2be12266ea9c` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448_night.json.eng) | `717148e2e4e0` |
| `model/nnf/model/cnn_depth_big_acc_640X640.json.eng.enc` | STBE | 2675072 | `f87cf5d74c3c` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640.json.eng) | `807553f93071` |
| `model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | STBE | 2586464 | `9a5af2fe7c0a` | [0200](0200-images.md) | [`cnn_depth_big_acc_640X640_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640_night.json.eng) | `217c9ed770a7` |
| `model/nnf/model/cnn_depth_big_acc_large_model_640X448_night.json.eng.enc` | STBE | 8473120 | `78f604234b45` | [0200](0200-images.md) | [`cnn_depth_big_acc_large_model_640X448_night.json.eng`](../../../../firmware/0700/ml/cnn_depth_big_acc_large_model_640X448_night.json.eng) | `63d2ae6f47a1` |
| `model/nnf/model/down_hand_center_detect_320x320.json.eng.enc` | STBE | 1199296 | `f43579caf4f4` | [0200](0200-images.md) | [`down_hand_center_detect_320x320.json.eng`](../../../../firmware/0700/ml/down_hand_center_detect_320x320.json.eng) | `9126e5e47293` |
| `model/nnf/model/down_hand_classify_120x120.json.eng.enc` | STBE | 185376 | `cf95ce04205c` | [0200](0200-images.md) | [`down_hand_classify_120x120.json.eng`](../../../../firmware/0700/ml/down_hand_classify_120x120.json.eng) | `cb27f54716c7` |
| `model/nnf/model/marker_qat_down.json.eng.enc` | STBE | 355136 | `0ce6c5ce79c2` | [0200](0200-images.md) | [`marker_qat_down.json.eng`](../../../../firmware/0700/ml/marker_qat_down.json.eng) | `664fcddeb897` |
| `model/nnf/model/net_shadow_down_day_e3.json.eng.enc` | STBE | 1723616 | `743373099224` | [0200](0200-images.md) | [`net_shadow_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_shadow_down_day_e3.json.eng) | `cef63aa3ecfa` |
| `model/nnf/model/net_skywater_down_day_e3.json.eng.enc` | STBE | 1842592 | `56b3b9a32b52` | [0200](0200-images.md) | [`net_skywater_down_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_down_day_e3.json.eng) | `60a3c97f5cfb` |
| `model/nnf/model/net_skywater_down_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1045600 | `bb52a3a35921` | [0200](0200-images.md) | [`net_skywater_down_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_down_qat_e3_acc_case0_graph.json.eng) | `31c7502b86af` |
| `model/nnf/model/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1226592 | `67d61d16a7eb` | [0200](0200-images.md) | [`net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng) | `3dc13af1806b` |
| `model/nnf/model/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1229088 | `b17b57a03911` | [0200](0200-images.md) | [`net_skywater_fblr_qat_e3_acc_case0_graph.json.eng`](../../../../firmware/0700/ml/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng) | `cf0ec1d3148f` |
| `model/nnf/model/net_skywater_main_camera_day_e3.json.eng.enc` | STBE | 1748352 | `8cdea3e3cfbb` | [0200](0200-images.md) | [`net_skywater_main_camera_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_main_camera_day_e3.json.eng) | `c1226af6f672` |
| `model/nnf/model/net_skywater_up_day_e3.json.eng.enc` | STBE | 1842560 | `88223f0792d4` | [0200](0200-images.md) | [`net_skywater_up_day_e3.json.eng`](../../../../firmware/0700/ml/net_skywater_up_day_e3.json.eng) | `b2d4f7a41d5b` |
| `model/nnf/model/nnpfr_4032_2268.json.eng.enc` | STBE | 11081504 | `bacdcfa59ce5` | [0200](0200-images.md) | [`nnpfr_4032_2268.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_2268.json.eng) | `99d6a25f1742` |
| `model/nnf/model/nnpfr_4032_3024.json.eng.enc` | STBE | 14976128 | `50c17a62a4d7` | [0200](0200-images.md) | [`nnpfr_4032_3024.json.eng`](../../../../firmware/0700/ml/nnpfr_4032_3024.json.eng) | `1406f477b949` |
| `model/nnf/model/nnpfr_4096_2304.json.eng.enc` | STBE | 9876224 | `f33244bc1774` | [0200](0200-images.md) | [`nnpfr_4096_2304.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_2304.json.eng) | `132b25ba983a` |
| `model/nnf/model/nnpfr_4096_3072.json.eng.enc` | STBE | 13151296 | `1e756998e4d4` | [0200](0200-images.md) | [`nnpfr_4096_3072.json.eng`](../../../../firmware/0700/ml/nnpfr_4096_3072.json.eng) | `f67f7767aa27` |
| `model/nnf/model/parsing.json.eng.enc` | STBE | 950944 | `6320666475a8` | [0200](0200-images.md) | [`parsing.json.eng`](../../../../firmware/0700/ml/parsing.json.eng) | `27055f8b8b0e` |
| `modem_firmware/sparrow2/ap.img` | TBIE | 362176 | `acef327196f7` | — | — | — |
| `modem_firmware/sparrow2/bootarea.img` | TBIE | 131072 | `cf36968845c5` | — | — | — |
| `modem_firmware/sparrow2/cp.img` | TBIE | 516192 | `9cfb9fa705b1` | — | — | — |
| `modem_firmware/sparrow2/dsp.img` | TBIE | 256160 | `69fefd6dc81f` | — | — | — |
| `modem_firmware/sparrow2/l1c.img` | TBIE | 647072 | `7b2309c26607` | — | — | — |
| `modem_firmware/sparrow2/scp.img` | TBIE | 46816 | `76648930f6fe` | — | — | — |
| `ta/09db16c0-873b-4fed-b87ea5d2b86293a2.ta` | STBE | 211584 | `2a83b6cfa024` | [0600](0600-images.md) | `fwverify_0600_plain.elf` | `57cd06a7372f` |
| `ta/789463d1-d97d-4e90-a2f6039376e92644.ta` | STBE | 356256 | `f8ac60a54c23` | — | — | — |
| `ta/ad09a153-f7b6-4dea-8d3034d070d0dc73.ta` | STBE | 129344 | `864527bf42b1` | [0200](0200-images.md) | `adsb_ta_plain.elf` | `1372d0aad798` |
| `ta/e91c9402-64a0-470f-88e7bf5d3c606b6a.ta` | STBE | 288480 | `a5b5eb5e2fe5` | [0600](0600-images.md) | `amt_0600_plain.elf` | `f84832969286` |

---

[Оглавление](../README.md) · [Сводка по образам](../versions.md) · [Проверка](../evidence.md)
