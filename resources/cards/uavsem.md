# UAV links and virtual obstacles

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Sampled UAV heights and an output plane.

**Group by.** User, frequency, UAV location and altitude.

**Test.** The default 2.5 GHz example uses 50 to 120 m for sampling and targets 50 m.

**Limit.** This target is among the sampled levels; do not conflate with the separate 5.9 GHz archive.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[SEM-A](https://github.com/6wj/radiomap-uav) | demo | [Liu2023UAVSemantics](https://doi.org/10.1109/TWC.2023.3241845) | main_a.m; main_b.m | unclear-license | MIT named in README; linked LICENSE absent at pinned revision | abc61e18c6 | [JSON](json/SEM-A.json)
[SEM-C](https://github.com/6wj/radiomap-uav) | code | [Liu2023UAVSemantics](https://doi.org/10.1109/TWC.2023.3241845) | generateData.m; Sub | unclear-license | MIT named in README; linked LICENSE absent at pinned revision | abc61e18c6 | [JSON](json/SEM-C.json)
[SEM-D](https://github.com/6wj/radiomap-uav) | dataset | [Liu2023UAVSemantics](https://doi.org/10.1109/TWC.2023.3241845) | radiomap_shanghai100tx_2.5GHz.mat | unclear-license | dataset grant not established | abc61e18c6 | [JSON](json/SEM-D.json)
[SEM-E](https://github.com/6wj/radiomap-uav) | evaluation-protocol | [Liu2023UAVSemantics](https://doi.org/10.1109/TWC.2023.3241845) | main_b.m | unclear-license | MIT named in README; linked LICENSE absent at pinned revision | abc61e18c6 | [JSON](json/SEM-E.json)

## What the records establish

**SEM-A** (public listing). MATLAB virtual-obstacle example. Local entry points for two settings; no hosted endpoint or tested execution.

**SEM-C** (public listing). Learn virtual obstacles from link samples. The original project title differs from the paper title; author version links this repository directly.

**SEM-D** (public listing). Building maps and simulated link arrays. Paper footnote 4 points to this release; main_b.m selects 2.5 GHz; distinct from the 5.9 GHz archive.

**SEM-E** (public listing). MAE and MSE on a selected aerial plane. Samples at 50 through 120 m include the 50 m query level; inspect the realized sampling indices.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
