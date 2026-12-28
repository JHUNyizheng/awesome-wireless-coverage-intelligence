# From a paper to a controlled comparison

Start with [the list of studies](../resources/papers.md) and filter [the publication index](../resources/publication_artifact_alignment.csv) by key. The [associations](../resources/relationships.csv) give the reason a record is linked. Open the corresponding JSON in [the family directory](../resources/cards/README.md) and check its license, revision and intended operation.

## Example 1: why 50 samples can mean two experiments

Zhang2024SpectrumNet, Table V, uses 50 observations in one 128 × 128 target plane. The nominal fraction is 0.305%. Liu2026RadioLAM, Table V, uses 50 over three planes of that size, nominally 0.102%. Neither nominal denominator removes built-up cells. Verify the sampler's eligible mask before calling either fraction a sampling probability. Follow [the test script guide](../resources/cards/radiolam.md).

## Example 2: a layer that was never observed

In the BDFlow preprint, the 108 m test lies inside the 1–120 m training range. Tests at 150 and 200 m lie outside it. The 150 m MAE is smaller than the error at some lower, interior heights. To assess a new claim, record both training and local observation heights. See [the decision table](low_altitude_benchmark_workflow.md).

## Example 3: same height, different flights

Filter [height rows](../resources/height_results.csv) to Lake. XL-I scores the original 120 m flight (4.74 dB). XL-R scores both new and stale predictions on a second flight. The MAE difference is 6.38 − 5.22 = 1.16 dB. Comparing either with the first value also changes the observations. The separate GZ test changes city and equipment.

## Which calculation do you want to repeat?

- [Transcribed values](../resources/reported_values.csv) and the [protocol table](../resources/benchmark_performance_disclosure.csv) recover the tabulated comparisons.
- [Teaching files](../resources/teaching_inputs.csv) and the [recipe](reproducibility_protocol.md) support independent descriptive calculations.
- Repeating a model score also needs compatible upstream code, states, data and partitions. No benchmark model rerun is claimed.

The 400 and 500 m LACN entries summarize measurements. In the same 74 bins their median powers are −88.13 and −89.72 dBm and their median signal quality values are 9.19 and 5.47 dB. These observations are not estimator errors. For the height-specific numerical comparisons, trace `protocol_components` in [the assignment table](../resources/height_results.csv) to the material ledger. An open benchmark elsewhere in a family does not release a particular test split.

Consult [the status guide](../resources/open_artifact_taxonomy.md) before downloading. Obtain all external files from the named provider under their terms.
