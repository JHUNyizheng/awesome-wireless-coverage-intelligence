# Radio3DMix

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** 20 height slices at 1 m resolution in the default generator.

**Group by.** Building tile, coefficients and transmitter realization.

**Test.** Separate a new layout from another realization of the same layout.

**Limit.** Inputs, generator and planar weight pointers only; no precomputed full field or matched 3D score replay.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[MIX-C](https://github.com/JunshenChenJason/Radio3DMix) | code | [RadioGen3D](https://doi.org/10.1109/TVT.2026.3724160) | Fitting_Test_Fast.py | unclear-license | no applicable source grant located | 8496fa3f38 | [JSON](json/MIX-C.json)
[MIX-D](https://github.com/JunshenChenJason/Radio3DMix) | dataset | [RadioGen3D](https://doi.org/10.1109/TVT.2026.3724160) | data/Beijing_Dataset/BJ_256_png/ | unclear-license | no explicit terms identified for the source tiles | 8496fa3f38 | [JSON](json/MIX-D.json)
[MIX-M](https://github.com/JunshenChenJason/Radio3DMix) | model | [RadioGen3D](https://doi.org/10.1109/TVT.2026.3724160) | models/Trained_Model_FirstU.pt and Trained_Model_SecondU.pt | unclear-license | terms for upstream states not established | 8496fa3f38 | [JSON](json/MIX-M.json)

## What the records establish

**MIX-C** (public listing). Generate synthetic 3D maps from the environment tiles and planar model. Default seed 6. An existing CSV can supply transmitter locations. Requirements name packages without fixed versions..

**MIX-D** (public listing). Environment inputs to data synthesis. Two example raster paths responded. The full synthetic radio array must be generated separately..

**MIX-M** (public listing). 2D RadioUNet input to synthesis only. Two Git LFS pointer entries; wrapper defaults to SecondU. Neither payload nor a trained 3D predictor was verified..

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
