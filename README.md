# Publishable Meta-Analysis

A bilingual Codex skill for quantitative evidence synthesis. Start with one question, one stage or a full review. Use an existing codebook and fitted models, or plan a new analysis.

[中文分阶段提示词](references/staged-prompts-zh.md) · [PRISMA 流程图提示词](references/prisma-flow-zh.md) · [Excel 编码模板](assets/coding-sheet-template.xlsx) · [Statistical guide](references/statistics-guide.md) · [Manuscript guide](references/manuscript-writing-guide.md)

## 分析、主文与附录

| 工作 | 可调用的技能 | 直接使用的资料 |
|---|---|---|
| 元分析全流程及分析核对 | `$publishable-meta-analysis` | [分析样本与模型](references/analysis-reporting.md) · [论文与附录对读](references/paired-exemplars.md) |
| 撰写或修订主文 | `$meta-analysis-manuscript` | [写作流程](skills/meta-analysis-manuscript/references/authoring.md) · [结果与表格](skills/meta-analysis-manuscript/assets/results-and-exhibits.md) |
| 编制与核对网络附录 | `$meta-analysis-appendix` | [附录选择](skills/meta-analysis-appendix/references/supplement.md) · [附录表格](skills/meta-analysis-appendix/assets/exhibit-shells.md) |

主技能已包含上述分析、写作和附录指南。两个专项技能可独立使用。需要直接按名称调用时，分别安装仓库 `skills/` 下对应的完整文件夹，或使用相应的独立 ZIP。每个独立文件夹均在顶层包含自己的 `SKILL.md`。只用主技能时可直接指定要完成的章节。

> $meta-analysis-manuscript 以最新作者稿和冻结结果为准，重写引言、结果与理论贡献。让每项结论回应一个具体的文献争议，保留既定模型。

> $meta-analysis-appendix 对读主文与附录，核对关键数字、估计口径和引用目标。只修订附录，列出主文需同步的位置。

## 安装与使用

下载完整仓库，解压后将目录命名为 `publishable-meta-analysis`。把整个目录放在个人技能目录下，确保 `SKILL.md` 位于这一层。使用 Git 时也可以直接克隆到下方位置。已安装同名技能时先保留自己的修改，避免重复安装。安装位置参见 [Codex 官方说明](https://learn.chatgpt.com/docs/build-skills)。

```sh
git clone https://github.com/mikemikeqqq/publishable-meta-analysis.git "$HOME/.agents/skills/publishable-meta-analysis"
```

在新对话中使用 `$publishable-meta-analysis`，说明本次只需完成哪一步、当前文件版本以及哪些决定已固定。可以直接复制下面的示例。

> $publishable-meta-analysis 请只做第一阶段。按我的研究问题检索并初筛摘要，交付检索日志、逐条决定和阶段性 PRISMA 图。全文获取留到下一阶段。

> $publishable-meta-analysis 保留已确认的编码、模型和估计结果。请对照我提供的期刊范文复审引言和讨论，直接修订薄弱段落，并核对表格和附录的引用。

## 研究设计纳入标准

**摘要初筛**　以减少漏检为先。主题可能相关，且没有明确的排除依据，就进入全文核查。empirical study、样本量、SEM、回归分析、experiment、survey、组间差异或研究发现等，任一线索都足够。即使摘要缺失或只写了研究问题，题名相关也可保留。明确只使用二手数据的直接排除。

**全文纳入**　逐项核实数据来源和研究设计。只纳入为本研究新开展的问卷调查或实验。既有调查或实验数据的再分析也属于二手数据。混合研究只提取可单独识别的合格效应。

Retrieve potentially relevant reports unless clearly ineligible, including those with unclear or missing abstracts. At full text, verify a primary survey or experiment and exclude secondary data. Reconcile mixed reports study by study using the [eligibility rules](references/research-workflow.md#study-design-and-data-source).

## PRISMA 2020 流程图

> $publishable-meta-analysis 根据我提供的日志更新 PRISMA 图。保留黄色标题栏、蓝色阶段标识和双栏布局。只填写本轮已核实的节点，后续阶段保留 Pending。交付 600 dpi PNG、矢量 PDF、可编辑 SVG 和节点核对表。

可直接复制[完整绘图提示词](references/prisma-flow-zh.md)。[输入示例](assets/prisma-counts.json)中的数值仅供测试。按[计数说明](references/tables-figures-appendices.md#prisma)替换为项目数据。引文追溯只计新增记录，具备编码资格的报告与实际贡献效应的报告分开统计。

## Choose a starting point

| Task | Resource |
|---|---|
| Define the review and record fixed choices | [Project manifest](assets/project-manifest.yaml) and [analysis plan](assets/analysis-plan-template.md) |
| Retrieve, screen and document eligibility | [Research workflow](references/research-workflow.md) |
| Preserve raw statistics, map endpoints and design moderators | [Coding guide](references/coding-and-moderators.md) and [workbook](assets/coding-sheet-template.xlsx) |
| Choose estimands, assess dependence, interpret MASEM, HLM and predictions | [Statistical guide](references/statistics-guide.md) |
| Develop a contribution and engage with prior work | [Writing guide](references/manuscript-writing-guide.md) and [source verification](references/reference-integrity.md) |
| Select exhibits and check supplementary material | [Tables and figures](references/tables-figures-appendices.md) and [review checklist](references/journal-readiness-audit.md) |

A request can be as narrow as the following.

> $publishable-meta-analysis Keep the existing outcome definitions and analysis fixed. Evaluate whether the proposed moderator table identifies a difference between conditions. Give a recommendation without changing any files.

## Optional Python utilities

The writing and research instructions can be used on their own. For checks and plotting, use Python 3.10 or newer in an isolated environment. From the downloaded folder run the following commands.

```sh
python -m pip install -r requirements.txt
python scripts/effect_size_converter.py --type r --value 0.25 --n 120
python scripts/generate_prisma.py assets/prisma-counts.json --out example-flow.svg --bundle
python scripts/generate_meta_figures.py predicted assets/predicted-effects-template.csv --bars --out example-predictions.svg
```

The example numbers are illustrative. Replace them with checked inputs before reporting results. The tools validate coding sheets, assist with selected conversions, draw figures and flag possible reporting issues. Model estimation requires study-specific analysis code and suitable statistical software. Automated checks cannot establish source validity or publication readiness.

To trace model membership, populate [the blank analysis template](assets/analysis-membership.csv) using the [field rules](references/analysis-reporting.md). For two documents, check references against candidate headings. Review the actual passages and exhibits after the automatic check.

```sh
python scripts/summarize_analysis_sets.py membership.csv --out coverage.csv
python skills/meta-analysis-appendix/scripts/check_appendix_links.py manuscript.docx appendix.docx --out links.md
```

Search coverage depends on authorized access. If an API is used, configure credentials privately outside the repository. Keep study files, API credentials, licensed PDFs and working records out of public commits.
