# Aerial base station placement

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Airborne transmitter serving ground terminals.

**Group by.** Channel map and ground terminal set.

**Test.** Simulation IDs 1003 and 1004 for Figs. 3 and 4.

**Limit.** GSim and compiled utilities are separate dependencies.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[ABS-C](https://github.com/uiano/ABS_placement_via_propagation_maps) | code | [Romero2024AerialBSRadioMaps](https://doi.org/10.1109/TCOMM.2024.3383111) | run_experiment.py | open | MIT; submodules separate | d6ac9a130f | [JSON](json/ABS-C.json)
[ABS-D](https://github.com/uiano/ABS_placement_via_propagation_maps) | dataset | [Romero2024AerialBSRadioMaps](https://doi.org/10.1109/TCOMM.2024.3383111) | data/ | unclear-license | MIT software; data scope not established | d6ac9a130f | [JSON](json/ABS-D.json)
[ABS-E](https://github.com/uiano/ABS_placement_via_propagation_maps) | evaluation-protocol | [Romero2024AerialBSRadioMaps](https://doi.org/10.1109/TCOMM.2024.3383111) | experiments/jpaper_experiments.py | open | MIT; submodules separate | d6ac9a130f | [JSON](json/ABS-E.json)

## What the records establish

**ABS-C** (public listing). Airborne transmitter placement simulations. Requires GSim submodule and compiled grid utilities.

**ABS-D** (public listing). Placement data directory. Data path identified only; verify required channel files and terms.

**ABS-E** (public listing). Figure-specific simulated placement experiments. README figure mapping agrees with experiment functions 1003 and 1004.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
