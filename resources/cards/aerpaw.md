# AERPAW LTE flights and sensing experiments

[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)

**Receiver support.** 30 to 110 m for LTE; separate rover, bandwidth and calibration inputs.

**Group by.** Campaign, flight, antenna configuration and support mask.

**Test.** Distinguish interpolation at a measured level from borrowing a different flight.

**Limit.** Match flight, mask and calibration. Separate the sensing repository from the LTE processing and pattern plotting scripts. Verify software terms independently.

Source | Component | Study | Entry | Status | Terms | Revision | Detail
---|---|---|---|---|---|---|---
[AIR-AFAR](https://doi.org/10.5061/dryad.18931zd4g) | dataset | [AirSensing](https://doi.org/10.1109/JSEN.2026.3696969) | Find-a-Rover, December 2023 | open | CC0-1.0 | 10.5061/dryad.18931zd4g v7 | [JSON](json/AIR-AFAR.json)
[AIR-C](https://github.com/MPACT-Lab/uav-spectrum-sensing-insights) | code | [AirSensing](https://doi.org/10.1109/JSEN.2026.3696969) | data_gen/LTE_dataset/data_gener_lte_sensors.m; corr_prof/threed_corr_gen_ok_sk.m | open | MIT (explicit README statement for code) | 2e4c305e04 | [JSON](json/AIR-C.json)
[AIR-E](https://github.com/MPACT-Lab/uav-spectrum-sensing-insights) | evaluation-protocol | [AirSensing](https://doi.org/10.1109/JSEN.2026.3696969) | kriging/kriging_ordinary.m; REM_performance_across_altitude.m | open | MIT (explicit README statement for code) | 2e4c305e04 | [JSON](json/AIR-E.json)
[AIR-IQ](https://doi.org/10.21227/0p43-0d72) | dataset | [UAVIQ](https://doi.org/10.1109/MCOM.005.2200784) | LTE I/Q measurements, Five flight levels | open | CC-BY-4.0 | 10.21227/0p43-0d72 (record; file version unspecified) | [JSON](json/AIR-IQ.json)
[AIR-IQC](https://aerpaw.org/dataset/april-2022-lte-i-q-measurements-at-multiple-uav-heights/) | code | [AirAntenna](https://doi.org/10.1109/OJAP.2023.3322145) | LTE I/Q processing scripts | unclear-license | No separate software terms verified; dataset grant not assumed | Unversioned script listing for 10.21227/0p43-0d72 | [JSON](json/AIR-IQC.json)
[AIR-MB](https://doi.org/10.5061/dryad.2z34tmpvv) | dataset | [AirSensing](https://doi.org/10.1109/JSEN.2026.3696969) | AERPAW UAV signal data at varying altitudes and sampling rates | open | CC0-1.0 | 10.5061/dryad.2z34tmpvv v7 | [JSON](json/AIR-MB.json)
[AIR-PAT](https://doi.org/10.21227/mma2-0t93) | dataset | [AirSensing](https://doi.org/10.1109/JSEN.2026.3696969) | 3D antenna pattern measurements | open | CC-BY-4.0 | 10.21227/mma2-0t93 (record; file version unspecified) | [JSON](json/AIR-PAT.json)
[AIR-PC](https://aerpaw.org/dataset/3d-antenna-radiation-pattern-measurement/) | code | [AirAntenna](https://doi.org/10.1109/OJAP.2023.3322145) | radiation_plot_AERPAW.m | unclear-license | No separate software terms verified; dataset grant not assumed | Unversioned script listing for 10.21227/mma2-0t93 | [JSON](json/AIR-PC.json)

## What the records establish

**AIR-AFAR** (public listing). UAV receiver and rover transmitter; use the measured subset. The archive also covers a challenge. Distinguish the individual campaigns used in Fig. 5.

**AIR-C** (public listing). Preprocessing and estimation of spatial correlation. The inspected folder is corr_prof, not the README spelling corr_profile. Supply separate inputs. No standalone license text located.

**AIR-E** (public listing). Random sampling loop and a separate figure reader. The plotting script loads stored results. Check sample counts and random indices before recomputing; code grant excludes unrelated data.

**AIR-IQ** (public listing). Flight signals and positions for RSRP estimation. Check DataPort access and time alignment. Article reuse does not identify exact sample indices.

**AIR-IQC** (public listing). LTE processing and analysis in MATLAB. Maeng et al. refer to MATLAB scripts in ref. 1. Check script versions and toolbox dependencies; no end-to-end replay verified.

**AIR-MB** (public listing). Bandwidth comparisons at stated heights. Keep flight, sample rate and bandwidth tied to each record.

**AIR-PAT** (public listing). Auxiliary antenna calibration. Laboratory patterns are not in-flight RSRP targets.

**AIR-PC** (public listing). Visualize measured antenna patterns for calibration. Ancillary plotting utility associated with ref. 19. It does not reproduce the localization study.

Dates are UTC. Source inspection: 2026-12-28. The JSON entries record human-review dates separately. No paper score has been replayed.
