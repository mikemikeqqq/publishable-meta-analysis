---
name: meta-analysis-appendix
description: Prepare, revise, streamline or cross-check web appendices and supplementary materials for a meta-analysis (网络附录、补充材料、模型稳健性、主文附录核对). Use when deciding which evidence to report, documenting analyses already performed, making editable exhibits or reconciling manuscript citations, tables, models and sample counts.
---

# Meta-analysis appendix

Read the latest manuscript, current appendix, approved outputs and author decisions together. Work only on the requested files. A request for advice on an exhibit calls for a recommendation and rationale. Preserve fixed codes, models and omissions.

1. List the claims that need an audit trail and the details the journal requires. Use `references/supplement.md` to choose only the necessary material. One appendix may answer several related questions. Never invent a search, eligibility decision, reliability check, experiment, analysis or estimate.
2. For substantial work use `assets/exhibit-map.csv` privately. Give each exhibit a stable working ID, one purpose, a source, a reader-facing title and a main-text call. Use `assets/exhibit-shells.md` for relevant panels. Do not copy the table count, lettering or statistical conventions of a different project.
3. Build concise, self-contained exhibits. Keep material changes in inference visible in the article. If only the appendix is in scope, give the required main-text edit separately. Never move contradictory evidence out of view.
4. Cross-check both directions. Verify by reading the target, even when the label exists. Optionally run `python scripts/check_appendix_links.py main.docx supplement.docx --out links.md` for a first pass on a separate pair. Then check meaning, numerical agreement and uncaptured references by hand. The optional script uses Python 3.10+ and requires a new output path.
5. Preserve intentional deletions and existing numbering where possible. Confirm that front matter, contents, headings, local tables, figures, notes, appendix-only references and all main-text calls agree after renumbering. Save a new version and inspect rendered pages.

Write in the manuscript's language unless directed otherwise. Use conventional scholarly phrasing, exact construct labels, Times New Roman 12 pt for English and SimSun 12 pt for Chinese. Use editable single-spaced tables with black text and no shading. Keep coding logs, personal paths, reviewer notes and private credentials separate from reader-facing files.
