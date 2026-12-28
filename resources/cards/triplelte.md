# Cellular UAV measurements and processing

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** 10 to 130 m AGL; 85 to 205 m above sea level.

**Group by.** Location, altitude datum, filter and cell.

**Test.** Compare spatial partitions before transferring to a new height.

**Limit.** Model on request. Check permission for measurements separately from the software grant.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[TL-C](https://github.com/Mehranbjt/Empirical-3D-Channel-Modeling-for-Cellular-Connected-UAVs) | code | [TripleLayer](https://doi.org/10.1109/OJCOMS.2025.3636915) | Preprocess_uav_lte_geometry.py; preprocess_lte_dataset.py | open | GPL-3.0 (repository software) | 1f9d61e4e9 | [JSON](json/TL-C.json)
[TL-D](https://github.com/Mehranbjt/Empirical-3D-Channel-Modeling-for-Cellular-Connected-UAVs) | dataset | [TripleLayer](https://doi.org/10.1109/OJCOMS.2025.3636915) | DronePaper_Final_Dataset_filtered6 (1).xlsx; raw_dataset.zip | unclear-license | repository GPL-3.0; coverage of field records unconfirmed | 1f9d61e4e9 | [JSON](json/TL-D.json)
[TL-M](https://github.com/Mehranbjt/Empirical-3D-Channel-Modeling-for-Cellular-Connected-UAVs) | model | [TripleLayer](https://doi.org/10.1109/OJCOMS.2025.3636915) | Triple-layer ML model (README) | restricted | author request | 1f9d61e4e9 | [JSON](json/TL-M.json)

## What the records establish

**TL-C** (public listing). Geometry extraction and data preparation. Script names are case sensitive. The repository does not establish a full training run.

**TL-D** (public listing). Filtered spatial measurements and raw archive listing. Confirm which filtering and location split were used before comparing scores.

**TL-M** (contact). Request route for the model. No weights obtained or verified. A request route is not a download.

Dates are UTC. Source inspection: 2026-12-28. The JSON entries record human-review dates separately. No paper score has been replayed.
