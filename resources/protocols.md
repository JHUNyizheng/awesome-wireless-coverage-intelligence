# Evaluation procedures (23)

[Status guide](open_artifact_taxonomy.md) · [Complete ledger](artifact_availability_ledger.csv)

Click the ID for the upstream entry, the family for its context and JSON for the version, review record and limits.

Source | Family | Entry | Status | Terms | Scope | Detail
---|---|---|---|---|---|---
[RUN-E](https://github.com/RonLevie/RadioUNet) | [Seer](cards/radiomapseer.md) | lib/loaders.py | open | MIT | Default city permutation and loader options | [JSON](cards/json/RUN-E.json)
[DAE-E](https://github.com/fachu000/deep-autoencoders-cartography) | [DeepAE](cards/completion.md) | python/Experiments/autoencoder_experiments.py | unclear-license | not established | Figure-specific protocols | [JSON](cards/json/DAE-E.json)
[RLAM-E](https://github.com/liuzhiyuan-pku/RadioLAM) | [SpectrumNet](cards/spectrumnet.md) | muti_test.py; data_process/dataset.py; model/phy_model.py | unclear-license | not established | Height-specific test and sampling routine | [JSON](cards/json/RLAM-E.json)
[UNI-E](https://github.com/Shirleyue/UniRM) | [SpectrumNet](cards/spectrumnet.md) | CreateDataset.py; calMetrics.py | unclear-license | not established | Group split and metric implementation | [JSON](cards/json/UNI-E.json)
[R2-E](https://github.com/lighttime2023/3DiRM3200) | [R2Net](cards/3dirm3200.md) | R2Net/loader_indoor.py | unclear-license | not established | Indoor grouping and threshold transform | [JSON](cards/json/R2-E.json)
[BER-E](https://github.com/fabja19/RML_v2_img) | [Berlin](cards/berlin.md) | configs/data; main_cli.py test | open | MIT | Test and predict commands | [JSON](cards/json/BER-E.json)
[RMM-E](https://github.com/UNIC-Lab/RadioMapMotion) | [Motion](cards/radiomapmotion.md) | code/test_new_env.py | open | MIT | Held trajectory and new environment test | [JSON](cards/json/RMM-E.json)
[REM-E](https://github.com/YNUniversityCQ/REM-NET) | [Challenge3D](cards/challenge3d.md) | test.py | unclear-license | not established | Evaluation routine | [JSON](cards/json/REM-E.json)
[DUN-E](https://github.com/hnsytq/RadioDUN) | [Seer](cards/radiomapseer.md) | main.py | unclear-license | not established | Test path for known or unknown transmitter | [JSON](cards/json/DUN-E.json)
[PNP-E](https://github.com/xumaomao94/LaPnP) | [Seer](cards/radiomapseer.md) | demo_2RT_256.m | unclear-license | not established | Ray-traced 256-square example | [JSON](cards/json/PNP-E.json)
[K2-E](https://github.com/UNIC-Lab/RadioDiff-k) | [Seer](cards/radiomapseer.md) | sample_cond_ldm.py | unclear-license | Apache badge; no root LICENSE in the pinned Git tree | Sampling routine with error functions | [JSON](cards/json/K2-E.json)
[RFG-E](https://github.com/SunLab-UGA/RF-3DGS) | [RF3DGS](cards/rf3dgs.md) | metrics.py | restricted | Apache-2.0 root; file header specifies non-commercial research and evaluation | Rendered spatial spectrum comparison | [JSON](cards/json/RFG-E.json)
[WRF-E](https://github.com/wenchaozheng/WRF-GSplus) | [WRFGS](cards/wrfgs.md) | train.py evaluation loop | restricted | MIT root; train.py header specifies non-commercial research and evaluation | Training-time validation routine | [JSON](cards/json/WRF-E.json)
[ABS-E](https://github.com/uiano/ABS_placement_via_propagation_maps) | [AirSite](cards/airsite.md) | experiments/jpaper_experiments.py | open | MIT; submodules separate | Figure-specific simulated placement experiments | [JSON](cards/json/ABS-E.json)
[PM-E](https://github.com/abman23/pmnet) | [PMNet](cards/pmnet.md) | eval.py; eval.sh | open | MIT; project scripts | Testing on city maps with a selected model | [JSON](cards/json/PM-E.json)
[QC-E](https://github.com/XiaoFuLab/Quantized-Radio-Map-Estimation-BTD-and-DGM) | [SpatialSpectral](cards/spatialspectral.md) | demo.ipynb; quantization_model_log.py | unclear-license | no project grant identified | Compare estimates and the reference in a log transform | [JSON](cards/json/QC-E.json)
[UNN-E](https://github.com/XiaoFuLab/Radio-Map-Estimation-Untrained-Neural-Network) | [SpatialSpectral](cards/spatialspectral.md) | demo_UNN.ipynb | unclear-license | no project grant identified | SSIM comparison of fitted fields | [JSON](cards/json/UNN-E.json)
[DAT-E](https://github.com/AkonLau/DAT-Unet) | [SpectrumNet](cards/spectrumnet.md) | test.py; data/loaders_pcl_5d.py | open | MIT; project scripts | Filter by height code and inspect the selected file group | [JSON](cards/json/DAT-E.json)
[WIFI-E](https://github.com/liuzhiyuan-pku/WiFi-Diffusion) | [BRATLab](cards/multiband.md) | test.py; configs.py | unclear-license | no project grant identified | Evaluate selected maps against the target | [JSON](cards/json/WIFI-E.json)
[UJI-E](https://gitlab.com/tbravenec/rminterpolations) | [UJI](cards/uji.md) | Data_Analysis/data_knn.py | open | CC0 option in project LICENSE; authored analysis only | Nearest-neighbor localization using interpolation scenarios | [JSON](cards/json/UJI-E.json)
[BEAM-E](https://github.com/fabja19/beam_index_prediction) | [BeamGeo](cards/beamgeo.md) | main_cli.py test; configs | open | MIT for project scripts | Test or predict with a checkpoint and configuration | [JSON](cards/json/BEAM-E.json)
[SEM-E](https://github.com/6wj/radiomap-uav) | [UAVSem](cards/uavsem.md) | main_b.m | unclear-license | MIT named in README; linked LICENSE absent at pinned revision | MAE and MSE on a selected aerial plane | [JSON](cards/json/SEM-E.json)
[AIR-E](https://github.com/MPACT-Lab/uav-spectrum-sensing-insights) | [AERPAW](cards/aerpaw.md) | kriging/kriging_ordinary.m; REM_performance_across_altitude.m | open | MIT (explicit README statement for code) | Random sampling loop and a separate figure reader | [JSON](cards/json/AIR-E.json)
