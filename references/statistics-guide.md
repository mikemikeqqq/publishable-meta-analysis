# Statistical decisions and reporting

1. Define the estimand and evidence units
2. Convert effects and preserve scale
3. Model dependence and heterogeneity
4. Assess bias, influence and outliers
5. Specify meta-SEM and interpret identification
6. Fit and report moderator models
7. Predict effects and compare scenarios
8. Verify and reconcile

For a multi-model project, first use [matching evidence to inference](analysis-reporting.md) to reconcile analysis subsets, units and planned comparisons. Distinguish the sample for each run from the complete review corpus.

## 1. Define the estimand and evidence units

Record the outcome, focal contrast, comparator, direction, time, population, effect scale and adjustment status. For a revision, recover these from the approved analysis and source code. For a new analysis specify them independently of the estimates. Preserve a project's special inclusion rules. A variant may legitimately belong to a broader contrast when the coding definition includes it.

| Quantity | Evidence and interpretation |
|---|---|
| Pooled X–Y relationship | The specified marginal association or contrast over eligible evidence |
| Conditional X → Y path | Association holding the named mediators and other predictors constant in the structural model |
| Specific indirect effect | Product along one named path under the fitted model |
| Moderator coefficient | Change in the modeled effect per unit or relative to the reference category, conditional on other terms |
| Fitted effect | Predicted mean at a specified combination or averaged over a defined population |

Define k every time its unit changes. Preserve raw effects, aggregated estimates, unique samples, studies, reports and independent inference clusters as separate counts. Distinguish sample size contributing to a cell, unique participants in the corpus and a working sample size for a path model. Do not sum repeated participant counts across relationships. Retain partially observed studies for the cells they inform if eligible.

## 2. Convert effects and preserve scale

Choose a defensible family for each synthesis, such as r, standardized mean difference, mean difference, log odds ratio, log risk ratio or log hazard ratio. Match reported sampling variances to the same quantity and scale. Preserve raw inputs, qualifiers, sign source, conversion method, analytic N and missing information. Code a positive effect relative to the specified comparator exactly once.

- For a simple bivariate Pearson correlation with appropriate independent observations, `z = atanh(r)`, approximate `Var(z) = 1/(n − 3)` for n > 3 and `r = tanh(z)`. A Fisher z can exceed one. A test statistic z is a different quantity.
- For a compatible t test, `r = t / √(t² + df)`. For an F test with one numerator degree of freedom, `r = sign × √[F/(F + df_error)]`. Recover direction from the contrast. An adjusted test typically gives a partial association. Paired, clustered and repeated-measures designs require their own assumptions.
- For two independent groups, a common approximation is `a = (n1 + n2)²/(n1 n2)` and `r ≈ d / √(d² + a)`. Distinguish Cohen's d and Hedges' g. Use an appropriate small-sample adjustment when converting. The script uses the large-sample approximation and labels it.
- For odds ratios a latent logistic approximation is `d ≈ ln(OR) × √3 / π`. Check assumptions before converting again. Preserve binary measures on their own scale where appropriate.
- Means with SD or SE, table frequencies, χ² and exact p require design-specific information. Check test family, tails, degrees of freedom, cell ordering, paired structure, group sizes and rounding. An omnibus test, a threshold p or a multilevel contingency table alone does not determine a signed bivariate effect. Keep unrecoverable conversions blank with a reason.
- Prefer compatible zero-order evidence for a zero-order estimand. Conditional regression coefficients require their own rationale, covariate comparability and sensitivity treatment.
- For disattenuation, `r_corrected = r / √(reliability_X × reliability_Y)` under compatible measurement assumptions. Keep raw and corrected columns and record treatment of missing coefficients. Apply only a planned correction. Do not silently cap inadmissible values. Investigate measurement validity, correction and sampling uncertainty. A corrected or converted correlation does not automatically inherit the sampling variance of a raw Pearson r.

The bundled converter accepts `r`, `correlation`, `fisher_z`, legacy `z` meaning Fisher z, `t`, `F`, `d`, `g`, `OR` and `lnOR`. Verify prerequisites. For batch correction use explicit `alpha_x` and `alpha_y` columns in a derived copy. The workbook's source reliabilities alone never activate correction. Inspect conversion errors and missing variances before fitting a model.

## 3. Model dependence and heterogeneity

Identify shared subjects, controls, reports, measures, subgroups, repeated time points and multiple estimates for the same relationship. Match the method to the design.

- **Within-sample aggregation.** Combine only substantively interchangeable estimates under the agreed rule. State the scale and weights. For weights a summing to one and sampling covariance V, the combined variance is `a′Va`. Document unknown covariance assumptions and justified alternatives. Averaging estimates alone gives no valid sampling variance.
- **Multilevel or multivariate models.** Specify random effects and sampling covariance separately. Random intercepts describe variation in underlying effects. They do not automatically account for shared sampling error. Preserve distinct outcomes where substantive.
- **Robust variance estimation.** Name the independent cluster, correction and effective degrees of freedom. A paper-level cluster may fail when reports share participants. Explain the treatment of overlapping samples. A sparse cluster count can limit inference despite many rows.
- **Selection.** If choosing one effect per unit, use the documented hierarchy and preserve alternatives. Keep the rule independent of statistical significance.

Report the fitted estimator, weighting and uncertainty method. For a conventional random-effects model weights use `1/(vᵢ + τ²)`. Multivariate weights can depend on the entire covariance matrix. Label τ² and its scale, Q with df where defined, and I² with its definition or level partition. Q assesses excess dispersion under its assumptions. I² describes relative heterogeneity. A mean CI and a prediction interval for a new true effect answer different questions. State interval levels, assumptions and back-transformation. See [Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10).

## 4. Assess bias, influence and outliers

**Is an outlier appendix necessary?** Look for an explicit protocol or reporting requirement, credible extraction concerns, large leverage, unusually precise evidence, unstable conclusions or a defined influence rule. High I² or a large sample alone does not identify an outlier. When evidence is adequate and the issue is concentration, compare leave-one-independent-cluster-out estimates with the full model. Use the actual level of independence. Check standardized residuals, leverage or Cook's distances as appropriate. Distinguish an unusual estimate from one that materially changes inference. See [multilevel influence diagnostics](https://wviechtb.github.io/metafor/reference/influence.rma.mv.html).

For an explanatory question, give a recommendation and the evidence needed. For an authorized sensitivity, verify the source, document the rule and excluded units, refit the same specification, compare k, N, estimates, intervals, heterogeneity and the conclusion. Keep eligible observations in the approved primary analysis. Never invent a “without outliers” column. Report a material change in the main text. If no informative comparison exists, omit a redundant exhibit.

**Small-study effects and missing evidence.** Select diagnostics that fit the number of independent estimates, metric, precision variation and dependence structure. Funnel asymmetry can reflect heterogeneity or design. Ten independent studies is a common starting point for some regression tests, never automatic eligibility. Consider suitable regression, rank, selection or other sensitivity methods. Label trim-and-fill as a sensitivity analysis. A null test does not establish absence of bias. See [Cochrane Handbook, chapter 13](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-13).

**Fail-safe N (FSN).** Use only if computed and relevant. Check the method, unit, tail, α, criterion, aggregation and handling of signs. Rosenthal's combined significance test can differ from the pooled random-effects test, especially with robust inference or opposing signs. Orwin and other variants use other criteria. A verified zero means the algorithm required no added studies to reach its specified criterion. Only attribute a reason once the actual calculation is checked. Use a blank or defined dash for an omitted or inapplicable entry. Never recode it as zero. Explain the distinction in a short table note. FSN alone is insufficient evidence about selection. See [metafor's FSN methods](https://wviechtb.github.io/metafor/reference/fsn.html).

## 5. Specify meta-SEM and interpret identification

### Identify the estimation procedure

For each matrix cell record the studies, k, sample sizes, overlap, pooled coefficient, uncertainty, scale and correction. Check alignment, admissibility, positive definiteness, missing entries and uncertainty across cells. Do not insert zeros for unobserved correlations or silently smooth a matrix.

Distinguish conventional path analysis on separately pooled correlations from formal two-stage SEM using the stage-one sampling covariance or weight matrix, and from one-stage MASEM. Name the fitted method accurately. See [Jak et al. on MASEM](https://pmc.ncbi.nlm.nih.gov/articles/PMC8518551/). A conventional effective sample size does not propagate first-stage uncertainty. If using a harmonic mean, specify the included positive cell sizes and compute `m / Σ(1/Nᵢ)` over those m cells. Do not conflate this N with total individuals.

Use one clearly labeled primary uncertainty basis, matching SE, CI and p. Different effective Ns can change uncertainty and sometimes fitted estimates. Identify the source of each N. An alternative N is a sensitivity assumption, not another participant pool. Show a secondary interval in the supplement only if requested, required or consequential. Name whether intervals condition on the pooled matrix or propagate uncertainty. Report any material change in the text.

### Group comparisons

Before comparing paths, verify that the construct, contrast orientation, indicator scope and scale are comparable across groups. Check whether the same studies contribute to multiple groups. Report the estimate of the difference, its uncertainty or the appropriate equality test, and the cells supporting each group. A path-level Wald test applies to the tested coefficient. A moderated indirect association requires a contrast of the complete products with joint uncertainty. See [reporting examples](paired-exemplars.md) for the separation of matrix support, group-specific paths and comparisons.

### Count moments and restrictions

Check local identification and the software's df. Count the independent moments actually fitted and the independent free parameters after scale constraints, means, residual covariances, equalities and fixed paths. For a regular identified model, df is the difference. A p-variable correlation matrix with fixed diagonal has `p(p − 1)/2` off-diagonal moments. A covariance model can have `p(p + 1)/2` covariance moments plus any modeled means. Count matching parameters on the same basis.

**Illustration.** Four standardized observed variables X, M₁, M₂ and Y supply six distinct correlations. The two X–M paths, two M–Y paths and the direct X–Y path supply five parameters. A free residual covariance between mediators supplies a sixth, leaving df = 0 when identified. An identified recursive model with a directed M₁ → M₂ path *instead* of that covariance can also reproduce the six correlations. Those parameterizations imply different indirect paths. The direct path alone does not determine saturation.

- At **df = 0**, explain the actual moment count and why global fit provides no independent test. Omit mechanical perfect-fit values unless required. Report estimates, uncertainty and explained variance. A useful sentence for the illustrated covariance model is “The five structural paths and the covariance between mediator residuals accounted for all six distinct correlations, leaving the model just identified (df = 0) with no overidentifying restrictions to test.”
- At **df > 0**, report the applicable estimated fit statistics, df and corrections from that exact run. Use χ², CFI, TLI, RMSEA with interval and SRMR only when appropriate and available. Interpret low-df indices cautiously. Separate matrix heterogeneity tests from structural fit. Resolve underidentification, nonconvergence or inadmissibility before interpreting coefficients.
- **Restricted sensitivity.** Preserve any prespecified direct path. If requested, fix that path to zero, hold other decisions and inputs constant and re-estimate all free parameters. One independent added restriction ordinarily adds one df. Verify actual df and use an appropriate comparison test when supported. Report the constraint, fit, changed paths and indirect effects in a compact supplementary comparison. Never transfer coefficients or fit across specifications. A nonsignificant path alone does not establish full mediation. Do not trim solely for significance or positive df.

### Interpret paths

Report direct, specific indirect, total indirect and total effects on the same scale, with uncertainty from the actual method. For parallel mediation the specific products are aᵢbᵢ. Add a serial product only for an estimated directed sequence. A residual covariance contributes no serial product. Verify sums before rounding. Report R² for eligible endogenous variables. Avoid proportion mediated when the total is near zero, paths oppose each other or the quantity is undefined.

For a sign reversal compare the zero-order and adjusted quantities, alignment, correlations and collinearity. Investigate rival specifications only within scope. Keep approved paths visible. Equivalent fits do not determine temporal order. Distinguish statistical indirect associations from causal mediation.

## 6. Fit and report moderator models

State the dependent effect size, predictor contrasts, hierarchy, variance components, covariance assumptions, model subset, reference levels, centering, missingness and inference method. Respect the specified relationship. With effects nested within reports, a common three-level setup includes sampling error, variation in true effects within reports and between-report variation. Use the actual design. If some relationships share a moderator set, record this explicitly. A pooled relationship moderator does not by itself moderate a structural path.

Compare levels with a direct contrast or joint test. Report b on its fitted scale, SE or interval, p, inference df, effective counts, residual heterogeneity and the definition of any pseudo-R². For binary moderators report counts in both levels with the unit. For continuous predictors show support and scale. Check empty cells, aliasing, effective df, collinearity, interaction hierarchy and changes in analytic sample. A VIF threshold is a diagnostic chosen for a project.

**Combination searches.** Prespecify theoretically necessary terms and defensible candidate models. Compare like samples and appropriate estimators. Record every model tried, failures, selection criterion and changes in inference. If a supplied analysis was chosen using significant counts, retain its provenance, disclose selection and present inference as exploratory. Do not enforce significance quotas as evidence. Assess multiplicity, stability or independent validation where supported. A model that satisfies no feasible set of constraints needs an explanation and a clearly labeled alternative.

## 7. Predict effects and compare scenarios

Construct complete model rows including the intercept, interactions, scaling and factor contrasts. For a fixed-effect prediction use `η = x′b` and `SE(η) = √(x′V_b x)` with the fitted coefficient covariance and appropriate critical value. For differences on the linear scale use the difference in rows. For nonlinear-scale differences propagate the joint covariance using an appropriate transformation or simulation. Never subtract CI endpoints to infer a contrast.

Use binary 0 and 1, meaningful categories or supported continuous values such as mean ± 1 SD if specified. Identify how other variables are fixed or averaged. A prediction at mean covariates can describe a synthetic profile and differs from averaging predictions. Check support for combinations. Transform estimates and endpoints back using tanh for Fisher z or exp for log ratios. Distinguish predicted mean CIs from new-study PIs and label the source of any average line.

## 8. Verify and reconcile

Reopen saved data and results. Rebuild the inclusion counts, one representative estimate per analysis family, path sums, reference changes and prediction rows. Check values before rounding. Allow for estimator-specific corrections and asymmetric or bootstrap intervals. The same model, inference basis, coding direction and subset must underlie each row. Record deviations and any material sensitivity. Triangulation studies support only the contrasts and populations they actually test.
