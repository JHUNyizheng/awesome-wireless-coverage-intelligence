# BRATLab Radiomap Data

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Five-band urban simulations.

**Group by.** Map and transmitter.

**Test.** Reused in two-stage correction and in WiFi-Diffusion.

**Limit.** The exact preprocessing, chosen bands and subsets need separate confirmation.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[BRAT-C](https://github.com/BRATLab-UCD/Radiomap-Data) | code | [Zhang2024RadiomapInpainting](https://doi.org/10.1109/TWC.2024.3360872) | Simulation | open | MIT for project code; proprietary solver excluded | 14c8de7472 | [JSON](json/BRAT-C.json)
[BRAT-D](https://github.com/BRATLab-UCD/Radiomap-Data) | dataset | [Wang2025TwoStageSparseRME](https://doi.org/10.1109/LWC.2025.3528512) | Coarse Resolution | unclear-license | MIT repository; terms for external archive not established | 14c8de7472 | [JSON](json/BRAT-D.json)
[WIFI-C](https://github.com/liuzhiyuan-pku/WiFi-Diffusion) | code | [Liu2025WiFiDiffusion](https://doi.org/10.1109/JSAC.2025.3584562) | train.py; dataset.py | unclear-license | no project grant identified | 362e9f44e1 | [JSON](json/WIFI-C.json)
[WIFI-E](https://github.com/liuzhiyuan-pku/WiFi-Diffusion) | evaluation-protocol | [Liu2025WiFiDiffusion](https://doi.org/10.1109/JSAC.2025.3584562) | test.py; configs.py | unclear-license | no project grant identified | 362e9f44e1 | [JSON](json/WIFI-E.json)

## What the records establish

**BRAT-C** (public listing). Simulation interface for the radiomap data. Dataset README cites the inpainting article; simulation requires separately licensed WinProp; not the inpainting model.

**BRAT-D** (public listing). Five-band simulated training inputs. Linked from paper only as reused data; adjusted training subsets separate.

**WIFI-C** (public listing). Simulated planar power-map completion. The implementation cites the JSAC DOI and explains crop filtering and data dependencies.

**WIFI-E** (public listing). Evaluate selected maps against the target. MSE, RMSE and NMSE functions are present; exact retained crops and states are required.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
