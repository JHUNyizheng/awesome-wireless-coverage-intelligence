# Where does height enter the study?

[Full matrix](receiver_height_matrix.csv) · [Version checks](version_matches.csv) · [Protocol IDs](benchmark_result_card_ledger.md) · [Data dictionary](artifact_index.md)

Start with the receiver. A new transmitter site, a 3D building model and an unseen receiver height call for different tests. The groups describe the use of each reference in this survey. They are neither a ranking nor a claim about every experiment in the article.

Reference numbers and locations refer to the anonymous December 23 revision. The key and DOI remain usable if references move. A dash in the protocol column means no tabulated comparison was extracted for this study.

## Measurements and estimates at different receiver heights (24)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 1](https://doi.org/10.1109/MCOM.2016.7470934) | measurement | An aerial link gains visibility and can face additional interference. | Ground and aerial cellular links. | An increase in received power need not improve SINR. | —
[Ref. 2](https://doi.org/10.1109/WCNC.2018.8377373) | measurement | A scanner records cellular signals across rooftop transitions. | Up to 40 m; 800, 1800 and 2600 MHz. | A measured profile covers a limited route and set of cells. | —
[Ref. 3](https://doi.org/10.1109/VTCFall.2017.8287891) | measurement | Neighboring cells are relevant to aerial interference. | Aerial LTE observations. | Signal strength alone cannot recover aggregate interference. | —
[Ref. 24](https://doi.org/10.1109/TCOMM.2025.3637026) | reconstruction | Height and frequency can index different axes of a spectrum tensor. | Multiple bands and spatial levels. | Changing a carrier is a separate transfer experiment. | —
[Ref. 29](https://doi.org/10.1109/TVT.2025.3573595) | hybrid | A measured residual corrects a simulated cellular field. | 4274 RSRP observations at 0-50 m in Nanchang. | A fraction of flight samples differs from a fraction of simulated pixels. | GP
[Ref. 67](https://doi.org/10.1109/ICUFN57995.2023.10199770) | hybrid | Visibility partitions the vertical profile before interpolation. | LoS and obstructed segments. | A roof elevation error can change the partition. | —
[Ref. 71](https://doi.org/10.1109/LWC.2025.3559934) | environment | A requested altitude conditions a generated plane. | One output level per call. | Weights shared across calls do not pass local readings between them. | —
[Ref. 72](https://doi.org/10.1109/JIOT.2024.3520611) | hybrid | Different estimators handle lower and higher parts of the spectrum field. | Near-ground and higher layers. | The height of the local roofline can vary across sites. | —
[Ref. 73](https://doi.org/10.1109/JSAC.2025.3640150) | hybrid | Prompts condition a map on scene, height and carrier. | Several bands and heights. | A missing combination can contain a familiar height. | —
[Ref. 74](https://doi.org/10.1109/CCNC54725.2025.10975961) | hybrid | Path classification guides spatial interpolation. | Distinct propagation classes. | Test on both sides of an uncertain transition. | —
[Ref. 75](https://doi.org/10.1109/ICCC68654.2025.11437905) | hybrid | Sparse campus readings correct diffraction estimates. | UAV observations and distance-weighted interpolation. | Separate calibration points from evaluation locations. | —
[Ref. 76](https://doi.org/10.1016/j.adhoc.2026.104392) | hybrid | Co-located simulations and flight readings inform a cell-selection criterion. | Urban Macao; separate high-fidelity test observations. | A cell-selection criterion differs from power alone. | —
[Ref. 77](https://doi.org/10.1109/VTC2025-Fall65116.2025.11309879) | hybrid | Propagation projects sparse off-plane readings to a target layer. | Sparse samples across levels. | Derived projections are not new measurements. | —
[Ref. 78](https://doi.org/10.1109/JSAC.2026.3677149) | hybrid | Projection informs candidate selection in a generative estimator. | 50 samples per three-layer volume at 3.5 GHz. | The released mixed-height test uses a sparse array for the inspected branch. | LAM-100, LAM-ABL
[Ref. 81](https://doi.org/10.1109/ICCC68654.2025.11437919) | hybrid | Layer exchanges couple measurement features and building features. | 12 simulated levels. | Cross-layer information flow alone cannot establish success on a missing slab. | —
[Ref. 82](https://doi.org/10.1109/JIOT.2026.3676550) | hybrid | Reconstruction can guide later acquisition through a flight policy. | Volume estimated from sparse aerial readings and building inputs. | A learned policy and a uniform mask change the sampling problem. | —
[Ref. 86](https://doi.org/10.1109/LWC.2026.3712700) | hybrid | Conditional reconstruction uses sparse path loss to infer additional observables. | Separate output paths for loss, time and direction. | The outputs require separate reference measurements. | —
[Ref. 87](https://doi.org/10.1109/JIOT.2024.3451713) | reconstruction | Compressed observations constrain tensor recovery in three dimensions. | UAV aided volume recovery. | A fully missing row needs additional constraints. | —
[Ref. 88](https://doi.org/10.1109/TWC.2024.3416447) | reconstruction | Sparse Bayesian inference exploits hierarchical structure in the field. | Three-dimensional environment mapping. | State which levels supply the observations. | —
[Ref. 126](https://doi.org/10.1109/TCCN.2024.3502492) | reconstruction | The per-plane benchmark reveals height-specific error patterns. | 50 positions per 128 by 128 plane at 1.5, 30 or 200 m. | All targets have same-level samples. | SN-H, SN-T, SN-F
[Ref. 127](https://doi.org/10.1109/TNSE.2025.3590545) | hybrid | Scene prediction can be conditioned on simulated samples from each layer. | Author v1: heights 1-4 m; shuffled files 90/10; conditional input 10 percent per plane. | This test does not remove all examples of a height. | RD3
[Ref. 128](https://doi.org/10.48550/arXiv.2607.09778) | environment | The height experiment distinguishes interpolation from extrapolation. | Preprint v1: 20 training levels over 1-120 m; six interior levels; 150 and 200 m extra simulations. | Extra simulations are not evidence of flight performance or archive completeness. | BD
[Ref. 129](https://doi.org/10.1109/TVT.2026.3724160) | environment | A planar predictor and vertical fading model supply synthetic training volumes. | Default generator: 200 layouts, 25 sets of coefficients, ten realizations and 20 slices. | Generator inputs and a trained volumetric predictor serve different roles. | —
[Ref. 131](https://doi.org/10.48550/arXiv.2610.41786) | hybrid | An adapted model is tested on a missing layer at another site. | Two adaptation regions, one test region, rotated across LACN. | The report alone leaves global height exclusion unresolved. | TR

## Queries at continuous coordinates (3)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 22](https://doi.org/10.1109/LSP.2025.3601038) | reconstruction | An implicit representation admits real-valued spatial queries. | Off-grid coordinates. | Vertical extrapolation requires a separate test. | —
[Ref. 95](https://doi.org/10.1109/CCAI69603.2026.11641967) | reconstruction | A Bayesian neural field permits a probabilistic spatial estimate. | Sparse three-dimensional observations. | Calibration at a roof boundary would require a separate check. | —
[Ref. 97](https://doi.org/10.1109/INFOCOMWKSHPS65812.2025.11153005) | reconstruction | Spatial Gaussian representations permit queries away from a regular grid. | Continuous map representation. | Verify intermediate locations separately. | —

## Transfer between floors (3)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 107](https://doi.org/10.1109/VETECS.2001.944886) | environment | Intervening floors contribute losses in a multi-wall and multi-floor model. | Links crossing walls and floor slabs. | A count of intervening floors alone omits openings and material changes. | —
[Ref. 110](https://doi.org/10.1186/1687-1499-2012-123) | environment | Model parameters are transferred across floors and buildings. | A model developed on one floor is tested elsewhere. | Distinguish cross-floor parameter transfer from a link traversing a slab. | —
[Ref. 123](https://doi.org/10.3390/data7110156) | fingerprint | Wi-Fi and Bluetooth records support floor and position inference. | Multi-floor fingerprint data. | Localization scores do not measure held-out layer power. | —

## Tracks, flight paths and communication decisions (16)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 19](https://doi.org/10.1109/MWC.2026.3734914) | measurement | Compare serving power and quality over four flight levels. | 75, 230, 400 and 500 m; all rows and 74 shared 20 m bins. | The comparison changes support and weights, not just altitude. | —
[Ref. 99](https://doi.org/10.48550/arXiv.2605.28234) | acquisition | Training and test trajectories can have different sample distributions. | Trajectory-aware sampling shift. | A random pixel split can retain near neighbors on a route. | —
[Ref. 100](https://doi.org/10.1109/LWC.2025.3557556) | acquisition | An autoencoder supplies spatial uncertainty for active trajectory selection. | Three-dimensional measurement trajectories. | Do not select the path with held-out evaluation readings. | —
[Ref. 101](https://doi.org/10.1109/TCCN.2025.3603736) | acquisition | A Gaussian process guides path planning for three-dimensional spectrum mapping. | UAV path with adaptive sampling. | A point budget omits the cost of moving between points. | —
[Ref. 102](https://doi.org/10.1109/TWC.2026.3694148) | acquisition | Mutual information ranks candidate observations in a three-dimensional scene. | Adaptive flight optimization. | Selection depends on previous observations. | —
[Ref. 130](https://doi.org/10.1109/ICC59461.2026.11586907) | hybrid | Ground measurements and simulation pretraining support transfer to flights. | Shenzhen routes; author v1 Table III. | A mean of route RMSEs does not weight points as a pooled RMSE. | TS
[Ref. 136](https://doi.org/10.1109/TVT.2025.3567741) | task | Map gradients influence joint trajectory and power optimization. | A route in a differentiable channel field. | Verify gradients near obstructions as well as values at grid points. | —
[Ref. 137](https://doi.org/10.1109/LWC.2025.3642429) | task | Sensing visibility and communication coverage impose distinct corridor constraints. | A low-altitude corridor and candidate base station sites. | An area with coverage can lack a suitable sensing path. | —
[Ref. 139](https://doi.org/10.1109/TWC.2024.3446240) | task | A transmitter serving one receiver can affect others along a flight. | Intended and unintended receivers along a UAV route. | Coverage at one receiver cannot determine the effect of the transmission on others. | —
[Ref. 142](https://doi.org/10.1109/TVT.2025.3542768) | task | Denoised fields inform path selection and service continuity. | Aerial links on alternative routes. | Route choice requires attention to contiguous weak-signal segments. | —
[Ref. 143](https://doi.org/10.1109/TWC.2025.3641394) | task | Link availability over time affects aerial routing. | Dynamic links and successive low-altitude routing decisions. | A static average cannot capture the duration of a disconnection. | —
[Ref. 144](https://doi.org/10.1109/COMST.2024.3364508) | task | A channel knowledge map can store gain, direction or link-state information. | Channel information indexed by position. | Identify the requested channel quantity before interpreting a map error. | —
[Ref. 145](https://doi.org/10.1109/TCOMM.2025.3554681) | task | Filtered link-state probabilities express uncertain visibility. | Aerial link states informed by an empirical model and measurements. | A visibility probability and a received power address different decisions. | —
[Ref. 146](https://doi.org/10.1109/TMC.2026.3665545) | task | Map-assisted channel estimates still require a test of pilot use. | Channel components along a moving link. | A map-assisted gain needs a stated reference pilot budget. | —
[Ref. 148](https://doi.org/10.1109/JIOT.2025.3535731) | task | Position uncertainty changes which channel value a controller requests. | Map queries displaced by uncertainty in UAV position. | An exact-coordinate score omits error introduced by the controller's location estimate. | —
[Ref. 152](https://doi.org/10.1109/TVT.2026.3693060) | acquisition | Energy limits where an aircraft can collect new channel information. | Sites reachable during an energy-constrained measurement flight. | A sampling plan must cover travel as well as observation cost. | —

## Estimation on a receiver plane (25)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 7](https://doi.org/10.1109/TSP.2009.2038417) | reconstruction | Spatial and spectral measurements support estimates of aggregate activity. | Sensor sites and frequency bins. | Spectral sparsity gives no independent information on an unsampled altitude. | —
[Ref. 8](https://doi.org/10.1109/TSP.2011.2160858) | reconstruction | Joint sparsity connects spectral components across sensors. | Basis functions over location and frequency. | Spatial smoothness needs separate examination across obstructions. | —
[Ref. 17](https://doi.org/10.1109/ACCESS.2023.3277248) | reconstruction | Partial RSRP maps condition the estimator; a simulated field also supports a separate mask exercise. | Fig. 4 uses 20 paired masks on one planar field. | Independent interpolation only, no deep model replay. | —
[Ref. 18](https://doi.org/10.1109/PIMRC.2012.6362597) | reconstruction | Spatial sensors support kriging of a spectrum field. | Sensor locations and points between them. | Interpolation depends on separation and on the assumed spatial covariance. | —
[Ref. 21](https://doi.org/10.1049/el:19911328) | measurement | Spatial correlation is a property of the field and the measurement setting. | Shadow variations along a mobile path. | A fitted distance scale need not carry across roofs or frequency bands. | —
[Ref. 27](https://doi.org/10.1109/LWC.2022.3170147) | reconstruction | An uncertain receiver position changes the covariance assigned to a reading. | Uncertain coordinates of measured sites. | Reporting only sensor noise leaves position error unspecified. | —
[Ref. 30](https://doi.org/10.1504/IJMNDI.2009.030838) | reconstruction | Coverage interpolation depends on the spatial covariance model. | Coverage at unsampled locations. | A covariance fitted near the ground needs checking before transfer aloft. | —
[Ref. 31](https://doi.org/10.1109/LCOMM.2022.3207210) | reconstruction | A restricted neighborhood reduces the cost of Gaussian process prediction. | A neighborhood of observed urban positions. | The number and placement of neighbors change the local support. | —
[Ref. 32](https://doi.org/10.1109/TWC.2024.3483112) | acquisition | Predictive uncertainty guides the next measurement. | Candidate locations for additional 5G measurements. | A reduction in model uncertainty depends on the fitted covariance. | —
[Ref. 34](https://doi.org/10.1109/JSEN.2025.3559083) | acquisition | Sampling accounts for regional differences in shadowing. | Areas with different correlation scales. | Sampling density alone omits how the readings are allocated across areas. | —
[Ref. 35](https://doi.org/10.1109/ICASSP49660.2025.10890350) | reconstruction | Spatial interpolation supplies constraints for matrix completion. | Partially filled spatial matrices. | Interpolated entries and independent sensor observations carry different information. | —
[Ref. 36](https://doi.org/10.1109/LSP.2024.3420132) | acquisition | Leverage-based acquisition selects entries for completion. | Rows and columns selected to aid completion. | Selection requires information about where a new measurement may be taken. | —
[Ref. 38](https://doi.org/10.1109/LWC.2025.3578024) | reconstruction | Graph attention assigns weights to information from sampled paths. | Spatial nodes and propagation paths. | An attention weight is specific to its graph and available features. | —
[Ref. 39](https://doi.org/10.1109/TWC.2021.3106154) | reconstruction | A completion autoencoder learns a mapping from partial to complete grids. | Observed grid cells with a sampling mask. | A gap along an entire street differs from isolated missing cells. | —
[Ref. 41](https://doi.org/10.1109/LWC.2021.3062666) | hybrid | Observations adjust the shadowing component of an image-based prediction. | Partially sampled fields and scene information. | The gain from local adjustment depends on where samples are available. | —
[Ref. 51](https://doi.org/10.1109/TCCN.2025.3613520) | reconstruction | Deformable attention adapts the feature sampling locations. | Sparse observations and learned feature locations. | Sampling a feature map creates no new radio observation. | —
[Ref. 52](https://doi.org/10.1109/TWC.2024.3360872) | reconstruction | Recovery in a restricted area removes a connected region of observations. | Connected holes within a target area. | Matching the fraction missing does not match the geometry of the gap. | —
[Ref. 53](https://doi.org/10.1109/TCCN.2025.3529879) | reconstruction | Denoising generates candidate fields conditional on partial observations. | Samples conditioning a spatial field. | Plausible alternative fields can differ at a particular service boundary. | —
[Ref. 54](https://doi.org/10.1109/JSAC.2025.3584562) | reconstruction | WiFi-Diffusion completes a sparse sampled power map. | Planar crops of simulated urban maps at 5750 MHz in the author version. | The experiment does not test measured indoor fingerprints or transfer between floors. | —
[Ref. 55](https://doi.org/10.1109/TCCN.2026.3683882) | hybrid | Propagation information constrains an unfolded recovery procedure. | Field reconstruction with different transmitter inputs. | Protocol matching requires the same knowledge of transmitter position. | —
[Ref. 56](https://doi.org/10.1109/TSP.2025.3650699) | reconstruction | A latent denoiser regularizes a fit to measurements. | The cited example uses a full-array error. | A withheld-only score has a different denominator. | —
[Ref. 63](https://doi.org/10.1109/TNSM.2025.3645305) | reconstruction | Cellular reports describe related power and quality targets. | Signal strength and quality in cellular reports. | A power map alone does not determine serving quality. | —
[Ref. 64](https://doi.org/10.1109/LSP.2024.3395171) | acquisition | Sensor placement and reconstruction can be optimized together. | Candidate measurement sites and missing grid entries. | Joint placement must respect the region accessible to the sensor. | —
[Ref. 65](https://doi.org/10.1109/TVT.2026.3675683) | acquisition | Local Gaussian processes help evaluate candidate sites. | Candidate sensor locations and local spatial neighborhoods. | Count observations used to choose locations as well as those used to reconstruct. | —
[Ref. 103](https://doi.org/10.1109/ICASSP55912.2026.11463842) | acquisition | Disagreement between candidate fields and travel costs inform sampling. | Candidate observations along a feasible travel path. | Equal measurement counts may incur different flight distances. | —

## Indoor maps, localization and room layouts (19)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 20](https://doi.org/10.1109/INFCOM.2000.832252) | fingerprint | A measured fingerprint identifies a receiver location; the forward query reverses that relation. | Indoor reference positions with signal fingerprints. | Position error and error in a signal field have different units. | —
[Ref. 66](https://doi.org/10.1109/LSP.2025.3636448) | acquisition | Approximate furniture geometry guides indoor sampling. | Locations within a furnished room. | Furniture and floor geometry supply different spatial constraints. | —
[Ref. 80](https://doi.org/10.1109/TVT.2026.3689969) | environment | Planar operators can jointly decode several receiver levels. | Indoor: 16 levels from 0.5 to 2.0 m. Outdoor ablation: scene height features. | A fixed output channel does not establish interpolation at a new level. | R2-IN, R2-OUT
[Ref. 108](https://doi.org/10.1109/LAWP.2022.3162160) | hybrid | Kriging estimates residuals after median loss fitting. | 28 GHz; receivers at 1 and 2 m. | Two levels in a room do not test floor penetration. | —
[Ref. 109](https://doi.org/10.1049/mia2.12163) | measurement | Calibration and held-out test points support in-building interpolation. | Seven buildings. | A new test location need not be on a new story. | —
[Ref. 111](https://doi.org/10.1109/TVT.2025.3609207) | hybrid | Propagation similarity informs selection of a source environment. | Source and target indoor environments. | Selecting a source may use information from the target building. | —
[Ref. 112](https://doi.org/10.1109/ACCESS.2023.3254912) | environment | Color and depth observations support reconstruction of ray-tracing geometry. | Indoor geometry recovered from RGB-D observations. | An accurate surface model can still require material properties for simulation. | —
[Ref. 113](https://doi.org/10.1109/LWC.2025.3557794) | environment | Material estimates describe objects that affect indoor propagation. | Objects and materials in an indoor scene. | A material label needs a propagation parameter at the band in question. | —
[Ref. 114](https://doi.org/10.1109/ICASSP49660.2025.10889381) | environment | The indoor challenge prescribes floor plans and propagation inputs. | Indoor path loss under prescribed building inputs. | A floor-plan prediction task can have no held-out floor condition. | —
[Ref. 115](https://doi.org/10.1109/ICASSP49660.2025.10890663) | environment | Indoor loss prediction uses the specified building inputs. | Indoor path loss with scene inputs set by the challenge. | Compare against entries with equivalent auxiliary information. | —
[Ref. 116](https://doi.org/10.1109/JIOT.2021.3135700) | fingerprint | Crowdsourced observations require position labels before reconstruction. | Crowdsourced trajectories associated with corridors. | Misassigned readings can distort the reconstructed map. | —
[Ref. 117](https://doi.org/10.1109/TMC.2023.3266198) | fingerprint | Topology helps relate crowdsourced observations to locations. | Connectivity inferred from indoor user traces. | Topological neighbors may be separated vertically. | —
[Ref. 118](https://doi.org/10.1109/TSP.2024.3368769) | fingerprint | A region assignment can be inferred when coordinate labels are missing. | Regions inferred from unlabeled signal readings. | A region assignment is coarser than a position in meters. | —
[Ref. 119](https://doi.org/10.1109/JIOT.2026.3680610) | fingerprint | Manifold learning supports mapping without explicit coordinate labels. | A latent embedding of unlocated measurements. | A learned coordinate requires alignment before use as a physical height. | —
[Ref. 120](https://doi.org/10.1109/JIOT.2023.3344223) | fingerprint | A graph supports interpolation for indoor positioning. | Indoor reference points related by a graph. | Measure localization separately from field recovery. | —
[Ref. 121](https://doi.org/10.1109/LCOMM.2025.3582075) | fingerprint | Masked estimation recovers missing Wi-Fi entries. | Masked entries in a Wi-Fi fingerprint map. | State whether a mask removes signals, positions or a whole floor. | —
[Ref. 122](https://doi.org/10.1109/TWC.2023.3237359) | fingerprint | Virtual transmitters relate multipath components to indoor locations. | Virtual transmitter paths linked to angle and delay. | A scalar power value cannot specify the multipath geometry. | —
[Ref. 124](https://doi.org/10.1109/JSEN.2023.3296752) | fingerprint | Read interpolation error and position error as different outcomes. | Indoor interpolation followed by position estimation. | A gain in dB accuracy need not reduce the position error in meters. | —
[Ref. 140](https://doi.org/10.1109/TVT.2024.3419795) | task | An indoor prototype tests map-assisted beam alignment. | Indoor beam choices tested on a prototype. | The outcome is beam alignment, not scalar map reconstruction error. | —

## Buildings, propagation and environmental features (20)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 16](https://doi.org/10.1109/TWC.2021.3054977) | environment | A scene raster and transmitter position drive a learned path loss predictor. | Layout grouping in the default public loader. | A new layout does not establish an unseen height. | —
[Ref. 28](https://doi.org/10.1109/LWC.2025.3528512) | hybrid | A prediction from the scene is corrected using sparse local observations. | A target environment with additional local readings. | Include those readings in the budget for correction. | —
[Ref. 33](https://doi.org/10.1109/JIOT.2025.3554507) | hybrid | Terrain information changes the similarity between two measured locations. | Observation pairs on rugged terrain. | An elevation change can alter propagation between nearby sites. | —
[Ref. 37](https://doi.org/10.1109/LCOMM.2023.3260272) | hybrid | A graph can use building information to restrict spatial connections. | Urban graph nodes separated by streets or walls. | A short geometric distance can span a facade. | —
[Ref. 40](https://doi.org/10.1109/TWC.2024.3457431) | environment | Path loss prediction across layouts tests transfer to new environments. | Planar maps in previously unseen layouts. | A held-out layout can retain the training receiver height. | —
[Ref. 50](https://doi.org/10.1109/TMC.2025.3590335) | hybrid | Coarse predictions and scene features inform irregularly sampled regions. | Regions of a scene with uneven observation density. | A uniform random mask may underrepresent empty areas. | —
[Ref. 57](https://doi.org/10.1109/LAWP.2023.3323994) | environment | A parabolic equation solver propagates a field over subregions. | Successive propagation subgrids. | A simulated field depends on boundary conditions and scene detail. | —
[Ref. 58](https://doi.org/10.1109/TWC.2025.3583171) | environment | Aerial imagery can be supplemented by structural height information. | Aerial views of the built scene with height features. | The camera altitude and the receiver height are different variables. | —
[Ref. 59](https://doi.org/10.1109/TAP.2026.3676109) | hybrid | Visibility, empirical predictions and partial maps supply different forms of information. | Planar prediction under several auxiliary inputs. | Hold the available inputs fixed when comparing predictors. | —
[Ref. 61](https://doi.org/10.1109/TCCN.2024.3504489) | environment | Scene-conditioned diffusion predicts coverage without new local measurements. | Scene inputs for a target area without local test readings. | Training can still require labeled fields. | —
[Ref. 62](https://doi.org/10.1109/JSAC.2025.3641105) | environment | The Helmholtz equation supplies propagation structure to a diffusion model. | Propagation across points in the modeled domain. | A physical constraint does not specify which heights are reserved for testing. | —
[Ref. 68](https://doi.org/10.1109/ICASSP49357.2023.10433928) | environment | The outdoor path loss challenge varies the built scene while receivers stay near ground. | Near-ground receiver maps in an urban challenge. | A 3D building input does not establish a vertical prediction test. | —
[Ref. 69](https://doi.org/10.1109/OJSP.2024.3419563) | environment | The Istanbul evaluation counts building pixels in the denominator. | Simulated near-ground references in a test city. | The building heights vary, not the receiver plane. | IST
[Ref. 70](https://doi.org/10.1109/TVT.2025.3623917) | environment | Parameters of a propagation model provide features for fixed-plane prediction. | Propagation features for a receiver plane. | Verify the actual output coordinates despite the 3D terminology. | —
[Ref. 79](https://doi.org/10.1109/GCWkshps58843.2023.10465179) | environment | Ray tracing supplies simulated labels in the separate AIRWISE example. | AIRWISE simulations, 2.4 GHz, isotropic antennas. | Simulator reference only; the dataset release and Fig. 6 calculations are credited separately. | —
[Ref. 90](https://doi.org/10.1109/ICC45855.2022.9838964) | hybrid | Joint inference can recover obstacles and propagation from links. | UAV links and inferred structures. | Multiple structures can agree with a small link set. | —
[Ref. 91](https://doi.org/10.1109/GLOBECOM54140.2023.10437033) | environment | A virtual obstacle model turns blockage geometry into propagation features. | Virtual structures intersecting candidate propagation paths. | An inferred obstacle need not reproduce the physical building. | —
[Ref. 93](https://doi.org/10.1109/TWC.2025.3557417) | hybrid | Fitted virtual scatterers inform a channel gain estimate. | Link gains used to fit virtual scatterers. | The spatial dimension of the scatterers and receiver test support can differ. | —
[Ref. 94](https://doi.org/10.1109/TWC.2026.3685411) | hybrid | The relative positions of scatterers and link endpoints vary in three dimensions. | Virtual scatterers and path geometry. | A three-dimensional scene need not imply a new receiver-height test. | —
[Ref. 125](https://doi.org/10.48550/arXiv.2212.11777) | environment | Urban scenes and transmitter placements supply planar reference maps. | Horizontal urban layouts and transmitter locations. | Keep the layout groups and the propagation setting fixed for comparison. | —

## Changes in the transmitter location or height (5)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 60](https://doi.org/10.1109/TWC.2024.3487225) | hybrid | Diffraction and scattering features link field and scene reconstruction. | A related 5.9 GHz Shanghai release varies transmitter height, 50-200 m; receiver 2 m. | The release alone does not test new receiver heights. | —
[Ref. 89](https://doi.org/10.1109/TMC.2026.3656779) | hybrid | Tomographic attenuation informs aerial deployment. | Radio paths crossing attenuation regions. | Accuracy of a placement decision depends on the links covered by the observations. | —
[Ref. 92](https://doi.org/10.1109/TWC.2023.3241845) | hybrid | Learned obstacle semantics relate building geometry to signal loss. | At 2.5 GHz an example estimates the 50 m plane from eight heights including 50 m; a separate archive varies the transmitter altitude. | Do not infer a held-out level from either default example. | —
[Ref. 134](https://doi.org/10.1109/TCOMM.2024.3383111) | task | Candidate aerial base station positions produce different ground coverage maps. | Candidate airborne transmitters serving ground locations. | Changing transmitter height tests site selection, not an unseen receiver layer. | —
[Ref. 135](https://doi.org/10.1109/TWC.2025.3600610) | task | Band-specific gains constrain aerial relay placement. | Links from an aerial relay to terrestrial devices at multiple bands. | One gain map is insufficient when both hops constrain performance. | —

## Directions, multipath and radio fields (8)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 83](https://doi.org/10.1109/TWC.2026.3652154) | reconstruction | Spatial Gaussian primitives encode a view-dependent radio field. | Receiver position and direction. | Reported directional accuracy cannot be read as scalar power accuracy. | —
[Ref. 84](https://doi.org/10.1109/TWC.2025.3631663) | reconstruction | Radiation field reconstruction uses a spatial representation for views. | Static and dynamic directional fields. | The enhanced public implementation has its own version and terms. | —
[Ref. 85](https://doi.org/10.1109/LCOMM.2025.3644410) | environment | A continuous query can interpolate an internal voxel representation. | Position and transmitter dependence. | A continuous input is not an empirical holdout test. | —
[Ref. 96](https://doi.org/10.1109/LWC.2025.3615621) | hybrid | Scene structure informs prediction of a spatial spectrum. | Direction-resolved output. | Recovering integrated power requires the angular weights. | —
[Ref. 98](https://doi.org/10.1038/s44459-026-00067-6) | hybrid | Joint visual and radio observations constrain propagation geometry. | Field reconstruction with scene information. | Different views and different receiver heights require separate tests. | —
[Ref. 104](https://doi.org/10.1109/JSAIT.2026.3688148) | acquisition | An active sampler can target contributions from particular directions. | Directional radio fields. | Informative directions need not improve a scalar average. | —
[Ref. 133](https://doi.org/10.1109/LWC.2026.3657504) | task | Geospatial inputs support beam recommendations in a new scene. | Beam indices in a previously unseen environment. | Compare probability of finding a usable beam at a fixed search budget. | —
[Ref. 147](https://doi.org/10.1109/LWC.2025.3551496) | task | A distribution over candidate beams can reduce the search burden. | A set of beams associated with a location. | Consider both search cost and loss relative to an unrestricted search. | —

## Other axes such as time and frequency (15)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 23](https://doi.org/10.1109/TSP.2025.3531872) | reconstruction | Time and frequency can vary in a field even when the receiver plane stays fixed. | Spatial, spectral and temporal entries. | A tensor dimension alone says nothing about the physical height of a receiver. | —
[Ref. 25](https://doi.org/10.1109/TVT.2025.3639666) | measurement | Multifrequency measurements introduce a carrier axis. | Factory and courtyard observations at 3.5, 11 and 29 GHz. | Cross-band variation can coexist with fixed receiver heights. | —
[Ref. 44](https://doi.org/10.1109/TSP.2022.3145190) | reconstruction | Spectral tensor completion shares information across emitters and bands. | Spatial fields for spectral components. | The spectral dimension alone supplies no height-specific labels. | —
[Ref. 45](https://doi.org/10.1109/TVT.2025.3531124) | reconstruction | Bayesian inference handles noisy entries in tensor completion. | Noisy tensor observations. | An observation model for noise need not address errors in sensor coordinates. | —
[Ref. 46](https://doi.org/10.1109/TSP.2023.3336179) | reconstruction | Quantized readings specify intervals for the latent field. | Intervals at sampled points or bins. | The quantizer and reporting scale affect what the estimator can recover. | —
[Ref. 47](https://doi.org/10.1109/LSP.2025.3599714) | reconstruction | An untrained network constrains spatial and spectral factors. | Spatial and spectral factors estimated from the observed instance. | A fit on one instance can still use target-site measurements. | —
[Ref. 48](https://doi.org/10.1109/JIOT.2026.3654103) | reconstruction | Local low rank permits distinct behavior across subregions. | Subregions of a large coverage area. | A local rank assumption may fail where the propagation regime changes. | —
[Ref. 105](https://doi.org/10.1109/JIOT.2025.3545542) | reconstruction | Revisiting a location can separate a temporal change from a spatial gradient. | A changing field sampled at different times. | Without revisits, changes of time and position can coincide. | —
[Ref. 106](https://doi.org/10.1109/TCCN.2021.3133844) | reconstruction | Information from earlier times or regions helps estimate a changing map. | Earlier measurements or source regions. | Check how many current readings are used during adaptation. | —
[Ref. 132](https://doi.org/10.1109/TCCN.2026.3685413) | reconstruction | Trajectory and environment partitions isolate distinct forms of transfer. | Separate familiar scenes with new trajectories from new scenes. | Neither split is automatically a height holdout. | —
[Ref. 138](https://doi.org/10.1109/TMC.2022.3222763) | task | Interference coordination requires information about neighboring cells. | Serving and neighboring cells in a massive MIMO network. | A serving-signal estimate alone leaves the interference terms unresolved. | —
[Ref. 141](https://doi.org/10.1109/TVT.2025.3617346) | task | Rare channel events affect handover decisions. | Handover locations under rare channel conditions. | A mean error over the route can hide failures near the handover point. | —
[Ref. 149](https://doi.org/10.1109/JIOT.2025.3549587) | task | Repeated observations are needed for rare channel conditions. | Tail behavior inferred from samples across space. | Rare events require a sample count and an uncertainty assessment. | —
[Ref. 150](https://doi.org/10.1109/TAP.2025.3607974) | task | Terrestrial maps predict both reference signal power and quality from cellular measurements. | Terrestrial 4G and 5G coverage. | Report when observations were collected and how often the map changes. | —
[Ref. 151](https://doi.org/10.1109/TVT.2023.3326935) | task | Road map reconstruction faces measurement overhead and strict latency constraints. | Vehicle links and road observations. | Transfer to a moving aerial receiver needs a separate evaluation. | —

## Surveys, statistics and supporting concepts (14)

Paper | Input or role | Point used here | Spatial support | Interpretation limit | Protocol
---|---|---|---|---|---
[Ref. 4](https://doi.org/10.1109/MSP.2022.3200175) | context | How measured radio samples define a spatial estimation problem. | Sample locations and query locations in a spatial field. | Definition of the inverse problem; no specific test split implied. | —
[Ref. 5](https://doi.org/10.1109/DYSPAN.2007.22) | context | Cognitive radio uses a description of the environment beyond the signal field. | Regional spectrum use and environment information. | The REM can contain information beyond the estimated field. | —
[Ref. 6](https://doi.org/10.1109/MCOM.2013.6685772) | context | Spectrum opportunities depend on the environment and incumbent activity. | Locations at which a cognitive radio may operate. | Spectrum access also depends on the activity of other users. | —
[Ref. 9](https://doi.org/10.1109/OJCOMS.2024.3446457) | context | Environmental predictors can estimate propagation before a target-site survey. | Propagation over known terrain and built environments. | Survey of predictor inputs; no common receiver-height protocol assumed. | —
[Ref. 10](https://doi.org/10.3390/electronics14081564) | context | Compare methods by the role of prior model knowledge. | Estimator families with different priors. | A grouping of methods does not place their errors on one scale. | —
[Ref. 11](https://doi.org/10.1109/MCOM.005.2400027) | context | Generative methods condition on different inputs. | Point and cell predictions. | A generative output still needs a specified observation mask. | —
[Ref. 12](https://doi.org/10.1109/JIOT.2026.3679645) | context | Interpret an evaluation measure in the units and task for which it was computed. | Coverage estimates and task performance. | Image similarity cannot determine the error on a service threshold by itself. | —
[Ref. 13](https://doi.org/10.1109/MCOM.001.2500327) | context | A UAV can be the carrier of a sensor or a node that uses a map. | Aerial observation and mapping tasks. | Distinguish where a UAV samples from where the output is requested. | —
[Ref. 14](https://doi.org/10.1109/COMST.2026.3761906) | context | The forward propagation problem and inverse reconstruction take different inputs. | Scene inputs and measured fields. | Parameter calibration can consume measurements even for a forward model. | —
[Ref. 15](https://doi.org/10.1109/COMST.2026.3730433) | context | The spectrum cartography taxonomy separates simulation, interpolation and recovery. | Spatial and spectral cartography. | The present review also follows receiver height through both forward and inverse problems. | —
[Ref. 26](https://doi.org/10.1109/TWC.2024.3404022) | theory | Sources and spatial variability determine the difficulty of interpolation. | Spatial queries between measured points. | Interpret error bounds under their field and sampling assumptions. | —
[Ref. 42](https://doi.org/10.1007/s10208-009-9045-5) | theory | Low rank allows information to be shared across missing matrix entries. | Matrix rows and columns as abstract indices. | Guarantees require structural and sampling assumptions that a missing layer may violate. | —
[Ref. 43](https://doi.org/10.1137/07070111X) | theory | Adding a tensor axis can represent frequency, time or height. | Modes of a data array. | Identify what each mode indexes before calling it a spatial axis. | —
[Ref. 49](https://doi.org/10.1109/MSP.2012.2235192) | theory | Graph edges define which spatial differences enter a smoothness penalty. | Graph nodes and edges as an abstract domain. | Receiver proximity and propagation similarity require separate justification. | —
