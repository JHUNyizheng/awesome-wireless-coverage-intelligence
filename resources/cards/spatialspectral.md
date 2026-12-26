# Spatial loss fields and spectral factors

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** Two spatial dimensions and frequency, with optional quantization.

**Group by.** SLF generator settings, measurement fraction and quantizer.

**Test.** Inspect per-instance fitting and the loss transform.

**Limit.** Shared simulator and compatible tasks do not imply identical input files or a common checkpoint.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[QC-A](https://github.com/XiaoFuLab/Quantized-Radio-Map-Estimation-BTD-and-DGM) | demo | [Timilsina2024QuantizedRME](https://doi.org/10.1109/TSP.2023.3336179) | demo.ipynb | unclear-license | no project grant identified | dabb13c4ad | [JSON](json/QC-A.json)
[QC-C](https://github.com/XiaoFuLab/Quantized-Radio-Map-Estimation-BTD-and-DGM) | code | [Timilsina2024QuantizedRME](https://doi.org/10.1109/TSP.2023.3336179) | train_gan.py; quantization_model_log.py | unclear-license | no project grant identified | dabb13c4ad | [JSON](json/QC-C.json)
[QC-E](https://github.com/XiaoFuLab/Quantized-Radio-Map-Estimation-BTD-and-DGM) | evaluation-protocol | [Timilsina2024QuantizedRME](https://doi.org/10.1109/TSP.2023.3336179) | demo.ipynb; quantization_model_log.py | unclear-license | no project grant identified | dabb13c4ad | [JSON](json/QC-E.json)
[SLF-C](https://github.com/XiaoFuLab/Radio-map-simulator) | code | [Timilsina2024QuantizedRME](https://doi.org/10.1109/TSP.2023.3336179) | generate_radio_map.py | unclear-license | no project grant identified | dfbe1d03ef | [JSON](json/SLF-C.json)
[UNN-A](https://github.com/XiaoFuLab/Radio-Map-Estimation-Untrained-Neural-Network) | demo | [Timilsina2025DomainFactoredUDP](https://doi.org/10.1109/LSP.2025.3599714) | demo_UNN.ipynb | unclear-license | no project grant identified | ba40199033 | [JSON](json/UNN-A.json)
[UNN-C](https://github.com/XiaoFuLab/Radio-Map-Estimation-Untrained-Neural-Network) | code | [Timilsina2025DomainFactoredUDP](https://doi.org/10.1109/LSP.2025.3599714) | network.py; CostFunction.py | unclear-license | no project grant identified | ba40199033 | [JSON](json/UNN-C.json)
[UNN-D](https://github.com/XiaoFuLab/Radio-Map-Estimation-Untrained-Neural-Network) | dataset | [Timilsina2025DomainFactoredUDP](https://doi.org/10.1109/LSP.2025.3599714) | sample_data/10.mat | unclear-license | sample terms not established | ba40199033 | [JSON](json/UNN-D.json)
[UNN-E](https://github.com/XiaoFuLab/Radio-Map-Estimation-Untrained-Neural-Network) | evaluation-protocol | [Timilsina2025DomainFactoredUDP](https://doi.org/10.1109/LSP.2025.3599714) | demo_UNN.ipynb | unclear-license | no project grant identified | ba40199033 | [JSON](json/UNN-E.json)

## What the records establish

**QC-A** (public listing). Local optimization notebook. The README explicitly excludes large MAT files and model states; a path string is not a weight release.

**QC-C** (public listing). Quantized observations with tensor or generator priors. Training and inference dimensions differ; separate a new fit from a supplied state.

**QC-E** (public listing). Compare estimates and the reference in a log transform. The notebook invokes NMSE_LOG; retain the quantizer and input file for a comparison.

**SLF-C** (public listing). Generate fresh synthetic spatial loss fields and spectra. Both project READMEs link this tool; the third index represents frequency.

**UNN-A** (public listing). Local notebook for instance-specific tensor recovery. Set the input path to the sample folder before use; default filename alone names no full split.

**UNN-C** (public listing). Fit an untrained decoder for one observation pattern. Check adapted decoder dependencies separately.

**UNN-D** (public listing). One sample map tensor for a worked example. The single demonstration case is not a collection of independent test sites.

**UNN-E** (public listing). SSIM comparison of fitted fields. The notebook calls compute_ssim for a supplied example; aggregation across trials not established.

Dates are UTC. Source inspection: 2026-12-23. The JSON entries record human-review dates separately. No paper score has been replayed.
