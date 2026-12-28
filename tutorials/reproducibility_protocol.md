# Rechecking a result

The public package is metadata and instruction only. Follow the [checksums and credits](../resources/teaching_inputs.csv). Do not add source files or derivative maps to this repository.

## A. Transcribed scores

Figure 7 separates carrier coverage in percent (CN-35), SS-RSRP error on two different flights (XL-I, XL-R), and pooled route error (HU). Only the two XL-R values share the same flight after retuning. Figure 12 groups [the height rows](../resources/height_results.csv) by outcome, study and height; it does not convert percentage coverage to prediction error. Use the linked [interval summary](../resources/height_counts.csv) and [case notes](../resources/height_evidence.csv).

For the [five-level LTE experiment](../resources/cards/aerpaw.md), the plotting script loads existing results. Recomputing requires the per-flight preprocessing inputs, an antenna pattern, a correlation fit and saved random subsets. Compare the numbers of support points in the author figure and the script before interpreting any discrepancy.

Use [the study and table](../resources/benchmark_performance_disclosure.csv), [numerical records](../resources/reported_values.csv) and [version links](../resources/source_versions.csv). The height plots use SpectrumNet Table V and BDFlow Table IV; the ablation uses RadioLAM Table V. Change only the reading order and the scale indicated in the legend. Do not infer missing points from a curve. Check the unit and test mask before comparing.

The protocol_id column joins each value to a protocol. The used_in column records the main destination in this revision. For the RadioLAM selection comparison, the resource table retains the word “election” used for the candidate-selection step. At 30 m subtract the MSE with selection from that without selection. Repeat with projection enabled and multiply both differences by 1,000. Run python scripts/compare_reported.py from the root to check all joins, elevation comparisons and paired differences. This script does not train a model or request any file.

## B. Independent calculations

- **Fig. 4, DeepREM:** use the specified archive member; exclude both -9999 values. Apply NumPy default_rng with each integer seed from 0 through 19 to permute valid row-major flat indices. Take 512; then take 512 from that same permutation after skipping rows and columns 80 through 175 jointly. Apply inverse squared grid distance in dBm over all anchors. Score receivers absent from both masks, separately inside, outside and overall. Interior median RMSE: 8.87 and 11.51 dB. Repeated draws concern one field.
- **Fig. 6, AIRWISE:** use test.npz and group aligned stacks by scene and station. Retain targets above the surface by more than 0.5 m. Mask 30 m and average the 15/45 m gains in dB where both are valid. Separately mask 45 m using the original 30/60 m values. For 405 station settings, take the median of per-map MAEs (5.00 and 3.03 dB). Report unbracketed coverage separately. In the sensitivity checks require all four levels or remove triples touching the −150 dB floor.
- **Fig. 11, LACN:** noncommercial academic use only. Cite Huang et al. Use anonymous aggregated summaries. Compare quantiles of readings with quantiles of per-bin medians. Index each horizontal coordinate by floor(coordinate/20), using the file origin. Intersect the sets of occupied bins at 75/230/400/500 m. Start with equal weight per reading. Restriction to the shared area leaves 108 and 106 readings at the two lower levels, with medians of −89.500 and −90.625 dBm. Next, give all 74 common bins equal weight. Subtracting the two medians across bins gives −1.3125 dB (230 m minus 75 m). Taking differences within bins first gives a median change of +0.0325 dB (37 increases, 36 decreases, one tie). Replacing the horizontal x index by floor(x/20 + 0.5) retains 74 bins but changes the difference between medians to −0.1875 dB. These summaries are sensitive to geographic coverage and aggregation; the bins are not identical receiver positions. Use linear quantile interpolation. Never publish cell IDs, coordinates, raw samples or reconstructible tables.

### Run the descriptive checks locally

Use Python 3.12 and NumPy 2.3.5. These commands read only the files you supply. Run the commands for the inputs you are authorized to analyze. The final command requires noncommercial academic use under the LACN terms. Store inputs outside this repository.

~~~sh
python -m pip install numpy==2.3.5
python scripts/check_examples.py --deeprem /path/to/TestRSRPDataset.zip
python scripts/check_examples.py --airwise /path/to/test.npz
python scripts/check_examples.py --lacn /path/to/Before.csv
~~~

The [check](../scripts/check_examples.py) verifies the file version, reported counts and selected aggregates. It uses tolerances of half the final displayed decimal unit plus a small allowance for floating-point representation. The script computes the published teaching examples from file contents; it does not fetch assets, emit point records, train a predictor or reproduce a benchmark score. The header of teaching_inputs.csv records the provider, attribution and license. DeepREM's archive also has a locally calculated SHA-256 in the script.

## C. Model replay

Matching input checksums is only a start. Pin dependencies, checkpoint, transmitter settings, calibration sites, mask seeds, score implementation and aggregation. Preserve the original split. Report a new fit separately from a checkpoint replay. Record the execution command, numerical tolerance, observed score and variance over seeds. Where any input is missing, record that limitation. No model replay is claimed for A or B.

## v0.4.0: matching heights and permissions

For Fig. 11(c,d), take the median SS-RSRP and SS-SINR within each 20 m bin and height. Subtract the 400 m medians from the 500 m medians **before** taking the median across bins. Opposite changes require a strictly negative product. The two-height footprint yields 180 of 701 bins; requiring all four heights yields 15 of 74. As a sensitivity check, retain only one-to-one, mutually nearest horizontal neighbours without ties and no farther than 5 m apart. The file gives 147 opposite signs in 593 such pairs. These are descriptive comparisons without synchronized sampling. Do not publish coordinates, matched rows or private source files.

For Fig. 12, run `python scripts/summarize.py` and compare [component terms](../resources/height_counts.csv) with [per-value links](../resources/height_results.csv). MAC contributes two restricted values; OUT contributes two service outcomes only. The pooled TR and PARK errors have no height assignment. The [calibration diagnostics](../resources/calibration.csv) provide the 16 numbers in Fig. 7(d) separately. The [extension audit](../resources/extension_audit.csv) records unresolved matches as well as verified pointers.
