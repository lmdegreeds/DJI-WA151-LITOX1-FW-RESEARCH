# DJI Lito X1 · 01.00.0400 · Программы и настройки

> [В репозитории есть образы 0700](../../../../README.md) · [Распаковка](../../../../UNPACK-RU.md). Остальные пути относятся к исходному исследованию.

[Все версии](../versions.md) · [Релиз](0400.md) · [Образы](0400-images.md) · **Программы и настройки** · [Дерево образов](../firmware/0400-tree.md) · [English](../../en/releases/0400-files.md)

[0200](0200-files.md) · [0300](0300-files.md) · **0400** · [0500](0500-files.md) · [0600](0600-files.md) · [0700](0700-files.md)

Таблицы охватывают 57 выбранных путей из [указателя функций](../firmware/files.md). Ниже приведены размеры и первые 12 знаков SHA-256. Статус рассчитан по полному хешу относительно `0200`. Наличие файла само по себе не подтверждает запуск службы.

## Запуск и обновление

| Файл | Байт | SHA-256… | К 0200 | Назначение |
| --- | --- | --- | --- | --- |
| `/system/build.prop` | 1881 | `f66f5d4c64b6` | изменён | Сведения о сборке Android |
| `/system/etc/init/init.eagle3.rc` | 1296 | `a3f39d408530` | совпадает | Инициализация платформы и условия запуска |
| `/system/etc/init/plt_upgrade.rc` | 252 | `8d43231d1374` | совпадает | Связывает исполняемый файл с upgrade.json |
| `/system/bin/plt_upgrade` | 29832 | `f550de0d9f11` | совпадает | Координирует обновление |
| `/system/etc/upgrade.json` | 18270 | `f2b1b27178cc` | совпадает | Описание модулей, связи и зависимостей |
| `/system/lib64/libupgrade_product.so` | 140464 | `222fabc12d26` | совпадает | Продуктовая логика обновления |
| `/system/lib64/libupgrade_module_mngr.so` | 28336 | `29a7527d05f4` | изменён | Учёт модулей обновления |
| `/system/lib64/libeagle_md_up.so` | 24984 | `ad705022e7b3` | изменён | Обработчик E3 в манифесте |
| `/system/lib64/libstandard_md_up.so` | 23792 | `24373a99e8f6` | изменён | Обработчик Battery, ESC0, GNSS |
| `/system/bin/plt_fw_verify` | 7584 | `17fb40ca97f3` | совпадает | Интерфейс проверки прошивки |
| `/system/lib64/libteec.so` | 11952 | `c2dd9f2ec9fc` | совпадает | Библиотека клиента TEE |
| `/vendor/etc/fstab.eagle3` | 1572 | `f381e5648219` | совпадает | Монтирование данных и накопителей |

## Камера и видеопоток

| Файл | Байт | SHA-256… | К 0200 | Назначение |
| --- | --- | --- | --- | --- |
| `/system/etc/init/dcam_camera3.rc` | 532 | `4c79e9b6b1e1` | совпадает | Условие запуска камеры |
| `/system/bin/start_dcam_camera.sh` | 2938 | `9ef9a42137ca` | совпадает | Выбирает путь и параметры процесса камеры |
| `/system/bin/dcam_camera3` | 170800 | `cdfda9873bae` | изменён | Служба камеры |
| `/system/etc/dcam_camera.conf` | 2146 | `2955bd151deb` | совпадает | Настройки камеры |
| `/system/etc/dcam_camera_codec_bps.conf` | 4726 | `5ebf5b2606dc` | совпадает | Параметры битрейта |
| `/system/lib64/libdcam_iq_module.so` | 1102424 | `8af6423b3389` | совпадает | Обработка качества изображения |
| `/system/lib64/libdcam_cs_storage_mgr.so` | 220992 | `9f0162e4130f` | совпадает | Управление хранилищем камеры |
| `/system/lib64/libdcam_liveview_transmit_ctrl.so` | 161184 | `b27350e99a3c` | совпадает | Управление передачей предпросмотра |
| `/system/bin/plt_media_server` | 190144 | `99df90e9edfe` | совпадает | Медиаслужба |
| `/system/etc/media_server_liveview_pipe.json` | 1974 | `a20455f2bcf4` | совпадает | Связи узлов передачи предпросмотра |
| `/system/etc/recorder_cfg.json` | 853 | `687977f33256` | совпадает | Настройки записи |

## Восприятие и модели

| Файл | Байт | SHA-256… | К 0200 | Назначение |
| --- | --- | --- | --- | --- |
| `/system/bin/perception` | 77734696 | `40cfce90e010` | изменён | Обработка сенсоров, построение карты, планирование |
| `/system/etc/perception/json/abstract_devices_param.json` | 1925 | `145f7ce29b97` | совпадает | Параметры абстракции устройств |
| `/system/etc/perception/json/cnn_app_depth.json` | 12840 | `99f34243370e` | совпадает | Конфигурация оценки глубины |
| `/system/etc/perception/json/depth_fusion.json` | 23852 | `04754dade844` | совпадает | Объединение оценок глубины |
| `/system/etc/perception/json/calibration_img_pipeline.json` | 13688 | `511e6e94fe38` | совпадает | Конфигурация калибровки изображений |
| `/system/etc/perception/json/dspf_param_config.json` | 185 | `6e9aa97b24f5` | совпадает | Параметры взаимодействия с DSP |
| `/system/lib64/libvision_klt.so` | 68168 | `adf4e786f2cf` | совпадает | Сопровождение особенностей изображения |
| `/system/lib64/libvision_rectify.so` | 68208 | `73ef4d4806b3` | совпадает | Геометрическое выравнивание изображений |
| `/system/lib64/libvision_mapping.so` | 68344 | `f826a7e40777` | совпадает | Построение карты |
| `/system/lib64/libvision_cnn.so` | 18272 | `abd6a637df08` | совпадает | Поддержка свёрточных сетей |
| `/system/bin/dspf` | 218496 | `28180ce98a68` | совпадает | Служба подсистемы DSP |
| `/vendor/etc/ml/app_cfg.json.eng.enc` | 3488 | `d4be200206f2` | изменён | Конфигурация приложений ML |
| `/vendor/etc/ml/dynamic_roi.json.eng.enc` | 1088 | `ed950fb94a6e` | изменён | Динамическая область интереса |
| `/vendor/model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | 2586464 | `9a5af2fe7c0a` | изменён | Ночной вариант модели глубины по имени |

## Связь и маршрутизация

| Файл | Байт | SHA-256… | К 0200 | Назначение |
| --- | --- | --- | --- | --- |
| `/system/etc/plt.json` | 64753 | `0e283f230233` | изменён | Общие настройки платформы, загрузка модема и квоты журналов |
| `/system/etc/router.json` | 17051 | `d7189cb7fd25` | совпадает | Каналы и маршруты между логическими узлами |
| `/system/lib64/libduml_frwk.so` | 2928200 | `5dee2d299471` | изменён | Библиотека обмена сообщениями DUML |
| `/system/bin/service_wlm` | 2222656 | `fe2580c85164` | изменён | Управление каналами связи |
| `/system/lib64/libwlm_liveview.so` | 51096 | `67199737e443` | совпадает | Передача предпросмотра через WLM |
| `/system/etc/wlm_cfg.json` | 55782 | `8b0f61b062ae` | совпадает | Параметры менеджера связи |
| `/system/bin/service_sdrs_agent` | 402256 | `d4ab1e18ade4` | изменён | Взаимодействие с SDR |
| `/system/etc/s2_fastboot.json` | 1233 | `820f337dc9ec` | совпадает | Сопоставление образов модема и целей |
| `/system/bin/conn_network` | 1038880 | `f5d2975f5c9a` | изменён | Управление сетевыми соединениями |
| `/system/etc/wms.json` | 1714 | `1da4f0b0061b` | совпадает | Настройки Wi-Fi и Bluetooth |
| `/vendor/firmware/fmacfw_8800D80_pcie.bin` | 316076 | `3c7c17199f2f` | совпадает | Микропрограмма Wi-Fi |
| `/vendor/firmware/aicbt.conf` | 390 | `cf22ae283086` | совпадает | Настройки Bluetooth |

## Состояние, диагностика и геоданные

| Файл | Байт | SHA-256… | К 0200 | Назначение |
| --- | --- | --- | --- | --- |
| `/system/bin/plt_config_store` | 322768 | `1c5ff5b6a130` | совпадает | Служба хранения параметров |
| `/system/bin/plt_blackbox` | 905104 | `341530a65567` | изменён | Служба сбора диагностики |
| `/system/etc/blackbox.json` | 6239 | `ebabd0a8a5f4` | совпадает | Конфигурация журналов |
| `/system/etc/plt_blackbox_cfg.json` | 4257 | `62dc3e6396e1` | совпадает | Параметры модулей blackbox |
| `/system/lib64/liblog_util.so` | 64368 | `b70ea596070a` | совпадает | Работа с журналами |
| `/vendor/nfz/country_boundary.bin` | — | — | нет файла | Данные границ стран по имени |
| `/vendor/nfz/nfz.bin` | 16802734 | `9393ad11f90e` | изменён | Поставляемая база зон |
| `/system/lib64/libnfz_util_ca.so` | 8248 | `6b9747a41577` | совпадает | Клиент доверенного приложения NFZ |

## Копии программ в SquashFS

| Программа | system · SHA-256… | SquashFS · SHA-256… | Результат |
| --- | --- | --- | --- |
| dcam_camera3 | `cdfda9873bae` | `cdfda9873bae` | совпадает |
| perception | `40cfce90e010` | `40cfce90e010` | совпадает |
| service_wlm | `fe2580c85164` | `fe2580c85164` | совпадает |

---

[Оглавление](../README.md) · [Сводка по образам](../versions.md) · [Проверка](../evidence.md)
