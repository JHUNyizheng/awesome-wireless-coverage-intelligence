# Within-study comparisons

[13 protocols](benchmark_performance_disclosure.csv) · [77 transcribed entries](reported_values.csv) · [Author versions](source_versions.csv)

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
TR | [Traj3D](https://doi.org/10.48550/arXiv.2610.41786) | arXiv:2610.41786v1 Table 6 | UrbanRadio3D initialization; 800 updates | Reported aggregate NMSE; 9290 evaluation points | Count across rotations differs from number of rows in the public Before file
