# Research Workflow for a Publishable Meta-Analysis

## Contents

1. Scoping and contribution design
2. Search protocol
3. Screening and sample independence
4. Construct dictionary and coding manual
5. Effect-size extraction
6. Reliability and adjudication
7. Reproducibility package
8. Common failure modes

## 1. Scoping and contribution design

Start with a specific decision or disputed theoretical claim. A defensible meta-analysis usually addresses one or more of these problems.

- fragmented and inconsistent estimates
- incomplete coverage of constructs or outcomes
- uncertainty about mechanisms or indirect effects
- uncertainty about boundary conditions and generalizability.

When scoping a new project, use this contribution map.

| Prior literature does | Prior literature misses | Meta-analysis adds | Analysis required | Managerial or policy value |
|---|---|---|---|---|

A strong project integrates the literature through a coherent taxonomy or process model. It should be possible to state the central contribution without referring to sample size or statistical significance.

### Unit-of-analysis decisions

Keep the units distinct at each level.

- publication unit
- independent sample unit
- effect-size unit
- relationship unit
- construct level
- temporal level
- country or context level.

Do not equate publication with independent sample. One paper may contain multiple independent samples, and multiple papers may report the same sample.

### Conceptual framework design

Possible organizing frameworks include the following.

1. **Comparative architecture** Compare the relative effects of multiple antecedents on shared outcomes.
2. **Process architecture** antecedent → mediator → outcome, with moderators on selected paths.
3. **Journey or stage architecture** distinguish effects across ordered stages or outcome classes.
4. **Technology or intervention taxonomy** classify design features, mechanisms, presentations, or data sources.
5. **Contingency architecture** organize moderators into theory-based families that explain why effects vary.

Avoid frameworks that combine constructs solely because they are statistically available.

## 2. Search protocol

### Search sources

Select complementary sources appropriate to the review.

1. bibliographic databases appropriate to the field
2. discipline-specific databases
3. dissertation and thesis databases
4. conference proceedings and working-paper repositories when grey literature is eligible
5. targeted hand-searches of leading journals
6. backward citation searches
7. forward citation searches
8. searches for known scales, construct aliases, and landmark papers.

### Search-string construction

Combine relevant concept blocks and verify the coverage.

- phenomenon terms
- construct aliases
- outcome terms
- optional method terms in supplemental searches, keeping a topic search independent of design keywords
- context exclusions, if justified.

Document exact syntax separately for each database because field tags and wildcard rules differ. Record search date, database, query, filters, result count, and export file.

### Search stopping rule

Choose a transparent stopping rule appropriate to the protocol.

- final database search date
- citation chasing completed for all included studies
- targeted journal search completed through a specified issue
- no new eligible studies found in the final search iteration.

Do not claim exhaustiveness without a reproducible search log.

## 3. Screening and sample independence

### Eligibility levels

Define eligibility separately at each level.

1. **Publication level** language, date, document type, peer-review status.
2. **Study or sample level** population, context, design, intervention, exposure.
3. **Relationship level** focal constructs and direction of association.
4. **Statistic level** sufficient information to calculate the target effect size and sampling variance.

### Study design and data source

Only primary questionnaire surveys and participant experiments qualify. Keep the search broad enough to retrieve papers that describe their procedures without using these exact terms. Apply the following checks to every record, including grey literature and citation-search results.

1. **Screen for possible relevance.** Use the title, abstract and available bibliographic information. If the topic plausibly fits, advance the report unless there is a clear reason to exclude it. Any single empirical clue suffices, including “empirical study,” sample size, SEM, regression, “experiment,” “survey,” an association, a group difference or a statement of findings. A relevant title or research question can also justify retrieval when no such clue appears. If data provenance is unclear or the abstract is missing, record why the report warrants review and seek the full text. Exclude reports clearly based entirely on secondary data or other ineligible designs. When a paper may combine sources, assess its studies separately. Keep a record pending only if there is too little information to judge even possible relevance or identify the report.
2. **Read the methods for each study.** Trace the sample, who collected the data, when and for what purpose. For a questionnaire survey, verify how participants were recruited and how structured responses were obtained for this study. For an experiment, identify the intervention or manipulation, its comparison across or within participants, and the response measured. An original field experiment can measure observed behavior. An experiment need not include a questionnaire. Record a page or section supporting the decision.
3. **Decide eligibility from the full text.** Assess every study, including those omitted from the abstract. Exclude secondary analyses even when the abstract mentions a survey or experiment. Keep unresolved full-text eligibility decisions outside the included set. Document each assessed report's disposition. Count records advanced despite limited details with the other candidates for retrieval, never again as pending or included at that stage.
4. **Check the estimate.** Require a separable effect from an eligible component before quantitative synthesis. Apply the topic, population, construct, overlap and statistical criteria independently. Keep a mixed report once if it contributes at least one eligible study. Record excluded components in the study log without counting that report again as a full-text exclusion.

| Evidence available | Screening or eligibility decision |
|---|---|
| The only empirical clue is “empirical study,” “N = 320” or “we used SEM.” | Advance each case to full text. Verify the data source there. |
| A relevant title has no abstract, or the abstract states only the research question. | Advance and record the topic match. Leave unavailable details blank. |
| An abstract mentions platform data without describing their origin. | Advance. Determine whether the authors ran a new experiment or reused existing records. |
| An abstract reports SEM on a pre-existing national survey and no other study. | Exclude at screening because all data are secondary. |
| Respondents completed scales. A panel provider recruited participants for a new questionnaire fielded by the authors. | Eligible primary survey. |
| Two experiments are reported. Participants saw different displays assigned by the research team, with clicks measured during the intervention. | Eligible primary experiments. |
| The abstract mentions a survey or an experiment. The authors reanalyzed an existing national survey, past panel waves or archived experimental data. | Exclude secondary data, even when the original design would qualify. |
| Researchers analyzed pre-existing transactions, reviews, scraped posts, platform logs or administrative records. | Exclude secondary data, including analyses labeled natural experiments. |
| Interviews, focus groups, passive observation, content analysis, modeling or computer simulations supply all outcomes. | Exclude other designs. |
| The full text reports archival sales and a new experiment. | Retain only the separately reported experimental effects. Exclude the archival effects and any inseparable combined estimate. |

Distinguish a new study's original responses from secondary outcomes linked to those responses. An external country index used solely as a moderator does not change the source of a primary effect. The rule concerns evidence entering the synthesis. Background citations and methodological precedents may use other designs.

### Exclusion taxonomy

Use mutually exclusive primary reasons at full-text screening. Adapt their priority to the protocol.

1. duplicate report
2. non-empirical
3. wrong population or context
4. wrong focal construct
5. wrong outcome
6. secondary data or reanalysis of an existing dataset
7. other ineligible design
8. insufficient statistics
9. overlapping sample retained elsewhere
10. other, with explanation.

Assign one primary reason to each assessed, excluded report. Keep reports not retrieved in the retrieval stage. Keep pending decisions separate from exclusions. Record counts per source, including export limits, within-source and cross-source duplicates, and the link from retained records to reports. Reconcile each flow from actual decisions. For staged work, see `staged-prompts-zh.md` and `tables-figures-appendices.md`.

When the request focuses on statistical availability, first verify the design and original data source, then identify usable statistics without prematurely filtering endpoints. Preserve empirical eligibility separately from eligibility for coding and eligibility for each quantitative synthesis. Never report a completed search, double screening, author contact or protocol registration without evidence.

### Overlapping samples

Collect enough information to identify shared participants across reports.

- author-year
- dataset or panel name
- country and field period
- sample size
- measures and outcomes
- suspected overlap basis
- retention decision.

Prefer the report with the most complete, valid, and relevant statistics. When different reports provide non-overlapping relationships from the same sample, retain them but preserve a shared sample identifier.

## 4. Construct dictionary and coding manual

### Construct entry template

Define a reproducible construct entry.

- canonical label
- conceptual definition
- level of analysis
- accepted aliases
- accepted measures
- excluded neighboring constructs
- aggregation rule
- directionality rule
- examples of positive and negative coding decisions.

### Moderator entry template

Record the definition and coding decision for each moderator.

- theoretical mechanism
- operational definition
- coding source
- coding values
- reference category
- missing-value rule
- ambiguity rule
- minimum cell-size rule
- whether it is substantive or methodological.

Continuous moderators should remain continuous unless theory requires categories. If categories are used, justify thresholds from external standards or theory rather than sample-driven convenience.

### Construct hierarchy

Use a hierarchy only when lower-level constructs share a defensible conceptual parent. Preserve both levels in the data. Choose boundaries from theory, items, referent and measurement timing before inspecting signs or significance. Keep competing mappings as labeled sensitivity proposals unless adopted. See `coding-and-moderators.md`.

## 5. Effect-size extraction

### Source priority

For a correlation target, consider the following source hierarchy.

1. directly reported bivariate correlation
2. correlation reconstructed from a complete covariance or correlation matrix
3. compatible verified author-supplied statistics or data
4. design-appropriate conversion with all required inputs and assumptions
5. conditional coefficient only under a predeclared and sensitivity-tested rule.

Keep the original statistic and conversion provenance.

### Required extraction fields

Preserve the following fields where applicable.

- publication ID
- independent sample ID
- effect ID
- predictor and outcome
- effect-size type and reported value
- sample size and group sizes where relevant
- degrees of freedom
- construct reliabilities
- measure source
- design and context
- moderator values
- page, table, figure, or appendix location
- coder and date
- notes and uncertainty flag.

### Multiple effects from one sample

Map the dependence structure before aggregating.

- multiple measures of the same construct
- multiple time points
- multiple outcomes
- multiple treatment arms
- multiple subgroups
- multiple models using the same participants.

Require conceptual equivalence before averaging effects. Preserve linked rows for dependent estimates and the covariance assumptions used to derive their variances.

## 6. Reliability and adjudication

### Double coding

For a new review, plan independent checks for screening and data extraction where feasible. Distinguish independent human coding, automated extraction and assisted verification. Report the actual number of reviewers, share checked and agreement before reconciliation. Never invent a second coder or reliability statistic.

Use independent double coding for all studies when feasible. If resources are constrained, double-code a substantial, risk-weighted subset that includes difficult and heterogeneous studies.

Where double-coded data permit, calculate a suitable agreement statistic for each important categorical or continuous field and state its basis. Percent agreement may be reported but should not be the sole reliability evidence.

### Adjudication log

Document the resolution of each disagreement.

- field
- coder values
- source evidence
- adjudicated value
- reason
- whether the coding rule changed
- whether prior studies were recoded.

When a rule changes, re-audit all affected records.

### Risk of bias and certainty

Choose an appraisal approach appropriate to the study designs and the specific outcomes. Record the unit assessed, domain judgments, supporting page or passage, reviewers and resolution. Assess selection, measurement, confounding and selective reporting as relevant. Keep source-study risk of bias distinct from small-study effects in the synthesis. State how the judgments affect interpretation or planned sensitivity analyses. Document certainty assessment when performed. For reporting scope, check the [PRISMA 2020 checklist](https://www.prisma-statement.org/prisma-2020-checklist).

## 7. Reproducibility package

For the requested scope, maintain the applicable items internally. Share only authorized materials.

- protocol and deviations
- search strings and exports
- screening log
- included-study list
- excluded full-text list with reasons
- coding manual
- raw extraction sheet
- cleaned analysis file
- derivation script
- analysis scripts
- figure and table scripts
- software and package environment
- manuscript-to-output crosswalk
- data and code availability statement.

Use immutable versioned input files. Never edit the raw extraction file in place.

## 8. Common failure modes

Look for the following risks and address them within scope.

- a topic-driven review with no integrative contribution
- a search strategy described only as “we searched major databases”
- eligibility criteria that change after results are known
- construct categories with no explicit boundary rules
- publication IDs used as sample IDs
- dependent effects treated as independent
- moderator categories created from the observed distribution without theory
- inconsistent direction coding
- missing provenance for extracted values
- reliability reported only as percent agreement
- PRISMA counts that do not reconcile
- raw data overwritten by corrected or transformed values.
