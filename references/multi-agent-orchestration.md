# Multi-Agent Orchestration

## Contents

1. Role architecture
2. Shared inputs
3. Handoff contracts
4. Parallelization plan
5. Conflict resolution
6. Final integration

## 1. Role architecture

Use these as review perspectives. When independent review is requested or authorized and available, assign only the roles needed. Otherwise separate the passes and describe them accurately. For a single explanation or exhibit, avoid unnecessary delegation. Share only necessary, authorized inputs. Keep credentials and private unrelated files out of handoffs.

### Synthesis architect

Owns the review question, construct system, conceptual framework, contribution map, and analysis-to-claim logic.

### Search and screening analyst

Owns search strings, search log, deduplication, screening decisions, PRISMA counts, and excluded-study reasons. Advance relevant abstracts on any empirical clue, including a sample size or SEM alone, unless clearly ineligible. Pass the report-level clue and each study’s full-text evidence to the coder. Separate secondary data and unresolved studies from eligible evidence.

### Construct and coding analyst

Owns definitions, aliases, coding rules, moderator thresholds, coder training, reliability, and adjudication.

### Statistical analysis analyst

Owns effect-size conversions, dependence, model selection, analysis scripts, diagnostics, sensitivity analysis, and results package.

### Table and figure analyst

Owns exhibit specifications, reproducible plots, visual consistency, captions, and accessibility.

### Main-text writer

Owns manuscript structure and prose but may use only the locked results package and verified literature base.

### Reference verifier

Owns bibliographic identity, DOI or publisher verification, citation-reference matching, and source support for key claims.

### Adversarial reviewer

Acts as a skeptical reviewer. Searches for design flaws, alternative explanations, overclaiming, selective reporting, sparse moderators, and contribution overlap.

### Proofreader and consistency auditor

Checks construct names, numbers, signs, hypotheses, cross-references, grammar, formatting, and manuscript-output agreement.

## 2. Shared inputs

Give each role the same applicable versions of these materials.

- project manifest
- construct dictionary
- data version
- analysis plan
- target-journal brief
- discrepancy log
- evidence map
- results package.

Specify the fixed choices, the editable scope, the designated writer and the files to leave untouched. Only the integrator merges edits. Preserve provisional alternatives separately.

## 3. Handoff contracts

### Architect → search analyst

- research question
- population and context
- construct aliases
- inclusion boundaries
- prior meta-analysis comparison set.

### Search analyst → coding analyst

- included full texts
- publication and sample IDs
- duplicate and overlap notes
- screening uncertainty flags.

### Coding analyst → statistical analyst

- raw coding sheet
- coding manual
- reliability report
- adjudication log
- dependence map
- missing-data summary.

### Statistical analyst → writer and figure analyst

Share verified results and the specifications behind them.

- analysis script and data hash
- exact tables in machine-readable form
- model specifications
- estimates, intervals, `k`, `N`, and heterogeneity
- robustness decisions
- unsupported or reversed hypotheses
- causal-status statement
- unresolved risks.

### Writer → adversarial reviewer

- manuscript
- claim-to-evidence matrix
- contribution map
- exhibit list
- reference list
- deviations from the planned narrative.

### Reviewer → proofreader

Group issues by severity.

- fatal
- major
- moderate
- minor
- editorial.

## 4. Parallelization plan

Parallelize only tasks with stable shared inputs.

### Safe to parallelize

- search-source expansion after the search protocol is fixed
- independent screening
- independent coding
- reference verification
- separate figure production from locked results
- theoretical and statistical audits
- journal-format audit.

### Do not parallelize prematurely

- construct definitions before framework agreement
- effect-size conversion before target metric is fixed
- manuscript drafting before results are locked
- predicted-effect figures before moderator coding is final
- discussion writing before robustness results are known.

## 5. Conflict resolution

Resolve conflicts using the evidence.

1. identify the disputed field or claim
2. retrieve the source evidence
3. apply the predeclared rule
4. surface any consequential unresolved decision to the author
5. apply any authorized rule change in a new version and recheck affected records
6. record the change in the discrepancy log.

Do not resolve disagreements by majority vote when the source evidence supports one answer.

## 6. Final integration

Before release the lead integrator verifies each condition below.

- the manuscript uses only the locked results package
- every numerical exhibit traces to the same approved model version for its stated purpose
- the reference verifier has cleared all citations
- the reviewer has assessed the latest revised manuscript
- material unresolved risks are reported to the author
- the final package matches the requested scope, and reproducibility materials are retained as appropriate.
