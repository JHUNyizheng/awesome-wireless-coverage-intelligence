# Reading the resource index

The repository accompanies *Radio Map Estimation from 2D to 3D: A Survey of Methods, Benchmarks, and Open Resources*. The snapshot is dated 2026-12-28. Its unit is a work, a component, a relationship or a family, depending on the file.

File | Primary key | Meaning
---|---|---
[Added papers](extension_audit.csv) | key | 16 source inspections, including unresolved matches. [Scope](extension.md).
[Reference numbers](reference_crosswalk.csv) | key | Current and historical numbers and locations.
[Calibration diagnostics](calibration.csv) | height_m and radius_m | 16 signed differences outside the 100 comparison values.
[Height cases](height_evidence.csv) | experiment | 42 selected cases from 36 papers. Distinguish measurement, fitting, available inputs, held-out targets and reported scores. Only discrete levels are enumerated in the two final height fields; use the free text for ranges.
[Value classifications](height_results.csv) | value_id | 100 values categorized by measurement basis, outcome and source. The [interval summary](height_counts.csv) cross-tabulates height-specific estimation values against protocol-level component terms. `protocol_components` gives the exact set linked to this comparison. `linked_terms` is the common grant status, `mixed` when statuses differ or `unmatched` when no association was confirmed. `scoped_open_components` lists only explicitly open IDs. `original_score_replayed` is independent of availability.
[Dataset terms](dataset_terms.csv) | record_id | DataCite rights and version records for 11 dataset records. DOI landing pages need not be downloadable.
[Spatial evidence](receiver_height_matrix.csv) | key | 182 entries, one per reference. The numbers and explicit citation locations refer to the December 28 anonymous draft. Each row gives the role, spatial support, use and limits of the cited evidence. Grouped [reading guide](height_tests.md).
[Version checks](version_matches.csv) | key | Compare the registered article and arXiv titles and family-name sequences. 57 pairs agree after normalization; 11 include at least one difference. A spelling match does not establish matching results. Six pairs are direct DataCite citations.
[Original matrix](core_coding_matrix.csv) | citation_key | 210 baseline codes, with the original descriptive axes and the revised screening decision. Free-text internal notes are omitted. Legacy roles describe the earlier review, not the current categories.
[Screening](screening.csv) | key | All 210 starting entries plus 72 targeted additions. The decision selects 110 retained and 72 additional publications. Excluded entries are outside the active DOI/link denominator.
[Publication index](publication_artifact_alignment.csv) | key | 182 DOI and registry records, selected author versions, roles and associated IDs. Author-version coverage is a lower bound. A resolved DOI does not imply free access.
[Related links outside the counts](context_only.csv) | canonical_url | Five context-only pages: related paper, library, alternate release or unconfirmed implementation. Each row explains its exclusion.
[Associations](relationships.csv) | record_id and key | 143 primary, attribution, input, organizer, catalogue or reuse links. Reuse is not release by the later author.
[Components](artifact_availability_ledger.csv) | record_id | 113 scoped entries. Each includes a source URL and path or item name, access, license, revision, check date, human-review field and supported operation.
[Scorecard](reproducibility_scorecard.csv) | work | 52 matched papers. Empty fields mean unverified, not unavailable.
[Families](benchmark_families.csv) | family | 32 groups. The three components are data, implementation and evaluation procedure. The fourth is a trained state. Boolean coverage is existential within a family.
[Studies](benchmark_performance_disclosure.csv) | protocol_id | 22 protocols. Join the 100 [transcribed values](reported_values.csv) by protocol_id. The used_in column gives the principal destination in the manuscript. Multiple entries in the same experiment can have different units. Run the [arithmetic check](../scripts/compare_reported.py) before updating a figure.
[Teaching inputs](teaching_inputs.csv) | figure | Three versioned files for independent descriptive examples. AIRWISE is not counted as a release of one of the 182 works. The other two reuse indexed components.
[Source versions](source_versions.csv) | key | The exact preprint or author version behind version-dependent tabulations.
[Entry checks](entry_checks.csv) | url | Frozen network observations: 182 DOI handles, 182 registry records, 68 arXiv records and 59 component addresses. One request procedure shares the paper DOI, giving 490 unique entries. [Maintenance checks](link_check_latest.csv) also test the five context-only URLs, version links, teaching input, repository and license.
[Summary](summary.json) | field | Counts behind the paper. The field paper_link_checks counts the 432 paper, registry and author-version entries only. Eleven dataset rights records are checked separately. It is not a count of successful downloads.

## Browse

[Height and test](height_tests.md) · [Papers](papers.md) · [Data](datasets.md) · [Code](code.md) · [States](models.md) · [Local demos](demos.md) · [Evaluation](protocols.md) · [Families](cards/README.md)

Each generated JSON file describes one component. Its support fields concern only the indicated entry. Family-level questions use the family table. The [schema](../schemas/resource_card.schema.json) reserves a nullable field for a dated human review; a null value is never filled from an automated timestamp.

## Interpreting the height matrix

The matrix describes evidence used **in this survey**. The spatial role identifies the variable of interest. The information role describes the input to an estimator or the role of the work, such as acquisition or a downstream task. A paper can contain more experiments than the ones indexed here. The boundary column records a limitation of the inference the reader can draw, not a judgment about the paper. Semicolons separate locations, components and protocol IDs. Locations refer to explicit citations; Fig. 6 credits a separate teaching dataset, outside the paper count.

The three binary discovery fields record link extraction from available PDFs (61), the original inspection of arXiv HTML (54), and receipt of OpenAlex abstract metadata (141). The first two overlap in 13 papers. They identify 102 distinct records checked by one or both link-discovery routes. A value of zero does not establish that a resource is missing. An abstract or identifier is not a full-text review. We searched for linked and printed addresses and checked repositories and archives by work title and method name. A paper can have a confirmed release even when both link-discovery fields are zero.

The version comparison uses the cited DOI record and DataCite metadata for an associated arXiv identifier. Case, accents, punctuation and spacing are normalized for comparison; source-specific LaTeX can still differ. The title and family-name flags describe metadata strings. A difference can result from field boundaries or a change in authorship. Follow the cited version before using figure or table numbers. Do not count the 68 records as publications in addition to the 182.
