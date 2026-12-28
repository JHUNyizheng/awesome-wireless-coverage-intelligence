# Radio Map Estimation from 2D to 3D: A Survey of Methods, Benchmarks, and Open Resources

[中文](README_zh.md) · [Start with a worked example](tutorials/getting_started.md) · [How to reproduce a comparison](tutorials/reproducibility_protocol.md)

This directory accompanies an anonymous survey manuscript. It follows a receiver from a street to a rooftop and an aerial route. It indexes original releases and links, never copies papers, observations, models or third-party software. The repository URL is unchanged.

## Which measurements support a height claim?

[Receiver bands](resources/receiver_bands.md) · [24 experiments and source facets](resources/height_evidence.csv) · [Row-by-row assignments](resources/height_results.csv) · [Counts](resources/height_counts.csv)

The v0.3.0 update adds 14 published works to v0.2.0. It distinguishes the heights sampled, the information available for fitting, and the levels scored. A map shown at 500 m does not establish a 500 m error. Of 93 selected values, 54 give an estimate-specific comparison at one height: eight at the terrestrial reference, 30 below 120 m, 15 from 120 to below 300 m, and one between 300 and 600 m. The last is a relative PSNR gain at 400 m in a preprint. Six other values describe service coverage; 33 are unassigned by height. These are row counts, not research totals.

The [per-result record](resources/height_results.csv) links each value to the materials of that exact protocol. Of 54 height-specific estimates from five studies, 49 link only to materials with unclear terms, four have no matched component, and one links only to restricted datasets. These counts repeat shared sources, including one benchmark used for 39 values. They are not counts of independently released data.

In the group of 34 works classified by varying receiver height, 12 are linked to 20 distinct components. Five works have at least one explicitly open component. This group differs from the selected experiments above, which also draw on route, simulation and application studies.

## Find an experiment

- [Browse by receiver height and test](resources/height_tests.md) · [166 study roles and limits](resources/receiver_height_matrix.csv) · [62 version checks](resources/version_matches.csv)
- [166 papers and preprints](resources/papers.md) · [Screening decisions](resources/screening.csv) · [210 original coding records](resources/core_coding_matrix.csv)
- [37 datasets](resources/datasets.md) · [31 implementations](resources/code.md) · [12 model entries](resources/models.md) · [6 local demonstrations](resources/demos.md) · [23 evaluation procedures](resources/protocols.md)
- [30 benchmark families](resources/cards/README.md) · [19 protocols](resources/benchmark_result_card_ledger.md) · [93 transcribed values](resources/reported_values.csv) · [Pinned author versions](resources/source_versions.csv)
- [Verify the tabulated comparisons](scripts/compare_reported.py) · [Recalculate the three descriptive examples](tutorials/reproducibility_protocol.md) · [Local input checker](scripts/check_examples.py)
- [Low-altitude tests](resources/low_altitude_3d_coverage.md) · [Teaching inputs and checksums](resources/teaching_inputs.csv) · [Data dictionary](resources/artifact_index.md)

**Why distinguish the tests?** SpectrumNet's plane comparison gives the estimator 50 readings at the requested height. RadioLAM spreads 50 over three layers. A missing local layer and an altitude never used for fitting require different evidence. See the [worked comparison](resources/cards/radiolam.md) and [height protocol](tutorials/low_altitude_benchmark_workflow.md).

## What the snapshot counts

Unit | Evidence on 2026-12-28 | Limit
---|---|---
Publication | 110 of 210 baseline records retained; 56 added. Of 166 works, 49 have associated components. Of those, 48 have a public listing, 41 have a primary association and 21 have at least one openly licensed component. | Material availability remains unresolved for 117 works. A DOI redirect is not proof of free full text.
Component | 109 distinct scoped entries at 55 release pages: 40 open, 11 restricted and 58 unclear-license. | Access to a file does not imply permission to redistribute it. An application entry point is not a hosted demo.
Benchmark family | 17 of 30 list data, code and an evaluation procedure. Six also list a trained state, including by-request models. Five have an openly licensed entry in each of the first three categories. Two do in all four. | Family coverage does not certify a matched set or a reproduced score.

Review the [136 associations](resources/relationships.csv), [component ledger](resources/artifact_availability_ledger.csv), [publication index](resources/publication_artifact_alignment.csv), [scorecard](resources/reproducibility_scorecard.csv) and [family table](resources/benchmark_families.csv). The [five contextual links](resources/context_only.csv) are excluded from the counts. These are separate denominators, not a field-wide openness rate.

## Reuse and verification

The [status definitions](resources/open_artifact_taxonomy.md) explain the difference between automated responses, agent-assisted source inspection and dated human review. A blank human-review date means pending. The [frozen checks](resources/entry_checks.csv) remain separate from [current URL checks](resources/link_check_latest.md). For a version-sensitive comparison, use the revision in the ledger. None of the model scores is marked as independently replayed.

The [tutorials](tutorials/getting_started.md) describe the original calculations, including which masks were scored. The [validation instructions](PUBLISHING.md) cover metadata, live URL checks and archive integrity. See [contributing](CONTRIBUTING.md) for corrections.

The [license](LICENSE) covers authored documentation and index metadata. Consult each original provider's terms before obtaining or reusing data, software, or parameters. Cite the original works. [CITATION.cff](CITATION.cff) describes this index, not a published article. The earlier, broader collection remains in Git history at `f77311a`.
