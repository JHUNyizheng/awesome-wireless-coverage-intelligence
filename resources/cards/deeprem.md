# DeepREM

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Planar RSRP and serving cell.

**Group by.** City and map.

**Test.** One Barranquilla map independently inspected.

**Limit.** The local application is not an exact published test pipeline.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[DREM-A](https://gitlab.com/andreajohanacv/deeprem) | demo | [ChavesVillota2023DeepREM](https://doi.org/10.1109/ACCESS.2023.3277248) | DLTestmain2.py | unclear-license | not established for GitLab files | 8b960e24c6 | [JSON](json/DREM-A.json)
[DREM-D](https://zenodo.org/records/7839447) | dataset | [ChavesVillota2023DeepREM](https://doi.org/10.1109/ACCESS.2023.3277248) | TestRSRPDataset.zip | open | CC BY 4.0 | 10.5281/zenodo.7839447 | [JSON](json/DREM-D.json)
[DREM-M](https://gitlab.com/andreajohanacv/deeprem) | model | [ChavesVillota2023DeepREM](https://doi.org/10.1109/ACCESS.2023.3277248) | Models/*.h5 | unclear-license | not established for GitLab files | 8b960e24c6 | [JSON](json/DREM-M.json)

## What the records establish

**DREM-A** (public listing). Local Streamlit application. Entry point and requirements listed; not a verified live service.

**DREM-D** (public archive read). Simulated urban RSRP and serving-cell labels. Test archive MD5 verified; first Barranquilla field read; source model scores not replayed.

**DREM-M** (public listing). Four model files for two targets. Models directory listed; no weight loaded.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
