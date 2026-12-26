# First outdoor path loss challenge

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** 3D geometry with planar 1.5 m receivers.

**Group by.** City and layout.

**Test.** Istanbul test uses building pixels in full area divisor.

**Limit.** Training data link is not evidence of identical evaluation files.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[CONT-D](https://radiomapchallenge.github.io/dataset.html) | dataset | [Yapar2024PathlossChallengeOverview](https://doi.org/10.1109/OJSP.2024.3419563) | Dataset | unclear-license | project page links external archive; inspect terms | ICASSP 2023; organizer page | [JSON](json/CONT-D.json)
[REM-C](https://github.com/YNUniversityCQ/REM-NET) | code | [Chen2026REMNetPlus](https://doi.org/10.1109/TVT.2025.3623917) | train.py | unclear-license | not established | 966f5320eb | [JSON](json/REM-C.json)
[REM-E](https://github.com/YNUniversityCQ/REM-NET) | evaluation-protocol | [Chen2026REMNetPlus](https://doi.org/10.1109/TVT.2025.3623917) | test.py | unclear-license | not established | 966f5320eb | [JSON](json/REM-E.json)

## What the records establish

**CONT-D** (public listing). RadioMap3DSeer training data. Organizer links DataPort and alternative mirror; Istanbul evaluation data are separate.

**REM-C** (public listing). Planar prediction with building and transmitter heights. Separate settings for additional propagation channel.

**REM-E** (public listing). Evaluation routine. Expects a local Deep_AE.pt; loss aggregates over channel axis then averages; check shape.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
