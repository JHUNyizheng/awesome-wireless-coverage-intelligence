# Receiver height: from flight levels to reported errors

[Study by study](height_tests.md) · [Selected experiments](height_evidence.csv) · [All numeric rows](height_results.csv) · [Count table](height_counts.csv) · [Dataset terms](dataset_terms.csv)

The bands follow the deployment ranges in T/SHV2X 5–2025, Sec. 7.2.3 and Table 8. They serve as reporting intervals, not airspace rules or propagation boundaries. Use local height above ground (AGL) when documented. The ledger preserves simulated, reported, nominal and take-off heights separately. A nominal bin is a reading aid, not proof of local AGL. Only explicitly identified terrestrial reference planes are separated from the lower band. The focal range ends at 600 m.

## What was reported separately by height?

Interval | Error | SSIM | PSNR gain | Estimation works | Service coverage
--- | ---: | ---: | ---: | ---: | ---:
Terrestrial reference (1.5 m) | 8 | 0 | 0 | 2 | 0
Lower [0, 120) m | 29 | 1 | 0 | 3 | 2
Middle [120, 300) m | 14 | 1 | 0 | 4 | 2
Upper [300, 600] m | 0 | 0 | 1 | 1 | 2

One row is one transcribed value. A study may supply many rows and appear in several intervals. The work counts cannot be summed. The denominator is a selection of comparisons, not all experiments in the cited literature. The paper-level index covers all cited records.

Of 93 rows, 54 describe height-specific estimation and six give service coverage. The other 33 have no separate height assignment here. The 54 include 51 error values, two SSIM values and one relative PSNR gain. The latter is a preprint comparison at nominal 400 m. It is not an absolute prediction error. The two SSIM rows occur at 108 and 200 m.

Only SN-H, LAM-ABL, LAM-100, BD, XL-I, XL-R, GZ, CN-35 and the explicit 400 m contrast in TR use a height axis here. For example, the 10 in RD3 denotes a sampling condition, not 10 m.

## What did the aircraft or simulator actually sample?

The following examples were selected to contrast acquisition, fitting, evaluation and communication use. Each line is a distinct experiment or source facet. Missing entries are unconfirmed or inapplicable. Numeric level lists in the CSV are selected discrete levels only; ranges appear in the source-support text. A plotted plane does not establish measured support or a separate score.

Experiment | Receiver support | Test information | Query or observation | Limit
--- | --- | --- | --- | ---
[Fyn](https://doi.org/10.1109/LWC.2017.2710045) | Car at 1.5 m; flights at 15, 30, 60 and 120 m | Observed cells and powers | Flight and road path-loss comparison | Flight origin is the reference; terrain varies. No local AGL assignment.
[Rooftop](https://doi.org/10.1109/WCNC.2018.8377373) | Urban measurements up to 40 m | Received LTE measurements | Roof-level visibility | The result concerns detected cells, not a missing-level test.
[Campus](https://doi.org/10.1109/TVT.2025.3573595) | 4274 measurements, 0 to 50 m; buildings from 6 to 38.6 m | Measured subset; one illustration uses 10 percent | Predicted planes at 1, 15 and 30 m | The kernel errors are not per-plane measurements.
[FlightIQ](https://arxiv.org/abs/2303.01635v1) | Five LTE I/Q flights | Synchronized measurement records | Flight samples | Collection does not specify a benchmark split.
[Kriging](https://arxiv.org/abs/2307.06310v1) | Five LTE I/Q levels | Readings at 30, 50 or 70 m in separate trials | Predict 30 m | Curve only here. Using the 50 m flight excludes 30 m nodes, not necessarily all 30 m information.
[Airframe](https://arxiv.org/abs/2603.10362v1) | Five LTE I/Q flights; other experiments use AFAR or multi-band | Same-level samples for the altitude comparison | Within-plane prediction on each of five flights | Do not read the script defaults as the complete figure protocol.
[Stages](https://arxiv.org/abs/2601.16421v1) | AERPAW LTE I/Q flights | Pooled training, validation and test split | Pooled test points; 30 and 110 m visualized | The two RMSEs pool the flights.
[Extrapolation](https://arxiv.org/abs/2601.16421v1) | Training combinations of 50, 70, 90 and 110 m | Overlap in height varies with the combination | Disjoint points at 90 and 110 m | The single A case tests upward transfer. BCD includes both target heights. Figure curves not digitized.
[LTE](https://arxiv.org/abs/2505.19478v1) | 10 to 130 m above ground; 85 to 205 m above sea level | 2227 test locations in the author version | Link-level KPIs | Location separation does not guarantee unseen altitudes.
[City](https://doi.org/10.3390/s18124311) | LTE and millimeter-wave city model | Base station loads and geometry | Height-dependent SINR and coverage | Site-specific service performance, no reconstruction errors.
[Array](https://arxiv.org/abs/1804.08489v1) | Terminal heights of 1.5, 50, 150 and 300 m | Channel, association and load assumptions | Coverage and serving distance | The station spacing is not a receiver height.
[Route](https://arxiv.org/abs/1912.00021v1) | Allowed flight height 90 to 130 m | Loading and station choice | 125 m map and a route search | A feasible route is not a prediction test.
[SpectrumNet](https://doi.org/10.1109/TCCN.2024.3502492) | Three modeled receiver planes | 50 readings per target plane | All three levels; the 1.5 m plane is the terrestrial comparator | Source-normalized RMSE; terrain and frequency summaries kept separate.
[RadioLAM](https://doi.org/10.1109/JSAC.2026.3677149) | SpectrumNet multilayer inputs | 50 per volume for the ablation; counts per height can vary | Three levels with extra settings at 30 m | Several table cells represent a single plane and shared study.
[Exterior](https://arxiv.org/abs/2607.09778v1) | 20 training levels within 1 to 120 m | Environment conditioning at held-out levels | Six interior and two exterior test planes | A higher numerical height does not imply a measured flight. Extra 150 and 200 m simulations need separate confirmation for file replay.
[Station](https://arxiv.org/abs/2507.14186v1) | Nanchang, three survey areas | Operational parameters for unseen stations | 150 and 500 m illustrated for one station | Station-held-out results pool heights. A plot at 500 m is not a separate 500 m error.
[Lake](https://arxiv.org/abs/2507.14186v1) | Two Xinyue Lake flights at 120 m | First flight with original settings; second scored twice | Maximum beam and cell power on a 10 m grid | Only the second flight supports the paired configuration contrast.
[Ganzhou](https://arxiv.org/abs/2507.14186v1) | Transfer to 60 stations in a different city | Route measurements after equipment change | Network SS-RSRP at 150 m | Multiple factors change. This is not a controlled height contrast.
[Tether](https://doi.org/10.1016/j.comnet.2026.112509) | Raleigh urban and rural monitoring campaigns | One rural record includes a long 300 m dwell | Occupancy by frequency and height | Dwell time and horizontal sampling are separate. Only the named campaign is marked.
[Carriers](https://doi.org/10.11959/j.issn.1000-0801.2025098) | 3.5 GHz co-channel and inter-frequency flight trials | Flights by height and configuration | Source-defined mean service coverage | Service outcome, no estimator, no pooling with dB or normalized errors.
[Corridor](https://doi.org/10.1109/OJVT.2025.3551209) | eVTOLs follow 300 m corridors | Reference airborne station altitude 500 m | Reference users at 300 m; separate sweep of user altitude in Fig. 5 | Do not assign transmitter altitude to the aircraft receiver.
[Twin](https://arxiv.org/abs/2604.17781v1) | Six upward-facing cells; flight path tested in blocks | 70/30 along track, three shifted blocks | RMSE pooled on route segments | Do not assign this aggregate to a single height or infer the exact folds from the public CSV.
[Before](https://github.com/ycw671/LACN-Dataset) | 4184 rows at four nominal heights | Common 20 m cells and recorded points | Serving SS-RSRP and SS-SINR over four levels | Not a model validation. Nominal levels group nearby logged values.
[Rotation](https://arxiv.org/abs/2610.41786v1) | LACN-Before as described by the authors | Hold one layer out of a third region; three rotations | Aggregate NMSE and relative PSNR at 400 m | 9290 reported evaluation points do not identify unique locations. Zero building channel; not a global height holdout.

See [protocol descriptions](benchmark_performance_disclosure.csv), [components](artifact_availability_ledger.csv) and [the replay guide](../tutorials/reproducibility_protocol.md).

## Which materials are linked to those 54 estimation values?

Interval | Values | All linked terms open | All unclear | All restricted | Mixed terms | No match
--- | ---: | ---: | ---: | ---: | ---: | ---:
ground reference | 8 | 0 | 8 | 0 | 0 | 0
lower | 30 | 0 | 30 | 0 | 0 | 0
middle | 15 | 0 | 11 | 0 | 0 | 4
upper | 1 | 0 | 0 | 1 | 0 | 0
Total | 54 | 0 | 49 | 1 | 0 | 4

The join uses the material IDs of each protocol, not every component in a benchmark family. The 39 SpectrumNet and 10 BDFlow values link only to items whose terms are unclear. Four results from Li et al. have no matched material in this index. The 400 m gain links to two restricted datasets. No status implies that a score was independently reproduced. An unmatched record does not rule out another release. Check the original provider for current terms.

The 54 rows represent five studies. Components and experiments repeat across rows. For example, AIR-IQ has an explicit grant, but the two TransfoREM values here pool test heights and do not contribute to the 54. The complete publication and component counts use separate denominators.
