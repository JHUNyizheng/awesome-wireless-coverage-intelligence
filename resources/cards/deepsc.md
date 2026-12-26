# Deep spectrum cartography

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Two spatial dimensions and a frequency index.

**Group by.** Simulation, emitter and measurement mask.

**Test.** A shared support mask serves two reconstruction routines.

**Limit.** The selected slab is a frequency slice; the demo alone supplies no fixed evaluation partition.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[DSC-A](https://github.com/shresthasagar/Deep-SC) | demo | [DeepTensor](https://doi.org/10.1109/TSP.2022.3145190) | experiments/demo.m | unclear-license | no project grant identified | 5a00744cd1 | [JSON](json/DSC-A.json)
[DSC-C](https://github.com/shresthasagar/Deep-SC) | code | [DeepTensor](https://doi.org/10.1109/TSP.2022.3145190) | deep_prior/generate_data/generate_slf.m | unclear-license | no project grant identified | 5a00744cd1 | [JSON](json/DSC-C.json)

## What the records establish

**DSC-A** (public listing). Local comparison of two reconstructed spectrum slices. MATLAB demo uses a random tenth of positions and displays one frequency slice; no fixed score replay.

**DSC-C** (public listing). Spatial loss generator and learned priors. Generator and external Tensorlab requirement identified.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
