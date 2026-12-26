# PMNet city transfer

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Urban outdoor path loss on a map.

**Group by.** Site, propagation setup and fine-tuning source.

**Test.** Distinguish direct prediction from a target-city fit.

**Limit.** Separate the released city models from the Istanbul challenge entry.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[PM-C](https://github.com/abman23/pmnet) | code | [Lee2024ScalablePathlossMap](https://doi.org/10.1109/TWC.2024.3457431) | train.py; train.sh | open | MIT; project software only | a0e0c5926d | [JSON](json/PM-C.json)
[PM-D](https://github.com/abman23/pmnet) | dataset | [Lee2024ScalablePathlossMap](https://doi.org/10.1109/TWC.2024.3457431) | README dataset links 1-5 | unclear-license | MIT for software; linked data not covered here | a0e0c5926d | [JSON](json/PM-D.json)
[PM-E](https://github.com/abman23/pmnet) | evaluation-protocol | [Lee2024ScalablePathlossMap](https://doi.org/10.1109/TWC.2024.3457431) | eval.py; eval.sh | open | MIT; project scripts | a0e0c5926d | [JSON](json/PM-E.json)
[PM-M](https://github.com/abman23/pmnet) | model | [Lee2024ScalablePathlossMap](https://doi.org/10.1109/TWC.2024.3457431) | README checkpoint links 1-5 | unclear-license | external checkpoint terms not established | a0e0c5926d | [JSON](json/PM-M.json)

## What the records establish

**PM-C** (public listing). Path loss model training and transfer. README identifies the TWC article as well as follow-up studies.

**PM-D** (public listing). Ray-traced maps across the listed sites. USC, UCLA, Boston, upgraded USC and rural links; deployment and version vary.

**PM-E** (public listing). Testing on city maps with a selected model. RMSE call and configuration-dependent test loader; script requires CUDA and compatible utilities.

**PM-M** (public listing). Checkpoint collection for direct and fine-tuned models. Five entries refer to different scale factors or cities; no published run matched.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
