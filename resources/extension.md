# Receiver-height evidence: v0.4.0

[All 16 additions](extension_audit.csv) · [182-reference crosswalk](reference_crosswalk.csv) · [42 experiment descriptions](height_evidence.csv) · [Publication links](publication_artifact_alignment.csv)

## How to follow a paper

Use the reference number in the crosswalk to find the key and DOI. In the extension audit, the locator identifies the source section used. Look up each material ID in the [component ledger](artifact_availability_ledger.csv). The [association records](relationships.csv) explain why the same artifact can support several works. A paper association and a score-specific input are separate decisions.

- **Agile [142].** The [article](https://doi.org/10.1109/IOTM.002.2200023) cites [version 2 of the Zenodo deposit](https://doi.org/10.5281/zenodo.5533431) in reference 14. Its two scenario archives represent one dataset, [AGILE-D](cards/agile5g.md). Treat beam measurements at 33 m separately from the operator study. No fixed evaluation split follows from the file list.
- **PIFE [138].** The [article](https://doi.org/10.3390/math14081399) describes how to request the data. [PIFE-D](cards/macaopife.md) uses that DOI for the request procedure, with no separate dataset identifier confirmed. The two Table 4 errors use the same withheld 120 m level. The source labels MAE in dBm; the survey expresses the magnitude of a difference between two dBm readings in dB. The numbers are unchanged.
- **AirAntenna [134].** The [author manuscript](https://arxiv.org/abs/2307.12515v2) identifies the LTE data and scripts on p. 1 and auxiliary antenna data in reference 19. Retain [AIR-IQ](https://doi.org/10.21227/0p43-0d72) and [AIR-PAT](https://doi.org/10.21227/mma2-0t93). The [LTE processing entry](https://aerpaw.org/dataset/april-2022-lte-i-q-measurements-at-multiple-uav-heights/) and [antenna plotting example](https://aerpaw.org/dataset/3d-antenna-radiation-pattern-measurement/) have separate code IDs, AIR-IQC and AIR-PC. Check software permission separately. The latter is an auxiliary utility; its presence does not show which script produced a published curve. The [sensing implementation](cards/aerpaw.md) is a separate release.

No study-specific model, demo or evaluation package was verified for the 16 additions. For 13 works the audit did not match any research component. In particular, [ASLTest v2](https://arxiv.org/abs/2605.27755v2) omits the repository reference pending acceptance. The VHF and Cleveland entries use abstracts only. A general-purpose tool, a printed table or an intention to release does not establish availability. Empty human-review fields denote pending confirmation.

## Which results changed?

The [100 numerical comparisons](reported_values.csv) retain the 93 earlier row IDs and add seven observations. MAC adds two test errors, OUT two simulated outage rates, TR two pooled RMSEs, and PARK one pooled profile error. Only the MAC pair increases the number of height-specific estimates. The [protocol descriptions](benchmark_performance_disclosure.csv) specify the comparison population and measurement unit.

[Figure 7d](calibration.csv) separately uses 16 differences of mean SINR at four radii and four heights, with signs as printed in [Table 2](https://doi.org/10.11959/j.issn.1000-0801.2025051). The table and article text disagree on the second radius, so its entire column is omitted. The survey makes no assumption about the subtraction order or independence from calibration.

Recompute the totals with `python scripts/summarize.py`. The [per-height table](height_counts.csv) includes ground references. Family tests count categories listed across a family. They do not certify that the files are compatible, licensed for a particular use or sufficient for score replay.
