# Extraction, construct mapping and moderator selection

## Use the evidence chain

Follow the user's workbook where one exists. The bundled `../assets/coding-sheet-template.xlsx` separates source material from analysis. Its worksheets are blank inputs except for the optional moderator dictionary. Each table has a different unit.

| Sheet | One row represents | Link or action |
|---|---|---|
| search_log | One search execution or update | Keep the exact search without authentication parameters. Record returns, exports and gaps separately. |
| screening | One source record | Retain duplicate links and a stable PaperID for the report. Preserve decisions at successive stages. |
| eligibility | One report–study pair | Record the empirical eligibility decision, statistics available, missing inputs, evidence location and coding status. |
| raw_extraction | One candidate effect | Use PaperID, StudyID, Sample ID and Effect Size Number. Preserve the original endpoints, direction, treatment and comparator. |
| raw_statistics | One reported item | Retain the same four identifiers for each statistic describing the effect. Store the verbatim value and qualifier, test specification, groups, analytic sample size and source location. |
| moderator_library | One optional example field | Use this as a starting vocabulary. Select only variables relevant to the focal contrast. |
| moderator_framework | One defined project field | Specify type, level, target, rationale, source, reference category, missingness and coding method before assignment. |
| moderator_values | One field value for a defined unit | Retain the source wording, derived value, reason for missingness, evidence and derivation. Join applicable fields to the analysis file at their declared level. |
| construct_dictionary | One canonical construct | Preserve definition, facets, aliases, inclusion, boundaries and role. |
| endpoint_map | One endpoint of an effect per mapping version | Retain the original field, construct, facet, role, evidence and decision. |
| effect_sizes | One analysis candidate after mapping | Derived input for validation and conversion. Retain identifiers and source links. |
| adjudication_log | One disputed decision | Record the basis and affected records. Distinguish proposed revisions from adopted rules. |

A report may describe multiple studies. A study may contain multiple samples. Multiple reports can draw on one sample. Preserve local identifiers and assign globally unique stable sample and effect keys. Check near-duplicates, overlapping periods, multi-arm comparisons, repeated measures and shared controls before counting.

## Document the study design before extraction

Use the following fields in the bundled workbook. For a different workbook, map equivalent fields in a working copy. Keep source records for exclusions and unresolved decisions.

| Sheet | Evidence for an effect entering analysis |
|---|---|
| `screening` | Link by `PaperID`. Save `Abstract` when available. Use `Abstract status` for missing text. For `advance` or `进入全文获取阶段` in `Screening decision`, record an empirical clue or the reason the title or topic warrants retrieval in `Reason`. |
| `eligibility` | Link by `PaperID` and `StudyID`. Record who collected the data and the questionnaire or manipulation procedure in `Notes`, with a page or section in `Source location`. For verified studies, enter `1` in `Original empirical study` and `Full text assessed`. Use `primary survey` or `primary experiment` in `Design`. Mark `Coding status` as `ready` or `可进入编码` only after the design and other eligibility checks pass. |
| `effect_sizes` | Carry the matching IDs and verified `design` code into each eligible row. Preserve subtypes in `raw_extraction` under `Design Type`. Classify an experiment with questionnaire outcomes as `primary experiment` for the manipulated contrast. Count each effect once. |

Keep plausible reports even with no abstract or explicit method clue. A reason such as “Title matches the focal comparison, methods unknown” is sufficient. Leave missing text blank. Exclude reports clearly relying entirely on secondary data. Establish each study's design and data source from the full text.

A primary survey requires new questionnaire responses. A primary experiment requires a manipulation and comparison carried out for the study. Exclude secondary data even if originally collected by survey or experiment. Separate mixed studies and verify the source of the specific effect. Withhold inseparable estimates. For decisions and examples see `research-workflow.md`.

The bundled validator checks the two design codes and study IDs. For a workbook containing screening or eligibility logs it also checks the linked evidence fields. For standalone analysis files, check the two source records separately. Always read the passages to verify their meaning. A filled field alone cannot establish eligibility.

## Extract before assigning theoretical roles

- Preserve titles, first author, publication type, journal, year, design, country and reported demographic categories. Distinguish enrollment from the analytic N for each estimate.
- Keep both original variable names, definitions, measurement items or manipulations, reliabilities and timing. Preserve established instrument structure. Record adaptations actually reported. Missing items or reliability estimates stay missing.
- Keep `deleted`, `Aggregated Construct 1` and `Aggregated Construct 2` blank at extraction. Log later exclusion decisions and keep the source row intact. A threshold such as `p < .05` stays text. In `raw_statistics` store the qualifier explicitly. If the numeric field contains the bound, read it only with that qualifier. Exclude inequality bounds from any exact-p conversion.
- When statistics from the same sample might describe the same estimate, assign a provisional candidate ID and mark it unresolved. Compare variables, time, analytic N, df, model and direction. Link equivalent representations under one final effect ID. Split distinct estimates with a common dependence key. Retain the crosswalk and count unresolved candidates separately from confirmed unique effects.
- On mapping, Variable1 and Variable2 are endpoints. A mediator may be the response to an exposure in one row and the predictor of an outcome in another. Keep measured correlations distinct from contrasts even if both are expressed as r. Do not require a control group for a bivariate correlation.
- Map one primary construct per endpoint within each analysis. Retain lower-order facets and indicate ambiguous, mixed or composite measures. Compare coverage under narrower definitions using underlying scale content. Exclude duplicate representations of an estimate from the same synthesis.
- For coverage, count unique source variables, effects, independent samples and reports per construct, facet and path. Name the denominator for each proportion and the samples shared across cells. Annotate evidence gaps before choosing pooled, exploratory or infeasible analyses.

## Build a usable moderator framework

For each variable specify a target relationship, direction if defensible, conceptual definition, observation level, timing, representative full-text location, source or theory, coding rule and reference category. Distinguish a descriptive text field, an empirical moderator, an adjustment variable and a proxy. Group by mechanism or design as relevant to the study. Candidate families include participants, methods, treatment or technology, task or product, setting and country. Fields in the workbook library illustrate coding possibilities. They do not define a required model.

1. **Missingness.** Distinguish explicit absence, unreported, ambiguous and structurally inapplicable. Keep NR, unclear and NA in separate source-status fields. A dummy analysis column contains 0, 1 or blank. Only apply NR → 0 when the codebook explicitly defines the indicator that way. Retain the raw value and identify the assumption in Methods. A documented presence indicator differs from the underlying behavior.
2. **Thresholds.** Use the exact inequality, measurement unit and tie handling in the protocol. Keep continuous measures as reported. A majority threshold of > 50% differs from ≥ 50%. Never apply one project's cohort dates, sample composition checks, country groupings or event year to another.
3. **Levels.** Code focal contrasts in mixed designs. Distinguish manipulated conditions from measured dispositions. Keep prior orientations apart from perceptions measured after treatment. A sample share describes the sample. Its coefficient does not identify an individual effect.
4. **Derivations.** Store a proportion and a percentage under different names. Verify denominator and other reported categories before converting. Keep collection dates distinct from publication year. Document and label proxy lags. Mean collection year minus mean age approximates a mean birth year, not the proportion of participants in a cohort.
5. **Country indicators.** Verify the original provider, edition, release date, score or rank direction, country key and year-matching rule. Store unmatched cases explicitly. For multinational samples use a prespecified rule with documented country weights or a defensible assignment. Flag proxies. Do not substitute the author's affiliation for the sample location. Income classification and geographic region answer different questions.

## Transfer to an analysis input

Map PaperID to `publication_id`, StudyID to `study_id`, the global sample key to `sample_id` and the global effect key to `effect_id`. Derive `predictor` and `outcome` from the agreed relationship. Import a single numeric source statistic into `effect_size`, set `effect_size_type` to its actual metric, and keep the other statistics linked. Label a Fisher transformation explicitly, since a test z has a different meaning. Store the analytic sample size under `n`, and group sizes and test degrees of freedom separately.

Use the bundled JSON schema only for the matching analysis sheet. Adapt a copy for other data structures, effect families or thresholds. The converter supports a subset of correlations and independent-group approximations. Check its assumptions before use. The raw ledger may contain incomplete rows by design. A validation failure is a request to investigate the analysis input, never an exclusion criterion for a source.
