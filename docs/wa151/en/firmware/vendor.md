# Protected vendor file catalogue

> [0700 checkout](../../../../README.md) · [Extraction](../../../../UNPACK-EN.md). [Release downloads](https://github.com/lmdegreeds/DJI-WA151-LITOX1-FW-RESEARCH/releases) cover 0200, 0600 and 0700. Paths in the catalogues refer to the original workspace.

[Contents](../README.md) · 2026-12-18

The primary slot of Lito X1 `01.00.0200` contains **109 IMaH containers**. The same release supplies plaintext for **96** of them, covering 38 ML configurations and subgraphs, 49 model files, 4 trusted applications and 5 Sparrow2 images. The 12 DSP files lack plaintext copies. For modem `bootarea.img`, [LK code was found in memory](radio.md). The complete image including `BLFA` remains unverified.

## Comparison with the primary slot of 0200

The set of paths under `/vendor` is the same across all six releases. The six Sparrow2 images carry the TBIE tag, and the remaining entries carry STBE. Each release links to its images and plaintext sources. The last three columns compare each path with `0200`.

| Release | STBE | TBIE | Total | Bytes | Different size | Same file SHA-256 | Same payload and parameters |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [0200](../releases/0200-images.md) | 103 | 6 | 109 | 233456064 | 0 | 109 | 109 |
| [0300](../releases/0300-images.md) | 103 | 6 | 109 | 233456064 | 0 | 0 | 94 |
| [0400](../releases/0400-images.md) | 103 | 6 | 109 | 233460800 | 5 | 0 | 25 |
| [0500](../releases/0500-images.md) | 103 | 6 | 109 | 233460800 | 5 | 0 | 25 |
| [0600](../releases/0600-images.md) | 103 | 6 | 109 | 233465952 | 6 | 0 | 25 |
| [0700](../releases/0700-images.md) | 103 | 6 | 109 | 233445600 | 7 | 0 | 25 |

**Two kinds of match.** All 654 files have distinct SHA-256 digests. The final column compares the payload and container parameters, excluding only the `anti_version` field, the header checksum and the signature. Each payload SHA-256 digest was checked against its own header. See the [comparison rules and sources](../versions.md).

Four files, `ss_dsp0.fw` through `ss_dsp3.fw` in `firmware/dspf/dsp_bandwidth_fw/`, match the `0200` payload and parameters in every release. They contribute to the final column. Without a plaintext source, these matches do not increase the number of decrypted files available from `0200`.

## Sources of decrypted data

- **0300.** Release `0200` supplies all 87 ML files and three applications, FW Verify, AMT and ADS-B.
- **0400 and 0500.** Release `0200` supplies 20 models and ADS-B. AMT and FW Verify come from `0600`.
- **0600.** Release `0200` supplies 20 models. All four applications are available directly in `0600`.
- **0700.** Release `0200` supplies 20 models. The ADS-B source is `0600`, which also matches the header.

The plaintext ADS-B files in 0200 and [0600](../../../../firmware/0700/ta/ad09a153_0600_plain.elf) match. Each has 128400 bytes and SHA-256 `1372d0aad7985281836a399c2abd13ad1b39dd1af613954b2cfc2ade1d72acf9`. Each image counts once. The [Sparrow2 comparison](radio.md) distinguishes whole-image matches from matching chunks.

## Two slots in the 0200 snapshot

For `0200` the summary includes only vendor, whose `ro.vendor.build.fingerprint` identifies build `30090`. vendor_2 belongs to a different slot with build `26624`. Its files are counted separately.

The plaintext ML report has 174 entries. Each slot contains 87 `.eng` files with the same set of paths. All plaintext copies match the sizes and SHA-256 digests in the report. Across the slots 83 of 87 files match, including 36 configurations and 47 model files. The table lists all four differences and links to the plaintext copies.

| Path within slot | `vendor` bytes | `vendor_2` bytes |
| --- | --- | --- |
| `etc/ml/kpsdesc_extract_sub_graph.prototxt.eng` | 2288 | 2294 |
| `etc/ml/main_cam_active_track.json.eng` | 5778 | 5782 |
| `model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng` | 678404 | 232184 |
| `model/nnf/model/net_skywater_down_day_e3.json.eng` | [1841960](../../../../firmware/0700/ml/net_skywater_down_day_e3.json.eng) | 1755772 |

## Detailed catalogue for 0200

Paths are relative to `/vendor`. The size and SHA-256 digest refer to the entire original file. In `bootarea.img` the TBIE tag comes from the embedded header at offset `0x400`. The final column gives the plaintext size in bytes and links to the `0200` copy. A dash marks unavailable plaintext.

[Sources and verification](../evidence.md) · [Encryption, signing and trusted execution](../security.md)

### 38 ML configurations and subgraphs

| Path | IMaH | Bytes | SHA-256 | Plaintext bytes |
| --- | --- | --- | --- | --- |
| `etc/ml/action_caller_sub_graph.prototxt.eng.enc` | STBE | 1600 | `a84dcccdb992c9f0551aef2ff8db4c0d514e1def25ff5b02d386223b98accfd7` | 990 |
| `etc/ml/action_recognition_config.json.eng.enc` | STBE | 1056 | `bc85fae7f0ff97869ea1b5c9a3974f1284ee854b13af0e11ccc31b31f7b54d3d` | 423 |
| `etc/ml/app_cfg.json.eng.enc` | STBE | 3488 | `abc29d45160e8ea9d83b737933852296a856b8d3b78473138a8aa99ad41cdc28` | 2858 |
| `etc/ml/cnntk.json.eng.enc` | STBE | 1760 | `5dc2ba1110bb3bceb4acbf2e8890164859c1cb5ea30c26672f7953829ba00685` | 1141 |
| `etc/ml/dynamic_roi.json.eng.enc` | STBE | 1088 | `1e2cc50e9179391cf1021fb196f261e5e5047aeb7d556990714dfb344eb4b6a8` | 459 |
| `etc/ml/fcm25_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 1856 | `6349632744f5892580f0f45bbc9f37002c9ec66a6cf1a2b48775e38f4b3c1d38` | 1229 |
| `etc/ml/fcm25_gray_to_nv12_sub_graph.prototxt.eng.enc` | STBE | 1216 | `a3a24f334fccceeb6a08dfe921a0d8b89129c0a013b9fe109e13299a421a4cc8` | 591 |
| `etc/ml/fcm_main_aesthetics_sub_graph.prototxt.eng.enc` | STBE | 2112 | `f0cd1c659f126e79320fbc65e383ec988ce25884c138e10975f9e32ca7a9706d` | 1498 |
| `etc/ml/fcm_scene_classify_sub_graph.prototxt.eng.enc` | STBE | 2240 | `13b1567a39064a8c2464520ef28cb89167bd4c9f02b10b9bf25d2d60851e25f6` | 1615 |
| `etc/ml/fd_sub_graph.prototxt.eng.enc` | STBE | 2816 | `a409ba2ab8be7de4f446c8c18fdba75aa88297c69e3ab3e775a38121e85d2d67` | 2199 |
| `etc/ml/feature_check_sub_graph.prototxt.eng.enc` | STBE | 2272 | `cec02041699c05e63a72c296f1b635f7c20d47aed62017e7ec087827d365e579` | 1637 |
| `etc/ml/gesture_pose_recog_sub_graph.prototxt.eng.enc` | STBE | 5280 | `8b2e9782396bba378db833bd30b7817c946fceba3060bb7659b792f350aaf8e8` | 4644 |
| `etc/ml/gfe.json.eng.enc` | STBE | 1664 | `a8d7219b0ddb4e4b2c89f02ccbc8e914a635c0abc3736354824682dbb8c98a1a` | 1033 |
| `etc/ml/gray_cam_active_track.json.eng.enc` | STBE | 4160 | `ed4a9c2ee76059051f8c3a58d86bac0c3cce77735bd4a1050f65ca90f513c100` | 3543 |
| `etc/ml/gray_mask_det_sub_graph.prototxt.eng.enc` | STBE | 3552 | `9abd80e376b1b24da0b6fde54d599723d34fb0c7a76b4b26214f30c7559fca9b` | 2928 |
| `etc/ml/img_extract_sub_graph.prototxt.eng.enc` | STBE | 3232 | `544a9bc1914349fb8418e225fd95e2595985007f9897475f767a424f9b2f92d8` | 2610 |
| `etc/ml/kpsdesc_extract_sub_graph.prototxt.eng.enc` | STBE | 2912 | `aba3b3010ace5d227ac45616aba4f56d305779bce22e10ebd67d53540d459c8f` | 2288 |
| `etc/ml/lfe.json.eng.enc` | STBE | 2272 | `a9f6ada48ae835a97a38f4a36c0fa9f3e847d4a594b079e7964927679bcb8501` | 1661 |
| `etc/ml/main_cam_active_track.json.eng.enc` | STBE | 6400 | `a8bea9e691364656046874230acc2f5d76060d698f345a89c8eefb9b08943de0` | 5778 |
| `etc/ml/omni.json.eng.enc` | STBE | 960 | `39c5158ed19aebc82a3e57b96269c8df4dd0e426aab51c7e6c620948b87bbd1f` | 343 |
| `etc/ml/omni_post_process_sub_graph.prototxt.eng.enc` | STBE | 1248 | `e3a897debeaa5819fabd346708672f3de8fc2e54b1f7fcef0b69bb5a3abba5cf` | 623 |
| `etc/ml/omni_tracking_sub_graph.prototxt.eng.enc` | STBE | 3040 | `d3cdac7617c0514ceb5459250b19663503480267a4878f0e51219bf934d0c628` | 2421 |
| `etc/ml/pose3d.json.eng.enc` | STBE | 1536 | `6a6ee182f414dff928d7db224e53b3060ab1fb6a5b19a32755e222b1f3ef26ef` | 910 |
| `etc/ml/pose3d_sub_graph.prototxt.eng.enc` | STBE | 3040 | `161a7ccbb563c22094f1833d274a24edfc9f79f6499304ff0b2c6f69478f7109` | 2411 |
| `etc/ml/pose3d_wavehand.json.eng.enc` | STBE | 768 | `bd81f8bcb0986d96b7f1052c18e9340716a898107f251d0b4d0bcee00b9a7533` | 150 |
| `etc/ml/pose_preproc_config.json.eng.enc` | STBE | 704 | `a313dd1432e8ed85cfb923e43b2fef7d3dcf3ddf304df7350d592e6e911b8a2d` | 77 |
| `etc/ml/reid.json.eng.enc` | STBE | 3584 | `a36a2b03273726bd88d6ce4e376e757e648a9d77e1777ff18ea69a4926520f27` | 2953 |
| `etc/ml/reid_car.json.eng.enc` | STBE | 3808 | `6f22836376277d36c1a4df698be38e97096ab3e6120dd1abad7485423eaac09e` | 3198 |
| `etc/ml/reid_sub_graph.prototxt.eng.enc` | STBE | 2240 | `cad79074a064227affc0eba55d09878146b82c2e02b7b9521e7c8faf2f20a398` | 1603 |
| `etc/ml/scene_classify_config.json.eng.enc` | STBE | 736 | `a7972d4fafa4bb23d57508ae3859c7748ef179034eac9a43fd153f8c8c2ae3be` | 122 |
| `etc/ml/target_proposal_config.json.eng.enc` | STBE | 672 | `7845848eb8c109f79ea0ed08eb768280e0d6ac9923da41e1c9cc10b3f693b1c3` | 34 |
| `etc/ml/tracking_sub_graph.prototxt.eng.enc` | STBE | 9984 | `ce9f2ea15527b3bf134614defb24107139d00672ff499e1a6f19b4190a567bf0` | 9355 |
| `etc/ml/vpf_cfg.json.eng.enc` | STBE | 6784 | `3866646f1b9c862d5f51ca0696e34177509d1abf7fcf1c147366ae399e91b860` | 6152 |
| `etc/ml/vpf_frame_manager.json.eng.enc` | STBE | 1184 | `003a755bedd9a7f5aba2f42afdd0488259c1506d0817019079ca865fe441b1e4` | 572 |
| `etc/ml/vpf_storage.json.eng.enc` | STBE | 4672 | `bba0889ec410c22ca05656907136a7839e1d18039e0bcc28de556e249a8ade68` | 4050 |
| `etc/ml/vps_client_config.json.eng.enc` | STBE | 1952 | `b6c36ef708e40d38758d5f23b0659efc3f903b7bee2c6469ba0d31a9c0a6a056` | 1329 |
| `etc/ml/wave_action_recognition_sub_graph.prototxt.eng.enc` | STBE | 3360 | `5a3626dbaeffd3771dd13e3b658668096b0948d1d943eb351ded7d344e005911` | 2722 |
| `etc/ml/yolov8.json.eng.enc` | STBE | 2144 | `311ed49f39255ebfd67f2769f7573b5f0acd7949fed74dfe0d1735f1f327b935` | 1530 |

### 49 model files

| Path | IMaH | Bytes | SHA-256 | Plaintext bytes |
| --- | --- | --- | --- | --- |
| `model/ml/CarReID_E3_deploy_graph.json.eng.enc` | STBE | 1463616 | `77e8d52995ebfd3461f4e25a97e34e30c10eac1c3b511e180a62f6ce544b7105` | 1463004 |
| `model/ml/hand_gesture_add_fist_0403_2.json.eng.enc` | STBE | 1115296 | `0f865c4dd4fc6b13526d4f42ef32172651ed52b3e4a7e478ad349e6098b76548` | 1114676 |
| `model/ml/handgesture_0515.json.eng.enc` | STBE | 1115296 | `c65021cb53c040dee9c910100dfa4c56f9410d240f146e7c46c8c48facc1ca33` | 1114676 |
| `model/ml/handgesture_0520.json.eng.enc` | STBE | 1115296 | `7c7677c3148df6a739ac5d8f7e8aa8d37875d26ad8516f1c1c881c5307da204b` | 1114676 |
| `model/ml/net_aesthetic_e3_dsp_case0_graph.json.eng.enc` | STBE | 1946720 | `8372475a9fc466a097aaa48ad900812a3b12eb76b8ed7153e15aee21c2a13db5` | 1946112 |
| `model/ml/net_main_aesthetics_case0_graph.json.eng.enc` | STBE | 1574400 | `6939fac512886fc6af266b6149d59f37acdb40ba5d0af0a205b1b4c3401df576` | 1573768 |
| `model/ml/net_pose2d3d_e3_mmx_case0_graph.json.eng.enc` | STBE | 108288 | `60d1fd81f81f3957e8536aad4938738c3b614b317b4e4f2588b3c80f2f174af4` | 107656 |
| `model/ml/net_pose2d_e3_mmx_case0_graph.json.eng.enc` | STBE | 4729120 | `d68234e505161d539459ef7a34b57813cf48d8c001e0eb4028495357adad229c` | 4728496 |
| `model/ml/net_reid_acc_8_bits_case0_graph.json.eng.enc` | STBE | 1578432 | `0fd3304042a1806614ce1c475af14dc223d8ba52232ebca977e507ed1b716e84` | 1577800 |
| `model/ml/net_scene_classify_case0_graph.json.eng.enc` | STBE | 26023872 | `92c5fa1540e9ca32364734768f4b0626cdb2c41771573ff82fc2f8cbb8bcfaa0` | 26023256 |
| `model/ml/net_track_search_mmx_case0_graph.json.eng.enc` | STBE | 2511360 | `ecb8ac67eea9a2e54cc05a6651f20d511f28cf4c11b55f522a1988097ef92f60` | 2510736 |
| `model/ml/net_track_template_mmx_case0_graph.json.eng.enc` | STBE | 1590560 | `2bd2dc333a9c6fe0cd983fa0a040cc3a61dcfdf074786d277d5a605b8197c9d1` | 1589936 |
| `model/ml/net_vis_1664_512_acc_case0_graph.json.eng.enc` | STBE | 2648992 | `646f4a8ee0f2ca2321105095aca6fedfa3fcd84da93f1ec10a6f6dabeb2ab49d` | 2648368 |
| `model/ml/net_vis_mask_gray_512_acc_case0_graph.json.eng.enc` | STBE | 4180544 | `5af36494f21b50b645490ce85788a4a2dab78c086cbcdceb1a1f6b50d5bf087e` | 4179920 |
| `model/ml/pose2d_rle_resexp10_0320_4.json.eng.enc` | STBE | 10139072 | `d3c5103a1ffd11f92fe35003f70a4e8622ecc25b18651cfae004ce9ca7922652` | 10138440 |
| `model/ml/pose2d_rle_resexp10_0515.json.eng.enc` | STBE | 10079232 | `b0631bec1c394ed871f0bdeec855f38d9a8e40ccaf2efb8c89419a8a0190c6db` | 10078600 |
| `model/ml/pose2d_to_3d_250223_1.json.eng.enc` | STBE | 9317568 | `f953548a3d4b164d282f389c5283e01af529eea1da19e2fba9cd0daa44f2400d` | 9316952 |
| `model/ml/re_fd.json.eng.enc` | STBE | 2259360 | `9ff6fa0765b4ac9e73c31726d25e40492f0d77d7d162a63904f14dbec118ddfd` | 2258748 |
| `model/ml/release_gfe_20250611_cos_n2_r180_lt_1024d_e79_ptq_h320_w320_E3_onboard_graph.json.eng.enc` | STBE | 5597056 | `af8fba573f87c11aa557eca398d7527492e5dcbb2868a9d13dbe18a260c6612f` | 5596448 |
| `model/ml/release_gfe_e3mmx_20240128.json.eng.enc` | STBE | 5585344 | `48457e84fec5b22b67980ab9d3b81d909a2aeed5b3887c259478c3dfe28d6cf6` | 5584736 |
| `model/ml/release_gfe_e3mmx_20240318.json.eng.enc` | STBE | 5585088 | `4513419b26033d89ba52bdb4a40a54b0a81f62cdedd8ae153a703554f34bec08` | 5584456 |
| `model/ml/release_lfe_20240227_rot180_scale1d9_e13.qat.V1E3.b30f571_h736_w736.json.eng.enc` | STBE | 224192 | `d5a3abfea3839ccd30ad534950e4fe3b0cecb185642aa7dc3d30968f0e81b689` | 223560 |
| `model/ml/release_lfe_20250919_ft_ea230_fl_lr1_2_fix_kpts_r180_s0_6_2_e10.ptq.E3.json.eng.enc` | STBE | 679040 | `1afdadb30ee41f0c1a7e933fc382e1ed6c3785b6864538bf1e39e76ce8aec3bd` | 678404 |
| `model/ml/release_lfe_e3mmx_20240305_last.json.eng.enc` | STBE | 78496 | `91437b69b0f62001b432b8e61ef6bf902447acd7555a456c172d1eeb26cd4df8` | 77886 |
| `model/ml/release_lfe_e3mmx_20240305_nolast.json.eng.enc` | STBE | 210240 | `b2fb1c30f6d5b36ce26dec89b0e3b8fe3f08c4c416e52ee5037053dfe7b5208d` | 209612 |
| `model/ml/release_lfe_e3mmx_20240621_last.json.eng.enc` | STBE | 79456 | `11f4a508f4bd8ef928c940ced474025f1410f5b0d5b5690c3d578a65419039d8` | 78840 |
| `model/ml/release_lfe_e3mmx_20240621_nolast.json.eng.enc` | STBE | 219168 | `ec1535195cba05a0e60f462e0d55909c1831a0e07fadac600a2040304b8d6fa9` | 218536 |
| `model/ml/rlev_2xb256-210e_flycar-224x224_cdk_ptq.json.eng.enc` | STBE | 4720384 | `25c7ac20fa0f52f02ddcfe791ec752ad96a41af5bc2a61868db68b78563577f3` | 4719756 |
| `model/ml/yolov8_head_det_acc_little.json.eng.enc` | STBE | 6353152 | `04e8b8b576961b244aef8bb67e10afe2883062c668476c993120fea7d78d519e` | 6352528 |
| `model/nnf/model/cnn_depth_big_acc_640X448.json.eng.enc` | STBE | 2539936 | `48ddfe45b2e1e7df118db8aa621717470875ef264a41c5e6cf379776e31c3199` | [2539328](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448.json.eng) |
| `model/nnf/model/cnn_depth_big_acc_640X448_night.json.eng.enc` | STBE | 2448608 | `12b0c609618968a5becc0a167721a30a4fe0ffd4d8013cf51aeefb4bf44ba155` | [2447976](../../../../firmware/0700/ml/cnn_depth_big_acc_640X448_night.json.eng) |
| `model/nnf/model/cnn_depth_big_acc_640X640.json.eng.enc` | STBE | 2675072 | `fb265aa56ab49467039990face5d6aba1441e5fc0129bd0b64c48279ee5f19ed` | [2674452](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640.json.eng) |
| `model/nnf/model/cnn_depth_big_acc_640X640_night.json.eng.enc` | STBE | 2586464 | `8b46ba706ad76fe0cc7f34fc0a552eafe740b127a76e97569a76f32207f75fc4` | [2585856](../../../../firmware/0700/ml/cnn_depth_big_acc_640X640_night.json.eng) |
| `model/nnf/model/cnn_depth_big_acc_large_model_640X448_night.json.eng.enc` | STBE | 8473120 | `fab90bc2cce92895b25d28f48b52acd4f1ee4a37448d1d06676fb4c5e77d6622` | [8472484](../../../../firmware/0700/ml/cnn_depth_big_acc_large_model_640X448_night.json.eng) |
| `model/nnf/model/down_hand_center_detect_320x320.json.eng.enc` | STBE | 1199296 | `b274ef4817bffad33f2cfc7221844647e2675de522cf5a6355bbdf02b1767e18` | [1198680](../../../../firmware/0700/ml/down_hand_center_detect_320x320.json.eng) |
| `model/nnf/model/down_hand_classify_120x120.json.eng.enc` | STBE | 185376 | `673dd24e45972c3c6f69fa3a8a8a34b22b90e2ff38304334a0bc2f2f68e94264` | [184756](../../../../firmware/0700/ml/down_hand_classify_120x120.json.eng) |
| `model/nnf/model/marker_qat_down.json.eng.enc` | STBE | 355136 | `f90e5c3d4e3e503121a0e992f305d2e859de06f5f5c6a5f1bf705419194c2bc8` | [354520](../../../../firmware/0700/ml/marker_qat_down.json.eng) |
| `model/nnf/model/net_shadow_down_day_e3.json.eng.enc` | STBE | 1723616 | `fd235235b2ccba566b7066d8c08905b14837968f8b3d5d896eb08a90b7cee0c9` | [1722988](../../../../firmware/0700/ml/net_shadow_down_day_e3.json.eng) |
| `model/nnf/model/net_skywater_down_day_e3.json.eng.enc` | STBE | 1842592 | `197ae0ec266450008b5704d169a570f6d88ec32e4384ce06254ce9c4e49c9d8b` | [1841960](../../../../firmware/0700/ml/net_skywater_down_day_e3.json.eng) |
| `model/nnf/model/net_skywater_down_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1045600 | `f5d5eedec8451574d09a9ca4de94755e3a2c4a5b22aeb4f3ff42216864ce048d` | [1044968](../../../../firmware/0700/ml/net_skywater_down_qat_e3_acc_case0_graph.json.eng) |
| `model/nnf/model/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1226592 | `bd5717c23dd8edbcfdb654ace6b1c839636be460189087006e115efb4b6ec3b2` | [1225976](../../../../firmware/0700/ml/net_skywater_fblr_night_qat_e3_acc_case0_graph.json.eng) |
| `model/nnf/model/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng.enc` | STBE | 1229088 | `f20639e8752b1392efd807abea19dfa4dfcf1c55859dea5b26a25419d11dcb62` | [1228468](../../../../firmware/0700/ml/net_skywater_fblr_qat_e3_acc_case0_graph.json.eng) |
| `model/nnf/model/net_skywater_main_camera_day_e3.json.eng.enc` | STBE | 1748352 | `f6be7883500542253e0780d94aa09c5358908e2cdc6b50d07360851c8b678f54` | [1747724](../../../../firmware/0700/ml/net_skywater_main_camera_day_e3.json.eng) |
| `model/nnf/model/net_skywater_up_day_e3.json.eng.enc` | STBE | 1842560 | `519e48eadebd8f18da9467bfba52526cf57c1d21b1aaefed37e304a0afc9dbb5` | [1841928](../../../../firmware/0700/ml/net_skywater_up_day_e3.json.eng) |
| `model/nnf/model/nnpfr_4032_2268.json.eng.enc` | STBE | 11081504 | `5d37437eeab338ba14556035a6f2a05290b5af60683e93479dfd56e0a18cc5b8` | [11080868](../../../../firmware/0700/ml/nnpfr_4032_2268.json.eng) |
| `model/nnf/model/nnpfr_4032_3024.json.eng.enc` | STBE | 14976128 | `8a0efca5df3c6bc15666eb259fc13575e2ed7f2a693a1633c0e71b687d433378` | [14975512](../../../../firmware/0700/ml/nnpfr_4032_3024.json.eng) |
| `model/nnf/model/nnpfr_4096_2304.json.eng.enc` | STBE | 9876224 | `fd99f642c385cf9106ed915352f645b265d89f5d4af3f4c2ccc1e9620a727ade` | [9875588](../../../../firmware/0700/ml/nnpfr_4096_2304.json.eng) |
| `model/nnf/model/nnpfr_4096_3072.json.eng.enc` | STBE | 13151296 | `a3512f3730761f79ca2a3439412332a2fb964c34fcee94a0bf75ca68c9550c20` | [13150684](../../../../firmware/0700/ml/nnpfr_4096_3072.json.eng) |
| `model/nnf/model/parsing.json.eng.enc` | STBE | 950944 | `23d69c9c9a12bd0aba6861ce018ca67288747edd4bb44d2ee0c13f899487fe9a` | [950320](../../../../firmware/0700/ml/parsing.json.eng) |

### 12 DSP firmware files

| Path | IMaH | Bytes | SHA-256 | Plaintext bytes |
| --- | --- | --- | --- | --- |
| `firmware/dspf/dsp0.fw` | STBE | 8285664 | `c8018c66ae5649971f7ea7f80b04199a44f29408928ec2cb5570c80676aae28a` | — |
| `firmware/dspf/dsp0_no_EC.fw` | STBE | 784160 | `aefd924c182128039a2a06f2d00358d5fd434083596287add85964c9daab4495` | — |
| `firmware/dspf/dsp1.fw` | STBE | 8285664 | `06edeacaf3b3ae6ee44ed49d6319d1088f38e6099190717550cf4748246bf729` | — |
| `firmware/dspf/dsp1_no_EC.fw` | STBE | 784160 | `0b24b53b1307c954173b93c1f27c793f89604e9f1e4187d66a90360eb4fb8b96` | — |
| `firmware/dspf/dsp2.fw` | STBE | 8285664 | `db81b767b1760786d35cea424804a83389cb213dd562c9e91ee7224b6ed09833` | — |
| `firmware/dspf/dsp2_no_EC.fw` | STBE | 784160 | `54d31800156ef4a5a2031e7db0f746e552dc8eb4866fef1eda00d5837478407b` | — |
| `firmware/dspf/dsp3.fw` | STBE | 8285664 | `635116f33d4748baf78b3baa92ff8914d448119d4329ee0449fa65525936b31c` | — |
| `firmware/dspf/dsp3_no_EC.fw` | STBE | 784160 | `930f8f9c1261ae332db9848475a22cec2c00c72720c5710fea04d48ffad204c4` | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp0.fw` | STBE | 36704 | `db8e9da80a1e383b0122897cb25382b5be0a672afaf45f43589c652a5e9197e2` | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp1.fw` | STBE | 36704 | `090844bb9fe16b5b293556189c016a5eaa4a02f41e2434281ee507ca96c3ca4d` | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp2.fw` | STBE | 36704 | `2d80ead916f185e1d02816b6c07e80c76231a2f2649566569167ec774e93710c` | — |
| `firmware/dspf/dsp_bandwidth_fw/ss_dsp3.fw` | STBE | 36704 | `0352fc6abeb05f3cd225904ca1fcdd45dfd3c31145f2a3c0f32168bde717f136` | — |

### 4 trusted applications

| Path | IMaH | Bytes | SHA-256 | Plaintext bytes |
| --- | --- | --- | --- | --- |
| `ta/09db16c0-873b-4fed-b87ea5d2b86293a2.ta` | STBE | 211584 | `2255f54ce573221db17587fb36d4c7a2e793c0d0f0c5787158c18dff9a48516e` | 210632 |
| `ta/789463d1-d97d-4e90-a2f6039376e92644.ta` | STBE | 356256 | `b85bc6bcbe98b31df00e2aec33716bde700a039014df3d9f6967bcefb4812cc5` | 355312 |
| `ta/ad09a153-f7b6-4dea-8d3034d070d0dc73.ta` | STBE | 129344 | `9426960b8f40b68b24c5696e0f69b319271ad6f9940b5ccea7e78d10dfd29906` | 128400 |
| `ta/e91c9402-64a0-470f-88e7bf5d3c606b6a.ta` | STBE | 284384 | `80f909a0f09f13609c47f7c21f4376e7d8ccbdfe75c86713ac176578240e5513` | 283424 |

### 6 Sparrow2 images

| Path | IMaH | Bytes | SHA-256 | Plaintext bytes |
| --- | --- | --- | --- | --- |
| `modem_firmware/sparrow2/ap.img` | TBIE | 361952 | `10cb63fdb0a6810398265d9819b59609cb7ca6657f991bff4b6bc52e24d2d30f` | 361344 |
| `modem_firmware/sparrow2/bootarea.img` | TBIE | 131072 | `ab00705770bb3f71b284ff76ed4ed69e12877e052390959ebd1b1c8da86d03f0` | — |
| `modem_firmware/sparrow2/cp.img` | TBIE | 516256 | `4cb8f2ac8bb4b9bbeb8b66fee7ab811413738320ec28e0717ee01926364a55d9` | 515616 |
| `modem_firmware/sparrow2/dsp.img` | TBIE | 255776 | `a6f1bbd316ec7a76983e52067a8500e8eda5d5adfa3a6127fe3b49170dfd89d2` | 255168 |
| `modem_firmware/sparrow2/l1c.img` | TBIE | 646976 | `79b0e6ecbd6d854b8a25843b5fcf954221e76ed828deaa334c8a604a4e1d0767` | 646336 |
| `modem_firmware/sparrow2/scp.img` | TBIE | 46816 | `dc146e5f80f5da025d28ee6931306fac16f2029badcffe6b031c214907939e79` | 46208 |

---

[Sparrow2, Wi-Fi and Bluetooth](radio.md) · [Encryption, signing and trusted execution](../security.md)
