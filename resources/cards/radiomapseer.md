# RadioMapSeer and planar derivatives

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Horizontal grid; distinguish simulators and vehicles.

**Group by.** Layout and transmitter.

**Test.** Default RadioUNet city shuffle; other methods have their own protocols.

**Limit.** A mixed family of consumers; one method's model cannot complete another method's release.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[DUN-C](https://github.com/hnsytq/RadioDUN) | code | [Chen2026RadioDUN](https://doi.org/10.1109/TCCN.2026.3683882) | train.sh | unclear-license | not established | 39b701d43d | [JSON](json/DUN-C.json)
[DUN-E](https://github.com/hnsytq/RadioDUN) | evaluation-protocol | [Chen2026RadioDUN](https://doi.org/10.1109/TCCN.2026.3683882) | main.py | unclear-license | not established | 39b701d43d | [JSON](json/DUN-E.json)
[DUN-M](https://github.com/hnsytq/RadioDUN) | model | [Chen2026RadioDUN](https://doi.org/10.1109/TCCN.2026.3683882) | Checkpoint Download | restricted | external share with extraction step | 39b701d43d | [JSON](json/DUN-M.json)
[K2-C](https://github.com/UNIC-Lab/RadioDiff-k) | code | [Wang2026RadioDiffK2](https://doi.org/10.1109/JSAC.2025.3641105) | train_cond_ldm.py | unclear-license | Apache badge; no root LICENSE in the pinned Git tree | 520fa510b1 | [JSON](json/K2-C.json)
[K2-E](https://github.com/UNIC-Lab/RadioDiff-k) | evaluation-protocol | [Wang2026RadioDiffK2](https://doi.org/10.1109/JSAC.2025.3641105) | sample_cond_ldm.py | unclear-license | Apache badge; no root LICENSE in the pinned Git tree | 520fa510b1 | [JSON](json/K2-E.json)
[PNP-A](https://github.com/xumaomao94/LaPnP) | demo | [Xu2026PnPRME](https://doi.org/10.1109/TSP.2025.3650699) | demo_1syn.m; demo_2RT.m | unclear-license | not established | b1d9de338f | [JSON](json/PNP-A.json)
[PNP-C](https://github.com/xumaomao94/LaPnP) | code | [Xu2026PnPRME](https://doi.org/10.1109/TSP.2025.3650699) | f_alg/ | unclear-license | check third-party denoisers separately | b1d9de338f | [JSON](json/PNP-C.json)
[PNP-E](https://github.com/xumaomao94/LaPnP) | evaluation-protocol | [Xu2026PnPRME](https://doi.org/10.1109/TSP.2025.3650699) | demo_2RT_256.m | unclear-license | not established | b1d9de338f | [JSON](json/PNP-E.json)
[RDIFF-C](https://github.com/UNIC-Lab/RadioDiff) | code | [Wang2024RadioDiff](https://doi.org/10.1109/TCCN.2024.3504489) | sample_cond_ldm.py | open | repository grant; retain notice | ee7c4c3800 | [JSON](json/RDIFF-C.json)
[RDIFF-M](https://github.com/UNIC-Lab/RadioDiff) | model | [Wang2024RadioDiff](https://doi.org/10.1109/TCCN.2024.3504489) | README weight notice | restricted | author request | ee7c4c3800 | [JSON](json/RDIFF-M.json)
[RUN-C](https://github.com/RonLevie/RadioUNet) | code | [Levie2021RadioUNet](https://doi.org/10.1109/TWC.2021.3054977) | RadioWNet_c_DPM_Thr2.ipynb | open | MIT | 36ab706634 | [JSON](json/RUN-C.json)
[RUN-E](https://github.com/RonLevie/RadioUNet) | evaluation-protocol | [Levie2021RadioUNet](https://doi.org/10.1109/TWC.2021.3054977) | lib/loaders.py | open | MIT | 36ab706634 | [JSON](json/RUN-E.json)
[SEER-D](https://radiomapseer.github.io/) | dataset | [Yapar2022RadioMapSeer](https://doi.org/10.48550/arXiv.2212.11777) | Original 3 GB link | open | CC BY 4.0 on project page | original public collection; unversioned site | [JSON](json/SEER-D.json)

## What the records establish

**DUN-C** (public listing). Training with carsDPM. Implementation linked on paper page 1.

**DUN-E** (public listing). Test path for known or unknown transmitter. User-supplied checkpoint and test settings; seed and metric calls present.

**DUN-M** (external extraction requirement). Known and unknown transmitter models in one share. Access instructions in README; files and terms not verified.

**K2-C** (public listing). Diffusion training with propagation features. Training configs for several simulator settings.

**K2-E** (public listing). Sampling routine with error functions. Check configuration and target scaling before comparison.

**PNP-A** (public listing). Local synthetic and ray-traced examples. Four experiment types available; no hosted service inferred.

**PNP-C** (public listing). MATLAB routines for latent plug-and-play. Python model dependency for DRUnet mode.

**PNP-E** (public listing). Ray-traced 256-square example. 5 percent setting and full-array relative squared error in example.

**RDIFF-C** (public listing). Planar diffusion training and evaluation. Source grant covers software; no grant inferred for weights.

**RDIFF-M** (contact). Planar diffusion model. Pretrained weight requires contact; not the volumetric model.

**RUN-C** (public listing). Training on maps with or without anchor values. Notebook names and data dependency checked.

**RUN-E** (public listing). Default city permutation and loader options. Default seed 42; map split differs from a receiver-height holdout.

**SEER-D** (public listing). Original urban path loss maps. Original Drive archive linked; separate DataPort extensions have separate records.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
