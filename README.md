# Radio Map Estimation from 2D to 3D: A Survey of Methods, Benchmarks, and Open Resources

[中文](README_zh.md) · [Start with a worked example](tutorials/getting_started.md) · [How to reproduce a comparison](tutorials/reproducibility_protocol.md)

This directory accompanies an anonymous survey manuscript. It follows a receiver from a street to a rooftop and an aerial route. It indexes original releases and links, never copies papers, observations, models or third-party software. The repository URL is unchanged.

## Find an experiment

- [Browse by receiver height and test](resources/height_tests.md) · [152 study roles and limits](resources/receiver_height_matrix.csv) · [54 preprint checks](resources/version_matches.csv)
- [152 papers and preprints](resources/papers.md) · [Screening decisions](resources/screening.csv) · [210 original coding records](resources/core_coding_matrix.csv)
- [26 datasets](resources/datasets.md) · [29 implementations](resources/code.md) · [11 model entries](resources/models.md) · [6 local demonstrations](resources/demos.md) · [22 evaluation procedures](resources/protocols.md)
- [27 benchmark families](resources/cards/README.md) · [13 comparisons](resources/benchmark_result_card_ledger.md) · [77 transcribed values](resources/reported_values.csv) · [Pinned author versions](resources/source_versions.csv)
- [Verify the tabulated comparisons](scripts/compare_reported.py) · [Recalculate the three descriptive examples](tutorials/reproducibility_protocol.md) · [Local input checker](scripts/check_examples.py)
- [Low-altitude tests](resources/low_altitude_3d_coverage.md) · [Teaching inputs and checksums](resources/teaching_inputs.csv) · [Data dictionary](resources/artifact_index.md)

**Why distinguish the tests?** SpectrumNet's plane comparison gives the estimator 50 readings at the requested height. RadioLAM spreads 50 over three layers. A missing local layer and an altitude never used for fitting require different evidence. See the [worked comparison](resources/cards/radiolam.md) and [height protocol](tutorials/low_altitude_benchmark_workflow.md).

## What the snapshot counts

Unit | Evidence on 2026-12-23 | Limit
---|---|---
Publication | 110 of 210 baseline records retained; 42 added. Of 152 works, 42 have associated components. Of those, 41 have a public listing, 37 have a primary association and 14 have at least one openly licensed component. | Material availability remains unresolved for 110 works. A DOI redirect is not proof of free full text.
Component | 94 distinct scoped entries at 43 release pages: 27 open, 10 restricted and 57 unclear-license. | Access to a file does not imply permission to redistribute it. An application entry point is not a hosted demo.
Benchmark family | 16 of 27 list data, code and an evaluation procedure. Six also list a trained state, including by-request models. Four have an openly licensed entry in each of the first three categories. Two do in all four. | Family coverage does not certify a matched set or a reproduced score.

Review the [108 associations](resources/relationships.csv), [component ledger](resources/artifact_availability_ledger.csv), [publication index](resources/publication_artifact_alignment.csv), [scorecard](resources/reproducibility_scorecard.csv) and [family table](resources/benchmark_families.csv). The [five contextual links](resources/context_only.csv) are excluded from the counts. These are separate denominators, not a field-wide openness rate.

## Reuse and verification

The [status definitions](resources/open_artifact_taxonomy.md) explain the difference between automated responses, agent-assisted source inspection and dated human review. A blank human-review date means pending. The [frozen checks](resources/entry_checks.csv) remain separate from [current URL checks](resources/link_check_latest.md). For a version-sensitive comparison, use the revision in the ledger. None of the model scores is marked as independently replayed.

The [tutorials](tutorials/getting_started.md) describe the original calculations, including which masks were scored. The [validation instructions](PUBLISHING.md) cover metadata, live URL checks and archive integrity. See [contributing](CONTRIBUTING.md) for corrections.

The [license](LICENSE) covers authored documentation and index metadata. Consult each original provider's terms before obtaining or reusing data, software, or parameters. Cite the original works. [CITATION.cff](CITATION.cff) describes this index, not a published article. The earlier, broader collection remains in Git history at `f77311a`.
