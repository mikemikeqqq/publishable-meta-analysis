# Matching each inference to the evidence it uses

## 1. Decide which analysis answers the claim

Begin with the approved estimand and study design. For a new plan, specify the scientific comparison before opening coefficients. For an established project, recover the actual specification, including exclusions, scaling and corrections, before writing. Use the [statistical guide](statistics-guide.md) for estimation and the [article and appendix comparisons](paired-exemplars.md) to choose where the evidence appears.

| Intended inference | Analysis and evidence required | Do not substitute |
|---|---|---|
| Typical association or mean difference | Compatible pooled effects at a defined time, with aligned signs and dependence-aware uncertainty | A conditional SEM path or an average of incomparable effects |
| Stronger predictor or different outcome | A direct difference using their joint uncertainty and a justified comparison set | Comparing magnitudes or significance across tables |
| Multiple measures of one outcome | Define the construct, justify equivalence and account for repeated samples | Creating new outcomes by column name |
| Indirect association | A specified model, actual cell support and uncertainty for the product | Significant X–M and M–Y correlations alone |
| Contextual variation | A subgroup contrast or adjusted moderator term with its reference, sample support and uncertainty | Q, I², or separate within-group p values |
| Different mechanisms across groups | Comparable group-specific matrices and a test of the path or product difference actually claimed | A difference in one component labeled moderated mediation |
| Decision under specified conditions | Supported model rows, fixed values or averaging distribution, fitted values and a contrast if claimed | A coefficient treated as a predicted outcome or a causal business impact |

## 2. Reconcile evidence sets

Keep one record of which effects inform each estimate. Start from the approved raw effect IDs. For each analysis and relationship, identify the included, excluded and unresolved rows. Link included rows to the unit presented to the estimator and the cluster used for inference. Preserve the underlying reason whenever an effect is unavailable. Confirm model membership from saved fitted objects or analysis inputs, including rows dropped for missing moderators. A blank matrix cell carries no information.

Use `../assets/analysis-membership.csv` as a header-only template. The first six fields identify an analysis, relationship and stable source hierarchy. One row represents one candidate effect × analysis × relationship. Use global IDs, prefix locally numbered studies with their report ID where necessary and reuse a sample ID across reports with verified overlap. Give a pooled, structural, moderator or restricted run its own analysis ID. Count a source effect in each applicable run. A valid study can supply only one matrix cell.

- `included` requires a fitted `unit_id` and a `cluster_id`. When several interchangeable measures contribute to one estimate, repeat that unit ID. Different outcomes, waves or contrasts use distinct unit IDs unless pooled by design. Use the same inference cluster for linked units when the fitted analysis does so.
- `excluded` and `pending` require an explicit reason. An exclusion from one model does not erase the record from the primary extraction. Inspect changes due to harmonization, missing covariates, coding support and model restrictions separately.
- Use the utility only with a structure representable by one cluster per fitted unit. Handle crossed dependencies, multiple cluster dimensions or unresolved membership separately. Do not invent a cluster or effect. Each candidate membership is an accounting record, not an independent observation.

Run `python scripts/summarize_analysis_sets.py membership.csv --out coverage.csv` from the skill root with a new output path. Preserve the template's exact header order and UTF-8 encoding. Keep IDs as plain text. Import labels as text when opening a spreadsheet. The command requires a new output filename. Read the `relationship` and `analysis_total` rows separately. Membership rows can repeat across paths. Totals deduplicate IDs across that run. The utility counts supplied assignments. It cannot verify eligibility, recover unlisted candidates, infer independence or sum participant N.

**Illustration.** Two ratings of the same endpoint in one sample may contribute two raw effects to one combined estimate. A third effect from the same people can inform another matrix cell. This gives three distinct source effects, two fitted units and one sample across those cells. When the moderator is missing, the sample can still inform integration. Report the omission in the moderator analysis, without changing PRISMA inclusion solely for that omission.

## 3. Check the transition from pooled effects to a model

1. **Construct coverage.** Trace each original label to a measured construct and role. Identify which distinctions are theory-critical and which are operational variants. For a proposed combination, check referent, timing and item overlap. For a narrower model, list which evidence and theoretical interpretation change.
2. **Matrix coverage.** For each group and cell, record the metric, correction, k and unit, N and basis, shared sample IDs and uncertainty. Keep reliability diagonals in display tables separate from the actual correlation matrix. Do not fill an unobserved correlation with zero. Check variable order, support, invertibility where needed, admissibility and sensitivity to high overlap.
3. **Identification.** Define the estimator and count moments and free parameters on the same basis. Preserve the direct path when approved. If df = 0, explain why global fit has no independent test. Report fit only for testable specifications, without mixing fit indices from different models. A statistically unexpected sign warrants examining orientation, conditioning, suppression and uncertainty before any authorized change.
4. **Competing models.** Distinguish a change of sample, construct definition, causal order, parameter restriction and estimator. Only compare nested fits with a valid test for those inputs and estimator. Reversal of arrows can leave fit unchanged. Shared covariance is not evidence of temporal ordering. Explained variance within the estimated sample does not establish new-sample accuracy.
5. **Group comparisons.** Confirm common scales, reference categories, parameter definitions and sufficient group data. For two estimated coefficients, the variance of their difference is the sum of their variances minus twice their covariance. Use the fitted joint test when available. For a product difference, propagate uncertainty for the complete products, preserving within- and between-group covariance. If the contrast is unavailable, report group estimates descriptively.

## 4. Keep robustness tied to the claim

- Compare raw and corrected results only where their different targets are clear. A different estimator warrants a matched-sample comparison before attributing a change to weighting. Identify a different effect-size input or transformation explicitly.
- Distinguish an extreme effect, a very precise sample and influential evidence. Use the eligible set as approved. For actual refits report the change in k, denominator, magnitude and uncertainty, specifying which conclusion moved. Avoid global robustness statements when a focal relationship changes.
- Differentiate moderator coefficients, subgroup pooled estimates and predictions. A reference category changes a coefficient's interpretation. At an interaction, a main effect is conditional on other terms at their reference or zero. State the values used. A subgroup analysis and a simultaneous meta-regression can differ because of adjustment or membership.
- Review small-study evidence by relationship and independent information. Never turn a numerical fail-safe N, an asymmetry diagnostic, or an unestimable test into blanket evidence of no bias. If selection, outlier, estimator or recoding checks were never run, propose them separately when useful.
- Check a reported p value, interval and marker against the same estimator, test family, reference value, sidedness and precision. If the CI and test use different procedures, explain the procedures. Do not silently change the estimate or marker.

## 5. Hand off to the article and appendix

For every central inference, retain a private record of the claim ID, analysis ID, membership definition, model role, coefficient scale and direction, interval basis, exact output, main exhibit and appendix destination. Send the main finding, direct comparison and any destabilizing sensitivity to Results. Send named supporting panels, formulas, matrices and secondary contrasts to the supplement. Keep external surveys and follow-up experiments separate from the synthesis and identify their actual contribution.
