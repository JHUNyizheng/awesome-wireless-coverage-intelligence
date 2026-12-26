# SpectrumNet including RadioLAM and UniRM

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** 1.5 / 30 / 200 m for the core benchmark.

**Group by.** Site plus frequency and altitude.

**Test.** 50 per plane versus 50 across three levels.

**Limit.** Require the actual point masks and checkpoint for each study.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[DAT-C](https://github.com/AkonLau/DAT-Unet) | code | [Liu2026DeformableAttentionRME](https://doi.org/10.1109/TCCN.2025.3613520) | main.py; scripts-datUnet-PP5D | open | MIT; repository-authored code | f347ab534e | [JSON](json/DAT-C.json)
[DAT-E](https://github.com/AkonLau/DAT-Unet) | evaluation-protocol | [Liu2026DeformableAttentionRME](https://doi.org/10.1109/TCCN.2025.3613520) | test.py; data/loaders_pcl_5d.py | open | MIT; project scripts | f347ab534e | [JSON](json/DAT-E.json)
[RLAM-C](https://github.com/liuzhiyuan-pku/RadioLAM) | code | [Liu2026RadioLAM](https://doi.org/10.1109/JSAC.2026.3677149) | muti_train_gen.py | unclear-license | not established | 71fe5db909 | [JSON](json/RLAM-C.json)
[RLAM-E](https://github.com/liuzhiyuan-pku/RadioLAM) | evaluation-protocol | [Liu2026RadioLAM](https://doi.org/10.1109/JSAC.2026.3677149) | muti_test.py; data_process/dataset.py; model/phy_model.py | unclear-license | not established | 71fe5db909 | [JSON](json/RLAM-E.json)
[SNET-D](https://github.com/spectrum-net/spectrum-net.github.io) | dataset | [Zhang2024SpectrumNet](https://doi.org/10.1109/TCCN.2024.3502492) | RadioMaps06.DenseUrban.zip | unclear-license | not established | 73fc0285c7 | [JSON](json/SNET-D.json)
[UNI-C](https://github.com/Shirleyue/UniRM) | code | [Jiang2026UniRM](https://doi.org/10.1109/JSAC.2025.3640150) | prompt_unet_main.py | unclear-license | not established | 23d03510b7 | [JSON](json/UNI-C.json)
[UNI-E](https://github.com/Shirleyue/UniRM) | evaluation-protocol | [Jiang2026UniRM](https://doi.org/10.1109/JSAC.2025.3640150) | CreateDataset.py; calMetrics.py | unclear-license | not established | 23d03510b7 | [JSON](json/UNI-E.json)

## What the records establish

**DAT-C** (public listing). Train on sparse planar maps or transmitter and scene inputs. Implementation cites the exact DOI and includes requirements; external datasets have separate terms.

**DAT-E** (public listing). Filter by height code and inspect the selected file group. The h2 branch requests index 2 for training and test; archive exact file lists from each shuffle.

**RLAM-C** (public listing). Expert and router training. Depends on external SpectrumNet material and configured checkpoints.

**RLAM-E** (public listing). Height-specific test and sampling routine. Mixed array: 50 free cells across layers, fast=True bypasses point cloud; selection uses sparse support, final MSE uses full outputs; paper masks unverified.

**SNET-D** (public listing). Terrain-specific map archives. Full collection linked separately; investigate exact version before replay.

**UNI-C** (public listing). Pretraining and prompt tuning. Two stages and external data; no weights inferred.

**UNI-E** (public listing). Group split and metric implementation. Source functions inspected; exact file order for a published run unverified.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
