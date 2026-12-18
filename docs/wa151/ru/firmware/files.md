# Службы и файлы по функциям

> [В репозитории есть образы 0700](../../../../README.md) · [Распаковка](../../../../UNPACK-RU.md). Остальные пути относятся к исходному исследованию.

[Оглавление](../README.md) · [English](../../en/firmware/files.md) · 2026-12-18

## Какие файлы менялись с 0200 по 0700

За основу взяты `system` и `vendor` основного слота [0200](../releases/0200.md). В них есть 56 из 57 выбранных путей. Для каждого выпуска сравниваются полные SHA-256 файлов с `0200`. В отдельном столбце отмечен путь, впервые появившийся в `0600`.

| Выпуск | Совпало | Изменено | Добавлено | `perception`, байт | `conn_network`, байт |
| --- | --- | --- | --- | --- | --- |
| [0200](../releases/0200-files.md) | 56 | 0 | 0 | 76109192 | 1015496 |
| [0300](../releases/0300-files.md) | 45 | 11 | 0 | 76112616 | 1015496 |
| [0400](../releases/0400-files.md) | 40 | 16 | 0 | 77734696 | 1038880 |
| [0500](../releases/0500-files.md) | 39 | 17 | 0 | 77734696 | 1047136 |
| [0600](../releases/0600-files.md) | 39 | 17 | 1 | 77775752 | 1050888 |
| [0700](../releases/0700-files.md) | 38 | 18 | 1 | 78016664 | 1052424 |

- **Обновление.** Хеши `plt_upgrade`, `upgrade.json` и `plt_fw_verify` одинаковы во всех шести выпусках. У `libupgrade_module_mngr.so`, `libeagle_md_up.so` и `libstandard_md_up.so` содержимое изменилось между `0300` и `0400` при прежних размерах. В `0400–0700` их хеши больше не менялись.
- **Обработка данных.** У `perception` один и тот же хеш в `0400` и `0500`. У `dcam_camera3` шесть разных хешей при неизменном размере 170800 байт. Профили `media_server_liveview_pipe.json`, `cnn_app_depth.json` и `depth_fusion.json` совпадают во всех выпусках.
- **Геоданные.** Единственный отсутствующий путь в `0200–0500` — `/vendor/nfz/country_boundary.bin`. В 0600 и `0700` файл совпадает по SHA-256.

Дальше приведены пути и размеры для `0200`. Имя файла ведёт к локальной копии. Назначение определено по правилам init, JSON, строкам и именам библиотек. Наличие файла не доказывает запуск службы.

## Предпросмотр с камеры

`dcam_camera3.rc` вызывает `start_dcam_camera.sh`. Скрипт запускает `dcam_camera3` с учётом префикса SquashFS. Профиль `media_server_liveview_pipe.json` описывает отдельный граф доставки видеокадра из трёх узлов.

```text
0  OMX.plt.video_reader.dcfb.mdc    YUV420SP10  1920×1080  60 fps
   ↓
1  OMX.plt.iv_processor.frog.mctf   YUV420SP10  1920×1080  30 fps (port 1)
   ↓
2  OMX.plt.iv_renderer.yuv.wl_encode → media_server_wl_cfg_sdr.json
```

Рёбра `0:0 → 1:0` и `1:1 → 2:0` заданы явно. У последнего узла есть ссылка на профиль SDR. Это одна конфигурация. Она не определяет предельную частоту записи камеры или всех вариантов трансляции.

**Локальные данные**<br>
`media_server_liveview_pipe.json` · `media_server_wl_cfg_sdr.json`

## Оценка глубины

В `cnn_app_depth.json` служба `20` связывает `day_oa` и `night_oa` с профилями `640X448`. Логические имена оканчиваются на `.json`. В `vendor/model/nnf/model/` этим именам соответствуют контейнеры с суффиксом `.eng.enc` размером 2 539 936 и 2 448 608 байт. Это сопоставление по именам, фактический выбор профиля в полёте не наблюдался.

`depth_fusion.json` задаёт три задачи для нижнего, верхнего обзора и основной камеры. В `common_depth_option` записаны `enable_nn_depth=0` и `enable_sgbm_disparity=1`. При этом в `vp_dsp_func_route_table.json` перечислены обработчики `sgbm_scheduler`, `depth_map` и `feature_match_hamming`. Файлы показывают, почему наличие нейросети ещё не доказывает её применение во всех ветках обработки.

**Локальные данные**<br>
`cnn_app_depth.json` · `depth_fusion.json` · `vp_dsp_func_route_table.json`

## Запуск и обновление

| Файл | Байт | Назначение |
| --- | --- | --- |
| `/system/build.prop` | 1881 | Сведения о сборке Android |
| `/system/etc/init/init.eagle3.rc` | 1296 | Инициализация платформы и условия запуска |
| `/system/etc/init/plt_upgrade.rc` | 252 | Связывает исполняемый файл с upgrade.json |
| `/system/bin/plt_upgrade` | 29832 | Координирует обновление |
| `/system/etc/upgrade.json` | 18270 | Описание модулей, связи и зависимостей |
| `/system/lib64/libupgrade_product.so` | 140464 | Продуктовая логика обновления |
| `/system/lib64/libupgrade_module_mngr.so` | 28336 | Учёт модулей обновления |
| `/system/lib64/libeagle_md_up.so` | 24984 | Обработчик E3 в манифесте |
| `/system/lib64/libstandard_md_up.so` | 23792 | Обработчик Battery, ESC0, GNSS |
| `/system/bin/plt_fw_verify` | 7584 | Интерфейс проверки прошивки |
| `/system/lib64/libteec.so` | 11952 | Библиотека клиента TEE |
| `/vendor/etc/fstab.eagle3` | 1572 | Монтирование данных и накопителей |

## Камера и видеопоток

| Файл | Байт | Назначение |
| --- | --- | --- |
| `/system/etc/init/dcam_camera3.rc` | 532 | Условие запуска камеры |
| `/system/bin/start_dcam_camera.sh` | 2938 | Выбирает путь и параметры процесса камеры |
| `/system/bin/dcam_camera3` | 170800 | Служба камеры |
| `/system/etc/dcam_camera.conf` | 2146 | Настройки камеры |
| `/system/etc/dcam_camera_codec_bps.conf` | 4726 | Параметры битрейта |
| `/system/lib64/libdcam_iq_module.so` | 1102424 | Обработка качества изображения |
| `/system/lib64/libdcam_cs_storage_mgr.so` | 220992 | Управление хранилищем камеры |
| `/system/lib64/libdcam_liveview_transmit_ctrl.so` | 161184 | Управление передачей предпросмотра |
| `/system/bin/plt_media_server` | 190144 | Медиаслужба |
| `/system/etc/media_server_liveview_pipe.json` | 1974 | Связи узлов передачи предпросмотра |
| `/system/etc/recorder_cfg.json` | 853 | Настройки записи |

## Восприятие и модели

| Файл | Байт | Назначение |
| --- | --- | --- |
| `/system/bin/perception` | 76109192 | Обработка сенсоров, построение карты, планирование |
| `/system/etc/perception/json/abstract_devices_param.json` | 1925 | Параметры абстракции устройств |
| `/system/etc/perception/json/cnn_app_depth.json` | 12840 | Конфигурация оценки глубины |
| `/system/etc/perception/json/depth_fusion.json` | 23852 | Объединение оценок глубины |
| `/system/etc/perception/json/calibration_img_pipeline.json` | 13688 | Конфигурация калибровки изображений |
| `/system/etc/perception/json/dspf_param_config.json` | 185 | Параметры взаимодействия с DSP |
| `/system/lib64/libvision_klt.so` | 68168 | Сопровождение особенностей изображения |
| `/system/lib64/libvision_rectify.so` | 68208 | Геометрическое выравнивание изображений |
| `/system/lib64/libvision_mapping.so` | 68344 | Построение карты |
| `/system/lib64/libvision_cnn.so` | 18272 | Поддержка свёрточных сетей |
| `/system/bin/dspf` | 218496 | Служба подсистемы DSP |
| `/vendor/etc/ml/app_cfg.json.eng.enc` | 3488 | Конфигурация приложений ML |
| `/vendor/etc/ml/dynamic_roi.json.eng.enc` | 1088 | Динамическая область интереса |
| `/vendor/model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | 2586464 | Ночной вариант модели глубины по имени |

## Связь и маршрутизация

| Файл | Байт | Назначение |
| --- | --- | --- |
| `/system/etc/plt.json` | 64581 | Общие настройки платформы, загрузка модема и квоты журналов |
| `/system/etc/router.json` | 17051 | Каналы и маршруты между логическими узлами |
| `/system/lib64/libduml_frwk.so` | 2927672 | Библиотека обмена сообщениями DUML |
| `/system/bin/service_wlm` | 2222216 | Управление каналами связи |
| `/system/lib64/libwlm_liveview.so` | 51096 | Передача предпросмотра через WLM |
| `/system/etc/wlm_cfg.json` | 55782 | Параметры менеджера связи |
| `/system/bin/service_sdrs_agent` | 402256 | Взаимодействие с SDR |
| `/system/etc/s2_fastboot.json` | 1233 | Сопоставление образов модема и целей |
| `/system/bin/conn_network` | 1015496 | Управление сетевыми соединениями |
| `/system/etc/wms.json` | 1714 | Настройки Wi-Fi и Bluetooth |
| `/vendor/firmware/fmacfw_8800D80_pcie.bin` | 316076 | Микропрограмма Wi-Fi |
| `/vendor/firmware/aicbt.conf` | 390 | Настройки Bluetooth |

## Состояние, диагностика и геоданные

| Файл | Байт | Назначение |
| --- | --- | --- |
| `/system/bin/plt_config_store` | 322768 | Служба хранения параметров |
| `/system/bin/plt_blackbox` | 904184 | Служба сбора диагностики |
| `/system/etc/blackbox.json` | 6239 | Конфигурация журналов |
| `/system/etc/plt_blackbox_cfg.json` | 4257 | Параметры модулей blackbox |
| `/system/lib64/liblog_util.so` | 64368 | Работа с журналами |
| [`/vendor/nfz/country_boundary.bin`](../releases/0600-files.md) | — | Данные границ стран по имени |
| `/vendor/nfz/nfz.bin` | 16802734 | Поставляемая база зон |
| `/system/lib64/libnfz_util_ca.so` | 8248 | Клиент доверенного приложения NFZ |

## Две копии трёх программ

В каждом из шести выпусков копии трёх программ в `system/bin/` и `squashfs/system/bin/` попарно совпадают по SHA-256. В таблице приведены хеши `0200`. Скрипт запуска камеры учитывает `SQUASHFS_PATH_PREFIX`. По числу копий нельзя судить о числе процессов.

| SquashFS | SHA-256 |
| --- | --- |
| `dcam_camera3` | `1b12293cbbd4b3e8449e0703e8b7afdfa84951dafe36ecf4b54d6b9d216ddd1e` |
| `perception` | `3ee7f0c440636749ba90832cc8a2542a6b46995172898e1a559cb705f45e8a99` |
| `service_wlm` | `3f2fa0ae07e563ed5c83e102624b417379a346e24b9669c4542ffd72109d7e08` |

**Локальные данные**<br>
`squashfs.conf` · `plt_squashfs.sh` · `lib64`

---

[Разделы и точки монтирования](storage.md) · [Sparrow2, Wi-Fi и Bluetooth](radio.md)
