# Services and files by function

> [0700 checkout](../../../../README.md) · [Extraction](../../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[Contents](../README.md) · 2026-12-18

## File changes from 0200 to 0700

The baseline uses `system` and `vendor` from the main slot of [0200](../releases/0200.md). It contains 56 of the 57 selected paths. Full file SHA-256 digests are compared with `0200`. The additional path first seen in `0600` is counted separately.

| Release | Same | Changed | Added | `perception` bytes | `conn_network` bytes |
| --- | --- | --- | --- | --- | --- |
| [0200](../releases/0200-files.md) | 56 | 0 | 0 | 76109192 | 1015496 |
| [0300](../releases/0300-files.md) | 45 | 11 | 0 | 76112616 | 1015496 |
| [0400](../releases/0400-files.md) | 40 | 16 | 0 | 77734696 | 1038880 |
| [0500](../releases/0500-files.md) | 39 | 17 | 0 | 77734696 | 1047136 |
| [0600](../releases/0600-files.md) | 39 | 17 | 1 | 77775752 | 1050888 |
| [0700](../releases/0700-files.md) | 38 | 18 | 1 | 78016664 | 1052424 |

- **Updates.** The digests of `plt_upgrade`, `upgrade.json` and `plt_fw_verify` match across all six releases. The contents of `libupgrade_module_mngr.so`, `libeagle_md_up.so` and `libstandard_md_up.so` changed between `0300` and `0400` at constant file sizes. Their digests then stayed constant through `0700`.
- **Processing.** The `perception` digest is identical in `0400` and `0500`. The six copies of `dcam_camera3` have distinct digests despite a constant size of 170800 bytes. The `media_server_liveview_pipe.json`, `cnn_app_depth.json` and `depth_fusion.json` profiles match across all releases.
- **Geodata.** The only missing path in `0200–0500` is `/vendor/nfz/country_boundary.bin`. Its SHA-256 digest matches in 0600 and `0700`.

The following sections use `0200` paths and sizes. Each filename links to the local copy. Roles describe subsystems based on init rules, JSON, strings and library names. File presence cannot establish that a service is running.

## Camera preview

`dcam_camera3.rc` invokes `start_dcam_camera.sh`. The script launches `dcam_camera3` with a SquashFS-aware prefix. A separate profile, `media_server_liveview_pipe.json`, describes a three-node video path.

```text
0  OMX.plt.video_reader.dcfb.mdc    YUV420SP10  1920×1080  60 fps
   ↓
1  OMX.plt.iv_processor.frog.mctf   YUV420SP10  1920×1080  30 fps (port 1)
   ↓
2  OMX.plt.iv_renderer.yuv.wl_encode → media_server_wl_cfg_sdr.json
```

The file explicitly lists edges `0:0 → 1:0` and `1:1 → 2:0`. The final node references the SDR profile. This single configuration does not specify the maximum recording or transmission rate.

**Local evidence**<br>
`media_server_liveview_pipe.json` · `media_server_wl_cfg_sdr.json`

## Depth estimation

In `cnn_app_depth.json` service `20` associates `day_oa` and `night_oa` with `640X448` profiles. Logical names end in `.json`. Matching files in `vendor/model/nnf/model/` add `.eng.enc` and span 2,539,936 and 2,448,608 bytes. This is a name match. Runtime profile selection was not observed.

`depth_fusion.json` defines three tasks for downward, upward and main camera views. Its `common_depth_option` sets `enable_nn_depth=0` and `enable_sgbm_disparity=1`. Meanwhile, `vp_dsp_func_route_table.json` lists `sgbm_scheduler`, `depth_map` and `feature_match_hamming` handlers. These settings illustrate why model presence alone cannot establish use in every processing path.

**Local evidence**<br>
`cnn_app_depth.json` · `depth_fusion.json` · `vp_dsp_func_route_table.json`

## Startup and updates

| File | Bytes | Role |
| --- | --- | --- |
| `/system/build.prop` | 1881 | Android build properties |
| `/system/etc/init/init.eagle3.rc` | 1296 | Platform setup and start conditions |
| `/system/etc/init/plt_upgrade.rc` | 252 | Connects the executable to upgrade.json |
| `/system/bin/plt_upgrade` | 29832 | Update coordinator |
| `/system/etc/upgrade.json` | 18270 | Modules, communication and dependencies |
| `/system/lib64/libupgrade_product.so` | 140464 | Product-specific update logic |
| `/system/lib64/libupgrade_module_mngr.so` | 28336 | Update module management |
| `/system/lib64/libeagle_md_up.so` | 24984 | E3 handler in manifest |
| `/system/lib64/libstandard_md_up.so` | 23792 | Battery, ESC0 and GNSS handler |
| `/system/bin/plt_fw_verify` | 7584 | Firmware verification interface |
| `/system/lib64/libteec.so` | 11952 | TEE client library |
| `/vendor/etc/fstab.eagle3` | 1572 | Data and storage mounts |

## Camera and video

| File | Bytes | Role |
| --- | --- | --- |
| `/system/etc/init/dcam_camera3.rc` | 532 | Camera start condition |
| `/system/bin/start_dcam_camera.sh` | 2938 | Selects camera process path and options |
| `/system/bin/dcam_camera3` | 170800 | Camera service |
| `/system/etc/dcam_camera.conf` | 2146 | Camera configuration |
| `/system/etc/dcam_camera_codec_bps.conf` | 4726 | Bitrate settings |
| `/system/lib64/libdcam_iq_module.so` | 1102424 | Image quality processing |
| `/system/lib64/libdcam_cs_storage_mgr.so` | 220992 | Camera storage management |
| `/system/lib64/libdcam_liveview_transmit_ctrl.so` | 161184 | Live view transmission control |
| `/system/bin/plt_media_server` | 190144 | Media service |
| `/system/etc/media_server_liveview_pipe.json` | 1974 | Links between live view pipeline nodes |
| `/system/etc/recorder_cfg.json` | 853 | Recorder settings |

## Perception and models

| File | Bytes | Role |
| --- | --- | --- |
| `/system/bin/perception` | 76109192 | Sensor processing, mapping and planning |
| `/system/etc/perception/json/abstract_devices_param.json` | 1925 | Device abstraction parameters |
| `/system/etc/perception/json/cnn_app_depth.json` | 12840 | Depth estimation configuration |
| `/system/etc/perception/json/depth_fusion.json` | 23852 | Depth fusion |
| `/system/etc/perception/json/calibration_img_pipeline.json` | 13688 | Image calibration pipeline |
| `/system/etc/perception/json/dspf_param_config.json` | 185 | DSP interface parameters |
| `/system/lib64/libvision_klt.so` | 68168 | Image feature tracking |
| `/system/lib64/libvision_rectify.so` | 68208 | Image rectification |
| `/system/lib64/libvision_mapping.so` | 68344 | Mapping |
| `/system/lib64/libvision_cnn.so` | 18272 | CNN support |
| `/system/bin/dspf` | 218496 | DSP subsystem service |
| `/vendor/etc/ml/app_cfg.json.eng.enc` | 3488 | ML application settings |
| `/vendor/etc/ml/dynamic_roi.json.eng.enc` | 1088 | Dynamic region of interest |
| `/vendor/model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | 2586464 | Night depth model variant by name |

## Connectivity and routing

| File | Bytes | Role |
| --- | --- | --- |
| `/system/etc/plt.json` | 64581 | Platform settings, modem loading and log quotas |
| `/system/etc/router.json` | 17051 | Channels and routes between logical nodes |
| `/system/lib64/libduml_frwk.so` | 2927672 | DUML messaging framework |
| `/system/bin/service_wlm` | 2222216 | Wireless link management |
| `/system/lib64/libwlm_liveview.so` | 51096 | WLM live video |
| `/system/etc/wlm_cfg.json` | 55782 | Link manager settings |
| `/system/bin/service_sdrs_agent` | 402256 | SDR integration |
| `/system/etc/s2_fastboot.json` | 1233 | Modem image to target mapping |
| `/system/bin/conn_network` | 1015496 | Network connection management |
| `/system/etc/wms.json` | 1714 | Wi-Fi and Bluetooth configuration |
| `/vendor/firmware/fmacfw_8800D80_pcie.bin` | 316076 | Wi-Fi firmware |
| `/vendor/firmware/aicbt.conf` | 390 | Bluetooth configuration |

## State, diagnostics and geodata

| File | Bytes | Role |
| --- | --- | --- |
| `/system/bin/plt_config_store` | 322768 | Configuration storage service |
| `/system/bin/plt_blackbox` | 904184 | Diagnostic collection service |
| `/system/etc/blackbox.json` | 6239 | Logging configuration |
| `/system/etc/plt_blackbox_cfg.json` | 4257 | Blackbox module configuration |
| `/system/lib64/liblog_util.so` | 64368 | Log processing |
| [`/vendor/nfz/country_boundary.bin`](../releases/0600-files.md) | — | Country boundary data by name |
| `/vendor/nfz/nfz.bin` | 16802734 | Bundled zone database |
| `/system/lib64/libnfz_util_ca.so` | 8248 | NFZ trusted application client |

## Two copies of three programs

Within each of the six releases, the three programs have matching SHA-256 digests in `system/bin/` and `squashfs/system/bin/`. The table lists the `0200` digests. The camera launch script uses `SQUASHFS_PATH_PREFIX`. Duplication alone cannot establish a process count.

| SquashFS | SHA-256 |
| --- | --- |
| `dcam_camera3` | `1b12293cbbd4b3e8449e0703e8b7afdfa84951dafe36ecf4b54d6b9d216ddd1e` |
| `perception` | `3ee7f0c440636749ba90832cc8a2542a6b46995172898e1a559cb705f45e8a99` |
| `service_wlm` | `3f2fa0ae07e563ed5c83e102624b417379a346e24b9669c4542ffd72109d7e08` |

**Local evidence**<br>
`squashfs.conf` · `plt_squashfs.sh` · `lib64`

---

[Partitions and mounts](storage.md) · [Sparrow2, Wi-Fi and Bluetooth](radio.md)
