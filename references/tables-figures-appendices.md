# Tables, figures and appendices

## 1. Choose what readers need

Start with the latest author instructions and editable exemplars. Identify the exact purpose of each exhibit and where readers will use it. A small review may need only a coding table and synthesis table. A more complex study may add path, moderator, scenario and implication tables. Number after selection. Retain the working output separately from the publication selection. Never insert a hypothesis summary, secondary model or appendix automatically.

## 2. Table designs

### Constructs and moderators

Prefer one continuous table with **Construct | Definition | Aliases/Coding rules**. Use italic full-width group rows for focal constructs and project-specific moderator families. Repeat headers across pages. Use the same display name as the conceptual figure and Results.

- Define the construct academically. Specify the property, its referent, relevant level and why it can distinguish studies. Cite an appropriate original or authoritative source for a substantive definition. Cite the actual data provider for an external index. An operational flag can be defined directly.
- Give aliases, scale examples or eligible variants for focal constructs. Keep the decision rule compact. For a binary moderator use `1 = [condition]` and `0 = [reference]`. Preserve the exact equality boundary. Give units and direction for continuous fields and all levels for categorical fields. Record missing and inapplicable values separately.
- Do not imply a theory citation validates a project-specific cutoff. Put exceptional cases and derivations in a note or coding manual. Keep the public table readable.

### Effect size integration

For a correlation synthesis one possible header is **Relationship | k | n | r | r_obs | r_max | r_min | 95% CI | Q | I² | FSN**. Substitute the actual metric, interval and heterogeneity measures. Add raw counts, τ², PI or diagnostics when they help interpretation. Show only quantities actually available.

Define whether k counts effect sizes, independent samples or studies. Define n and the handling of repeated samples within each row. State the actual estimation, weighting and uncertainty method. Explain whether r_obs is an uncorrected pooled effect, arithmetic mean or another reported statistic. Identify the scale and unit behind the maximum and minimum. Do not invent missing estimates or infer the observed mean by reversing an adjustment.

In the note distinguish the CI for the mean from the PI for a new effect, Q as a heterogeneity test and I² as relative heterogeneity. Define any significance symbols and apply them to the correct statistic using unrounded p values. Report FSN only for applicable relationships. Explain a verified zero under the actual test. A dash means omitted or inapplicable, never zero. See `statistics-guide.md`.

### Meta-SEM results

Use **Predictor | Effect type | [Mediator columns] | [Outcome columns]** where a matrix is useful. Group direct, specific indirect, total indirect if informative, and total effects. Add R² by endogenous variable. For fewer paths, a compact path-level layout with estimate, SE, interval and p may read better. Retain the direct path in the approved model. Distinguish fixed, absent and estimated paths. Avoid presenting an unstable proportion mediated.

State standardization, primary uncertainty basis and meaningful sample-size information once. Use a single primary CI by default. Name secondary assumptions only where relevant. Explain just identification where df = 0. Otherwise report appropriate actual fit. Separate any refitted restriction from the main table.

### Moderator tests

Group rows by substantive family and distinguish design controls. Use the analysis-specific column group **b | SE | CI or p | inference df** as applicable for each modeled relationship. Add VIF, original field names, k in each binary level or continuous support where useful. Clarify the reference, scale, cluster correction and p conventions. Include the intercept, model-specific sample and cluster counts, residual variance and defined R² when available. Do not mix group means with coefficients.

### Scenario predictions

Use **Decision context | Moderator contrast | Predicted effects and intervals | Practical interpretation**. Report both levels and the common covariate settings. Use r̂ only for predicted correlations. Specify whether the estimate is conditional or averaged. Describe a realistic decision within the data's support. Avoid importing stages, products or examples from another article. Choose a table or figure unless each answers a different question.

### Implications and next tests

Use **Variable or decision | Key finding | Managerial or policy implication | Future research direction**. Link each recommendation to a finding, actor and context. Propose a test with a meaningful contrast and endpoint. Use prose when a table would merely repeat the Discussion.

## 3. Figure designs

### Conceptual framework

Use a unified black-and-white diagram when relationships share constructs. Place predictors, mediators and outcomes in aligned columns. Use the authorized number of each. Draw direct and mediated paths once. Use a small second line for a binary contrast when requested. Keep arrows free of coefficients and commentary. Do not add a directed link between parallel mediators. A fitted residual covariance or exploratory ordering can be described in Methods.

Put a compact **Moderators** block alongside the relationship it qualifies. Show each named moderator from the specified model, grouped into aligned families, with slightly smaller, closely spaced readable text. Point the moderation arrow at the correct edge. If a line represents a pooled contrast and a conditional path in different analyses, distinguish these meanings in the surrounding text. Avoid implying a duplicate direct path or path-specific moderation. Omit unwanted alternatives, redundant panels, legends and captions. For standalone artwork supply only the requested files.

### Estimated structural model

A results diagram can display coefficients and p values or intervals. Distinguish significant and nonsignificant paths by line style when requested. Explain the convention. Preserve important estimated null paths. Compare the diagram with the actual model syntax and result table.

### PRISMA

Use the [appropriate PRISMA flow structure](https://www.prisma-statement.org/prisma-2020-flow-diagram) for the design. Preserve parallel sources, update searches and multiple reports per study. Do not force separate logs into a single funnel. Within comparable units check the arithmetic.

- Unique records screened equal identified records less documented pre-screening removals for the accounted stream.
- Screened records split into excluded, retained and pending decisions. Map retained records to reports before calculating retrieval totals.
- Reports sought split into retrieved, unsuccessful and pending. Retrieved reports split into assessed and awaiting assessment.
- Assessed reports split into exclusions by one primary reason, inclusions and unresolved cases. Separately count studies, independent samples, eligible reports for coding and contributors to each synthesis.

For an intermediate diagram show pending downstream work explicitly. A partial title-screen list or curated candidate register cannot be treated as the denominator for a full database search. Keep a visible break or separate panels when counts cannot be linked. The bundled `generate_prisma.py` supports a single reconciled stream. Set `stage` in a copy of `../assets/prisma-counts.json`. Keep English labels for this plotting utility. For separate streams, nonunique record-to-report links, or other language requirements, use a custom diagram.

| Stage | Inputs in addition to earlier stages |
|---|---|
| `screening` | Identified and removed counts, `screened`, `screened_excluded` and any `screening_pending` |
| `retrieval` | `reports_sought`, `not_retrieved` and any `retrieval_pending` |
| `eligibility` | `full_text_assessed`, `full_text_exclusion_reasons`, `included_reports` meaning eligible at this stage and any `eligibility_pending` |
| `complete` | Reconcile decisions, resolve pending counts, and add verified `included_studies`, `independent_samples`, `synthesis_reports` and `effects` where available |

Omit unknown downstream fields. The tool never infers study counts from report counts. Pending fields default to zero, so supply them explicitly for unfinished decisions. Inspect labels after rendering.

### Data figures

Use deterministic plotting from verified data. The templates contain illustrative values only. For a forest plot display study labels, estimates and intervals. Add a clearly identified pooled row and PI when available. Set the reference to zero on additive or log scales and one on raw ratio scales. In a funnel plot use compatible effects and SEs and an explicit model center. Treat contours as descriptive. For fitted scenarios label levels, intervals, scale and any comparison line. Separate original and transformed scales. In `generate_meta_figures.py` use `--null 1` for a forest plot on the raw ratio scale. For a funnel plot supply exactly one distinct model center under `pooled`. For predictions, `--bars` takes two ordered rows per moderator, low then high. Use `--average` with a verified model mean in the same units. Omit both flags for a point-and-interval plot. Use a labeled influence plot if it changes interpretation.

## 4. Supplement and final check

Choose the smallest set that permits evaluation and reproduction. Put search information, included-study identifiers, coding rules, matrix coverage, diagnostic details and requested sensitivities where they are actually available, including a permitted repository. Respect deliberate deletions. Flag a reporting gap privately if no accessible location remains. Never state that a removed file or section is available.

- For an outlier comparison, show the rule, units excluded and matched estimates only after a legitimate rerun. For a restricted model, state the precise constraint and compare the refitted estimates on the same evidence base.
- Match existing numbering conventions. After deletions or additions check every reference, contents page, anchor, heading and callout in both documents. Keep main and supplementary results aligned.
- Use editable black text and sparse horizontal rules, no color, fill, shading or decorative borders. Default to Times New Roman 12 pt and SimSun 12 pt, single line spacing and compact cell padding. Reflow or rotate wide tables before reducing legibility. Keep units, signs, superscripts, definitions and notes together.
- Export vector artwork where possible and a high-resolution PNG if requested. Inspect the rendered manuscript and supplement at intended print size. Fix broken rows, cropped labels, line crossings, misplaced captions, missing fonts, blank pages and isolated headings. Where captions are required place them in the document unless instructed otherwise.
