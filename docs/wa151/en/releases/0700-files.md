# DJI Lito X1 · 01.00.0700 · Programs and settings

> [0700 checkout](../../../../README.md) · [Extraction](../../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[All releases](../versions.md) · [Release](0700.md) · [Images](0700-images.md) · **Programs and settings** · [Image tree](../firmware/0700-tree.md)

[0200](0200-files.md) · [0300](0300-files.md) · [0400](0400-files.md) · [0500](0500-files.md) · [0600](0600-files.md) · **0700**

These tables cover 57 selected paths from the [function index](../firmware/files.md). They show byte counts and the first 12 SHA-256 digits. Status uses the full digest against the `0200` baseline. Presence alone cannot establish that a service ran.

## Startup and updates

| File | Bytes | SHA-256… | vs 0200 | Role |
| --- | --- | --- | --- | --- |
| `/system/build.prop` | 1881 | `8aa7bfe8a7e2` | changed | Android build properties |
| `/system/etc/init/init.eagle3.rc` | 1296 | `a3f39d408530` | same | Platform setup and start conditions |
| `/system/etc/init/plt_upgrade.rc` | 252 | `8d43231d1374` | same | Connects the executable to upgrade.json |
| `/system/bin/plt_upgrade` | 29832 | `f550de0d9f11` | same | Update coordinator |
| `/system/etc/upgrade.json` | 18270 | `f2b1b27178cc` | same | Modules, communication and dependencies |
| `/system/lib64/libupgrade_product.so` | 140464 | `222fabc12d26` | same | Product-specific update logic |
| `/system/lib64/libupgrade_module_mngr.so` | 28336 | `29a7527d05f4` | changed | Update module management |
| `/system/lib64/libeagle_md_up.so` | 24984 | `ad705022e7b3` | changed | E3 handler in manifest |
| `/system/lib64/libstandard_md_up.so` | 23792 | `24373a99e8f6` | changed | Battery, ESC0 and GNSS handler |
| `/system/bin/plt_fw_verify` | 7584 | `17fb40ca97f3` | same | Firmware verification interface |
| `/system/lib64/libteec.so` | 11952 | `c2dd9f2ec9fc` | same | TEE client library |
| `/vendor/etc/fstab.eagle3` | 1572 | `f381e5648219` | same | Data and storage mounts |

## Camera and video

| File | Bytes | SHA-256… | vs 0200 | Role |
| --- | --- | --- | --- | --- |
| `/system/etc/init/dcam_camera3.rc` | 532 | `4c79e9b6b1e1` | same | Camera start condition |
| `/system/bin/start_dcam_camera.sh` | 2938 | `9ef9a42137ca` | same | Selects camera process path and options |
| `/system/bin/dcam_camera3` | 170800 | `0671c9d3dba7` | changed | Camera service |
| `/system/etc/dcam_camera.conf` | 2146 | `2955bd151deb` | same | Camera configuration |
| `/system/etc/dcam_camera_codec_bps.conf` | 4726 | `5ebf5b2606dc` | same | Bitrate settings |
| `/system/lib64/libdcam_iq_module.so` | 1102424 | `8af6423b3389` | same | Image quality processing |
| `/system/lib64/libdcam_cs_storage_mgr.so` | 220992 | `9f0162e4130f` | same | Camera storage management |
| `/system/lib64/libdcam_liveview_transmit_ctrl.so` | 161184 | `b27350e99a3c` | same | Live view transmission control |
| `/system/bin/plt_media_server` | 190456 | `5b5ba152c415` | changed | Media service |
| `/system/etc/media_server_liveview_pipe.json` | 1974 | `a20455f2bcf4` | same | Links between live view pipeline nodes |
| `/system/etc/recorder_cfg.json` | 853 | `687977f33256` | same | Recorder settings |

## Perception and models

| File | Bytes | SHA-256… | vs 0200 | Role |
| --- | --- | --- | --- | --- |
| `/system/bin/perception` | 78016664 | `0b4c42ecd280` | changed | Sensor processing, mapping and planning |
| `/system/etc/perception/json/abstract_devices_param.json` | 1925 | `145f7ce29b97` | same | Device abstraction parameters |
| `/system/etc/perception/json/cnn_app_depth.json` | 12840 | `99f34243370e` | same | Depth estimation configuration |
| `/system/etc/perception/json/depth_fusion.json` | 23852 | `04754dade844` | same | Depth fusion |
| `/system/etc/perception/json/calibration_img_pipeline.json` | 13688 | `511e6e94fe38` | same | Image calibration pipeline |
| `/system/etc/perception/json/dspf_param_config.json` | 185 | `6e9aa97b24f5` | same | DSP interface parameters |
| `/system/lib64/libvision_klt.so` | 68168 | `adf4e786f2cf` | same | Image feature tracking |
| `/system/lib64/libvision_rectify.so` | 68208 | `73ef4d4806b3` | same | Image rectification |
| `/system/lib64/libvision_mapping.so` | 68344 | `f826a7e40777` | same | Mapping |
| `/system/lib64/libvision_cnn.so` | 18272 | `abd6a637df08` | same | CNN support |
| `/system/bin/dspf` | 218496 | `28180ce98a68` | same | DSP subsystem service |
| `/vendor/etc/ml/app_cfg.json.eng.enc` | 3488 | `a6d2bcb7ab88` | changed | ML application settings |
| `/vendor/etc/ml/dynamic_roi.json.eng.enc` | 1088 | `632ef9296fd9` | changed | Dynamic region of interest |
| `/vendor/model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | 2586464 | `8e2c19d2ee90` | changed | Night depth model variant by name |

## Connectivity and routing

| File | Bytes | SHA-256… | vs 0200 | Role |
| --- | --- | --- | --- | --- |
| `/system/etc/plt.json` | 65733 | `31d5f259c05c` | changed | Platform settings, modem loading and log quotas |
| `/system/etc/router.json` | 17051 | `d7189cb7fd25` | same | Channels and routes between logical nodes |
| `/system/lib64/libduml_frwk.so` | 2928200 | `4129f91e72c2` | changed | DUML messaging framework |
| `/system/bin/service_wlm` | 2222664 | `1e0cea2ca192` | changed | Wireless link management |
| `/system/lib64/libwlm_liveview.so` | 51096 | `67199737e443` | same | WLM live video |
| `/system/etc/wlm_cfg.json` | 55782 | `8b0f61b062ae` | same | Link manager settings |
| `/system/bin/service_sdrs_agent` | 402240 | `1e2bcc2a1fca` | changed | SDR integration |
| `/system/etc/s2_fastboot.json` | 1233 | `820f337dc9ec` | same | Modem image to target mapping |
| `/system/bin/conn_network` | 1052424 | `42c16010f868` | changed | Network connection management |
| `/system/etc/wms.json` | 2556 | `984f8d0e91b0` | changed | Wi-Fi and Bluetooth configuration |
| `/vendor/firmware/fmacfw_8800D80_pcie.bin` | 316076 | `3c7c17199f2f` | same | Wi-Fi firmware |
| `/vendor/firmware/aicbt.conf` | 390 | `cf22ae283086` | same | Bluetooth configuration |

## State, diagnostics and geodata

| File | Bytes | SHA-256… | vs 0200 | Role |
| --- | --- | --- | --- | --- |
| `/system/bin/plt_config_store` | 322768 | `1c5ff5b6a130` | same | Configuration storage service |
| `/system/bin/plt_blackbox` | 905104 | `91e552fc252d` | changed | Diagnostic collection service |
| `/system/etc/blackbox.json` | 6239 | `ebabd0a8a5f4` | same | Logging configuration |
| `/system/etc/plt_blackbox_cfg.json` | 4257 | `62dc3e6396e1` | same | Blackbox module configuration |
| `/system/lib64/liblog_util.so` | 64368 | `b70ea596070a` | same | Log processing |
| `/vendor/nfz/country_boundary.bin` | 35489262 | `740ae3fa10d2` | added | Country boundary data by name |
| `/vendor/nfz/nfz.bin` | 16802734 | `fe3e92b32ca7` | changed | Bundled zone database |
| `/system/lib64/libnfz_util_ca.so` | 8248 | `6b9747a41577` | same | NFZ trusted application client |

## Copies in SquashFS

| Program | system · SHA-256… | SquashFS · SHA-256… | Result |
| --- | --- | --- | --- |
| dcam_camera3 | `0671c9d3dba7` | `0671c9d3dba7` | same |
| perception | `0b4c42ecd280` | `0b4c42ecd280` | same |
| service_wlm | `1e0cea2ca192` | `1e0cea2ca192` | same |

---

[Contents](../README.md) · [Image coverage](../versions.md) · [Verification](../evidence.md)
