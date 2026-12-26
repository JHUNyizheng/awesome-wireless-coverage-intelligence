# Height tests on a city block

Say which endpoint moves. For receiver height h, keep a record of heights available to pretraining, validation, site calibration, adaptation and test-time conditioning. A terrain model and measured radio labels are different inputs.

Claim | Evidence allowed | Holdout needed
---|---|---
In-plane interpolation | Other observations on h at the test site | Point, patch or route; specify the spatial buffer
Local missing layer | Other sites can contain h; other local levels can be measured | Remove every local radio value at h, including calibration
Unseen interior height | Training levels bracket h | Remove h from all fitting and local inputs
Extrapolation above training | Training heights below h | For a claim beyond all observations, keep local readings below h too
Site or frequency transfer | Fixed receiver levels possible | Register a second axis of change; specify the accompanying height condition

1. Group by site, source layout, transmitter and carrier before making tiles or drawing sensors. Preserve file order or store the membership list.
2. Record height datum, resolution, ground reference, obstacle mask, beam, signal units and averaging convention.
3. Freeze each mask or ordered list of flight points. Separate calibration cost and new measurements. For simulated target-height inputs say where they entered.
4. Report valid receivers, anchors, scored receivers and unsupported targets. Provide both a matched-support error and the fraction served.
5. Show per-height sample counts and errors. Distinguish a mean of route RMSEs from pooled RMSE. Use route or site as the resampling unit when observations share a pass.
6. For a decision outcome record the SINR threshold, duration below threshold and serving policy. Keep the evaluation route independent of the survey policy.

[Actual test records](../resources/benchmark_performance_disclosure.csv) · [Local measurement example](../resources/cards/lacn.md)
