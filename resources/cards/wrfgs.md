# WRF-GS+

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Static and dynamic spatial spectra.

**Group by.** Camera pose and scene.

**Test.** Example folder and training-time evaluation.

**Limit.** Small check set; review module notices and do not infer full experiments.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[WRF-C](https://github.com/wenchaozheng/WRF-GSplus) | code | [Wen2026WRFGS](https://doi.org/10.1109/TWC.2025.3631663) | train.py | restricted | MIT root; train.py header specifies non-commercial research and evaluation | e564f31844 | [JSON](json/WRF-C.json)
[WRF-D](https://github.com/wenchaozheng/WRF-GSplus) | dataset | [Wen2026WRFGS](https://doi.org/10.1109/TWC.2025.3631663) | data_test200 | unclear-license | sample terms not established separately | e564f31844 | [JSON](json/WRF-D.json)
[WRF-E](https://github.com/wenchaozheng/WRF-GSplus) | evaluation-protocol | [Wen2026WRFGS](https://doi.org/10.1109/TWC.2025.3631663) | train.py evaluation loop | restricted | MIT root; train.py header specifies non-commercial research and evaluation | e564f31844 | [JSON](json/WRF-E.json)

## What the records establish

**WRF-C** (public listing). Enhanced WRF-GS+ implementation. Paper DOI in README; environment file supplied.

**WRF-D** (public listing). Small verification subset. Author distinguishes example from further datasets.

**WRF-E** (public listing). Training-time validation routine. Test camera L1 and PSNR routine inspected; exact split unverified.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
