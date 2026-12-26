# Geospatial beam index prediction

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** A beam index for each receiver pixel.

**Group by.** Layout, station and beam codebook.

**Test.** Apply a chosen checkpoint and configuration to test maps.

**Limit.** Ratios among candidate beams depend on codebooks; labels differ from directional path loss.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[BEAM-C](https://github.com/fabja19/beam_index_prediction) | code | [Jaensch2026BeamIndexMap](https://doi.org/10.1109/LWC.2026.3657504) | main_cli.py; conda_env | open | MIT for project code | a776d5790f | [JSON](json/BEAM-C.json)
[BEAM-D](https://zenodo.org/records/17290206) | dataset | [Jaensch2026BeamIndexMap](https://doi.org/10.1109/LWC.2026.3657504) | effective_channel_tensors.zip; gis.zip | open | CC BY 4.0 | 10.5281/zenodo.17290206 | [JSON](json/BEAM-D.json)
[BEAM-E](https://github.com/fabja19/beam_index_prediction) | evaluation-protocol | [Jaensch2026BeamIndexMap](https://doi.org/10.1109/LWC.2026.3657504) | main_cli.py test; configs | open | MIT for project scripts | a776d5790f | [JSON](json/BEAM-E.json)
[BEAM-M](https://zenodo.org/records/17290206) | model | [Jaensch2026BeamIndexMap](https://doi.org/10.1109/LWC.2026.3657504) | model_ckpt.zip | open | CC BY 4.0 | 10.5281/zenodo.17290206 | [JSON](json/BEAM-M.json)

## What the records establish

**BEAM-C** (public listing). Beam-index prediction from image or geographic inputs. DOI, environment and training configuration are listed.

**BEAM-D** (public listing). Geospatial inputs and beam-index targets. The record cites the beam paper and gives channel tensors plus scene files; separate from directional path-loss maps.

**BEAM-E** (public listing). Test or predict with a checkpoint and configuration. Keep test, prediction, and fit commands distinct; select matching codebook and environment.

**BEAM-M** (public listing). A selected beam predictor with configuration. Archive manifest names model_ckpt.zip; the text uses a longer filename; weights not loaded.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
