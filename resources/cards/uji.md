# Measured indoor interpolation and positioning

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Office reference grid and off-grid evaluation points.

**Group by.** Reference position, scenario and test point.

**Test.** Compare fingerprint interpolation and k-nearest-neighbor localization.

**Limit.** Do not derive an unseen-floor test from the indoor scenario partitions.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[UJI-C](https://gitlab.com/tbravenec/rminterpolations) | code | [Bravenec2023InterpolationIndoorPositioning](https://doi.org/10.1109/JSEN.2023.3296752) | Data_Analysis/data_helper.py | open | CC0 option in project LICENSE; authored analysis only | 05cb595008 | [JSON](json/UJI-C.json)
[UJI-D](https://zenodo.org/records/7193602) | dataset | [Bravenec2023InterpolationIndoorPositioning](https://doi.org/10.1109/JSEN.2023.3296752) | UJI_REM_Interpolation.zip; Data_Scenarios | open | CC BY 4.0 | 10.5281/zenodo.7193602 | [JSON](json/UJI-D.json)
[UJI-E](https://gitlab.com/tbravenec/rminterpolations) | evaluation-protocol | [Bravenec2023InterpolationIndoorPositioning](https://doi.org/10.1109/JSEN.2023.3296752) | Data_Analysis/data_knn.py | open | CC0 option in project LICENSE; authored analysis only | 05cb595008 | [JSON](json/UJI-E.json)

## What the records establish

**UJI-C** (public listing). Read processed maps and examine derived features. Analysis scripts linked to the interpolation article; unrelated utilities excluded.

**UJI-D** (public listing). Processed indoor reference and evaluation positions. 14 training and evaluation scenarios; consult only the processed signal records for positioning.

**UJI-E** (public listing). Nearest-neighbor localization using interpolation scenarios. README describes mean and median error comparisons; preserve the original scenario pairing.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
