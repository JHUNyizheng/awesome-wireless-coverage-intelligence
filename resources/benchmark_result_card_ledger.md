# Within-study comparisons

[22 protocols](benchmark_performance_disclosure.csv) · [100 transcribed entries](reported_values.csv) · [Author versions](source_versions.csv)

Match the source key and table, task and setting. A protocol may cover several rows. Values retain the source scale. These are published or preprint comparisons, not independent model replays. Do not rank across different masks, cities, normalization or route weights.

Protocol | Work | Locator | Inputs | Score | Limit
---|---|---|---|---|---
IST | [Yapar2024PathlossChallengeOverview](https://doi.org/10.1109/OJSP.2024.3419563) | Table 2 p.958 | Scene, transmitter and auxiliary features according to entry | Normalized RMSE; building errors zero, denominator retains full area | Separate fine-tuned entry omitted; building heights vary, no receiver-height holdout
SN-H | [Zhang2024SpectrumNet](https://doi.org/10.1109/TCCN.2024.3502492) | Table V p.894 | 50 observations per 128 x 128 plane | Normalized RMSE | Each target layer observed; generalization to unseen heights not tested
SN-T | [Zhang2024SpectrumNet](https://doi.org/10.1109/TCCN.2024.3502492) | Tables VII and VIII pp.895-896 | Sparse sampled field with terrain and building inputs | Normalized RMSE | Membership of individual maps must be verified before paired tests
SN-F | [Zhang2024SpectrumNet](https://doi.org/10.1109/TCCN.2024.3502492) | Table X p.896 | Sampled-field reconstruction | Normalized RMSE and SSIM | Physical dB conversion and task threshold needed
LAM-100 | [Liu2026RadioLAM](https://doi.org/10.1109/JSAC.2026.3677149) | Table III p.4407 | 50 positions per three-layer volume | Mean squared error on source scale | A single ordinary-urban example is a separate comparison
LAM-ABL | [Liu2026RadioLAM](https://doi.org/10.1109/JSAC.2026.3677149) | Table V p.4410 | 50 per volume; generic article setting | MSE; selection gain is off minus on, figure scales by 1000 | No inference from an average to individual scene variability
RD3 | [Wang2025RadioDiff3D](https://doi.org/10.1109/TNSE.2025.3590545) | arXiv:2507.12166v1 Table VI | Geometry then 10 percent simulated values per layer | RMSE on source scale | The added readings include target layers; no unseen-height claim
R2-IN | [Rao2026R2Net](https://doi.org/10.1109/TVT.2026.3689969) | Table III | Object heights present versus removed | Source-scale RMSE | Layout list of original training run not verified
R2-OUT | [Rao2026R2Net](https://doi.org/10.1109/TVT.2026.3689969) | Table VIII | Building height embedding present versus removed | Source-scale RMSE | Full outdoor state differs from lightweight public model
GP | [Chen2025HighEfficiency3DRM](https://doi.org/10.1109/TVT.2025.3573595) | Table II p.16492 | Coordinates and simulated RSRP inform the measured residual | RMSE in dB | Figure 4 training subset is illustrative; exact Table II masks unverified
BD | [BDFlow](https://doi.org/10.48550/arXiv.2607.09778) | arXiv:2607.09778v1 Table IV | Height-conditioned prediction | MAE in dB and selected SSIM values | 150 and 200 m availability in the released archive unverified
TS | [TransferSky](https://doi.org/10.1109/ICC59461.2026.11586907) | arXiv:2602.10736v1 Table III | With or without fine-tuning or earlier stages | Mean of route RMSEs in dB | Third condition removes both pretraining and adversarial adaptation
TR | [Traj3D](https://doi.org/10.48550/arXiv.2610.41786) | arXiv:2610.41786v1 Table 6 | UrbanRadio3D initialization; 800 updates | Aggregate NMSE and RMSE across rotations; separately a 400 m PSNR gain reported in text | Count across rotations differs from number of rows in the public Before file
TF-A | [FlightTransformer](https://doi.org/10.1109/ICC59461.2026.11587344) | arXiv:2601.16421v1 Table II | Free-space fit then fine-tuning on measurements | Pooled RMSE in dB | Different from the separate 90 and 110 m tests in Fig. 6; no height-resolved RMSE inferred
XL-I | [BeamNanchang](https://doi.org/10.1109/TMC.2025.3637091) | arXiv:2507.14186v1 Fig. 13 and p. 11 | Original parameters, predicted beam powers and network maximum | MAE in dB | New measurements after retuning; do not subtract as a paired improvement
XL-R | [BeamNanchang](https://doi.org/10.1109/TMC.2025.3637091) | arXiv:2507.14186v1 Figs. 16-17 and p. 11 | 20 changed BS configurations; maximum over beams and stations | MAE in dB | Network configuration contrast at a single reported height; not a cross-height comparison
GZ | [BeamNanchang](https://doi.org/10.1109/TMC.2025.3637091) | arXiv:2507.14186v1 Fig. 20 and p. 12 | 60 BSs; antenna unit type omitted during refit | MAE in dB | City, equipment and feature set differ from the lake test
HU | [LACN](https://doi.org/10.1109/MWC.2026.3734914) | arXiv:2604.17781v1 Sec. IV-B, text at Fig. 4(b) | RT and twin fit one offset; Kriging uses training nodes | Pooled route RMSE in dB | No per-height error inferred; cannot identify rows of each fold from the cited release
CN-35 | [Field3G5](https://doi.org/10.11959/j.issn.1000-0801.2025098) | Sec. 2.2, opening paragraph; flight plan Fig. 6 | Two carrier assignments | Source-defined mean coverage in percent | Service coverage, not an estimation score. No point pairing, threshold transfer or confidence interval inferred
MAC | [PIFE](https://doi.org/10.3390/math14081399) | Table 4 | Coordinate baseline versus physical features | MAE in dB (source labels dBm; difference of powers in dBm) | Interior height; no test beyond all training heights. Data by request.
OUT | [Reliable](https://doi.org/10.1109/ACCESS.2018.2808998) | pp. 12307–12309, Figs. 3–5 and discussion | 67% offered load, 1% aerial users | Percent | Service only; parameters fixed at their 120 m values above that height.
PARK | [ParkTest](https://doi.org/10.17958/ksmt.28.6.202612.1377) | Secs. 2.1–2.6, Eq. 4 and conclusion | 232 antennas, 49 prediction and observation pairs | Pooled RMSE in dB | Cannot assign a per-height score or infer flight validation at 600 m.
