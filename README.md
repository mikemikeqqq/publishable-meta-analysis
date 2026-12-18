# Publishable Meta-Analysis

A bilingual Codex skill for quantitative evidence synthesis. Start with one question, one stage or a full review. Use an existing codebook and fitted models, or plan a new analysis.

[22 条独立提示词](references/staged-prompts-zh.md) · [网页版文件](assets/staged-prompts-zh.html) · [PRISMA 流程图提示词](references/prisma-flow-zh.md) · [Excel 编码模板](assets/coding-sheet-template.xlsx) · [Statistical guide](references/statistics-guide.md) · [Manuscript guide](references/manuscript-writing-guide.md)

## 22 个阶段独立调用

从[分阶段提示词](references/staged-prompts-zh.md)复制任一段，替换【】并附上相应材料。也可以直接指定编号或任务名。已有分析结果时可以直接从 20 写主文、21 写附录，或用 22 同步复审两份文件。每条附英文写法示例、文献出处和适用范围。范文只指导写法，当前研究的依据须逐项核实。

| 阶段 | 任务 | 可单独运行的例子 |
|---|---|---|
| 01–03 | 检索初筛、全文获取、资格与统计量核查 | 只获取候选全文，保留原有筛选决定 |
| 04–07 | 理论与编码本、原始提取、构念归并、效应换算与样本 | 只核对每个模型使用的独立样本 |
| 08–12 | 整合、稳健性、Meta-SEM、HLM、条件预测 | 对指定关系做 HLM，保留其余模型 |
| 13 | PRISMA 流程图 | 在任何阶段更新已知节点 |
| 14–18 | 引言、假设、方法、结果、讨论 | 只改讨论，回应引言中的关键文献 |
| 19–22 | 图表、完整主文、网络附录、联合定稿 | 只写附录，主文保持原样 |

> $publishable-meta-analysis 只给我第 10 阶段的提示词，暂不运行分析。

> $publishable-meta-analysis 执行第 17 阶段。按已确认的结果写 Results，不改模型或编码。

> $publishable-meta-analysis 执行第 21 阶段。只修改 Web Appendix，另列主文需同步的交叉引用。

下载仓库后，在浏览器中打开 [assets/staged-prompts-zh.html](assets/staged-prompts-zh.html) 即可搜索、编辑和复制。GitHub 文件页显示源代码。页内的项目设置只在当前页面生效。也可以从技能目录运行 `python scripts/stage_prompt.py --list` 查看目录或 `python scripts/stage_prompt.py 17` 输出单条提示词。这两个命令只读取本地文件。

## 一个技能覆盖整个元分析项目

只需安装一次 `publishable-meta-analysis`。可以单独指定某个任务，也可以把分析、主文写作和附录核对连起来完成。

| 工作 | 直接使用的资料 |
|---|---|
| 检索、筛选与编码 | [研究流程](references/research-workflow.md) · [编码说明](references/coding-and-moderators.md) |
| 统计分析与样本核对 | [分析样本与模型](references/analysis-reporting.md) · [论文与附录对读](references/paired-exemplars.md) |
| 撰写或修订主文 | [写作流程](references/authoring.md) · [结果与表格](assets/results-and-exhibits.md) |
| 编制与核对网络附录 | [附录选择](references/supplement.md) · [附录表格](assets/exhibit-shells.md) |

> $publishable-meta-analysis 以最新作者稿和确认的分析结果为准，只重写引言、结果与理论贡献，保留既定模型。

> $publishable-meta-analysis 对读主文与附录，核对关键数字、估计口径和引用目标。只修订附录，列出主文需同步的位置。

> $publishable-meta-analysis 先核对各模型的样本与结果，再同步修订主文和附录，最后检查所有交叉引用。保留已确认的分析与编码。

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
python scripts/check_appendix_links.py manuscript.docx appendix.docx --out links.md
```

Search coverage depends on authorized access. If an API is used, configure credentials privately outside the repository. Keep study files, API credentials, licensed PDFs and working records out of public commits.
