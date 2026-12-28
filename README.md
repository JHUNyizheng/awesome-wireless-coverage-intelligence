# Radio Map Estimation from 2D to 3D: A Survey of Methods, Benchmarks, and Open Resources

[中文](README_zh.md) · [Start with a worked example](tutorials/getting_started.md) · [How to reproduce a comparison](tutorials/reproducibility_protocol.md)

This directory accompanies an anonymous survey manuscript. It follows a receiver from a street to a rooftop and an aerial route. It indexes original releases and links, never copies papers, observations, models or third-party software. The repository URL is unchanged.

## Which measurements support a height claim?

[Receiver bands](resources/receiver_bands.md) · [42 experiments and source facets](resources/height_evidence.csv) · [Row-by-row assignments](resources/height_results.csv) · [Counts](resources/height_counts.csv)

Version **v0.4.0** integrates [16 studies](resources/extension_audit.csv) into one 182-work index. The [crosswalk](resources/reference_crosswalk.csv) links this survey’s reference numbers and citation locations to the previous numbering. The 16 include 14 published papers and two preprints. Two records rely on abstracts alone.

Three additions connect to identifiable research materials. [Agile 5G](resources/cards/agile5g.md) has two scenario archives in one CC BY 4.0 deposit. The [Macao study](resources/cards/macaopife.md) describes a request procedure. The [antenna study](resources/cards/aerpaw.md) reuses two listed measurement sets. Its LTE processing and pattern plotting entries have no separate software grant confirmed here. We could not match study-specific materials for the other 13. See the [extension notes](resources/extension.md) for the audit boundary.

Of 100 transcribed values from 22 protocols, **56 are height-specific estimation results from six studies**. Eight describe the terrestrial reference, 30 are below 120 m, 17 are at 120 to below 300 m, and one is at 300–600 m. The last is a relative PSNR gain at 400 m in a preprint. Another 36 results lack a separate height assignment; six describe service coverage and two describe outage. The [16 signed calibration differences](resources/calibration.csv) in Fig. 7d are separate.

The [protocol join](resources/height_results.csv) traces 49 of the 56 estimates to components with unclear terms, four to no confirmed component and three to restricted data. Two studies using SpectrumNet account for 39 values. The 48 publications grouped by receiver height in Table X form a separate population: 15 link to 24 components and seven link to at least one openly licensed item.

## Find an experiment

- [Browse by receiver height and test](resources/height_tests.md) · [182 study roles and limits](resources/receiver_height_matrix.csv) · [68 version checks](resources/version_matches.csv)
- [182 papers and preprints](resources/papers.md) · [Screening decisions](resources/screening.csv) · [210 original coding records](resources/core_coding_matrix.csv)
- [39 datasets](resources/datasets.md) · [33 code entries](resources/code.md) · [12 model entries](resources/models.md) · [6 local demonstrations](resources/demos.md) · [23 evaluation procedures](resources/protocols.md)
- [32 benchmark families](resources/cards/README.md) · [22 protocols](resources/benchmark_result_card_ledger.md) · [100 transcribed values](resources/reported_values.csv) · [Pinned author versions](resources/source_versions.csv)
- [Verify the tabulated comparisons](scripts/compare_reported.py) · [Recalculate the three descriptive examples](tutorials/reproducibility_protocol.md) · [Local input checker](scripts/check_examples.py)
- [Low-altitude tests](resources/low_altitude_3d_coverage.md) · [Teaching inputs and checksums](resources/teaching_inputs.csv) · [Data dictionary](resources/artifact_index.md)

**Why distinguish the tests?** SpectrumNet's plane comparison gives the estimator 50 readings at the requested height. RadioLAM spreads 50 over three layers. A missing local layer and an altitude never used for fitting require different evidence. See the [worked comparison](resources/cards/radiolam.md) and [height protocol](tutorials/low_altitude_benchmark_workflow.md).

## What the snapshot counts

Unit | Evidence on 2026-12-28 | Limit
---|---|---
Publication | 110 of 210 baseline records retained; 72 added. Of 182 works, 52 link to materials, 50 to public listings, 44 to primary releases (42 publicly listed), and 23 to at least one openly licensed component. | Material availability remains unresolved for 130 works. A DOI redirect is not proof of free full text.
Component | 113 distinct scoped entries at 59 entry addresses: 41 open, 12 restricted and 60 unclear-license. | Access to a file does not imply permission to redistribute it. An application entry point is not a hosted demo.
Benchmark family | 17 of 32 list data, code and an evaluation procedure. Six also list a trained state, including by-request models. Five have an openly licensed entry in each of the first three categories. Two do in all four. | Family coverage does not certify a matched set or a reproduced score.

Review the [143 associations](resources/relationships.csv), [component ledger](resources/artifact_availability_ledger.csv), [publication index](resources/publication_artifact_alignment.csv), [scorecard](resources/reproducibility_scorecard.csv) and [family table](resources/benchmark_families.csv). The [five contextual links](resources/context_only.csv) are excluded from the counts. These are separate denominators, not a field-wide openness rate.

## Reuse and verification

The [status definitions](resources/open_artifact_taxonomy.md) explain the difference between automated responses, agent-assisted source inspection and dated human review. A blank human-review date means pending. The [frozen checks](resources/entry_checks.csv) remain separate from [current URL checks](resources/link_check_latest.md). For a version-sensitive comparison, use the revision in the ledger. None of the model scores is marked as independently replayed.

The [tutorials](tutorials/getting_started.md) describe the original calculations, including which masks were scored. The [validation instructions](PUBLISHING.md) cover metadata, live URL checks and archive integrity. See [contributing](CONTRIBUTING.md) for corrections.

The [license](LICENSE) covers authored documentation and index metadata. Consult each original provider's terms before obtaining or reusing data, software, or parameters. Cite the original works. [CITATION.cff](CITATION.cff) describes this index, not a published article. The earlier, broader collection remains in Git history at `f77311a`.
