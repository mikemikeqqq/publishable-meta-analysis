# 元分析分阶段提示词

适用技能　[$publishable-meta-analysis](https://github.com/mikemikeqqq/publishable-meta-analysis)

每一段均可单独调用。复制一个代码框，替换【】并附上对应材料即可。需要时，附加研究主题、最新文件版本、期刊要求以及已固定的比较、编码和模型。只做当前任务，无需依次执行全部阶段。

从零开始可选 01。已有结果时直接使用 20 起草整篇主文、21 编写附录、22 联合复审。单章修订选 14 至 18，图表选 13 或 19。

主要写作参考为 [Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003) 的 Journal of Retailing 作者稿。表号与附录编号以作者稿为准，出版版本的编号可能不同。三篇 JAMS 论文提供补充示范。依据范本选择表达和信息分工，具体方法与发现以当前项目为准。

可直接指定阶段，例如 `$publishable-meta-analysis 执行第 17 阶段，按随附的统计结果写 Results。` 如果只需要提示词，请写“只给我第 17 阶段的提示词”。独立任务不要求补做更早的阶段。

[离线网页版](../assets/staged-prompts-zh.html) 支持选择任务、填写项目设定和复制提示词。下载后在浏览器中打开。检索、全文、整合与流程图任务可参照[完整 PRISMA 绘图说明](prisma-flow-zh.md)。使用[编码模板](../assets/coding-sheet-template.xlsx)时按[编码说明](coding-and-moderators.md)保留原始字段。分析和写作时可按[样本口径说明](analysis-reporting.md)核对同一份结果。

## 阶段索引

**文献检索与筛选**　01 联合检索与摘要初筛　·　02 全文与补充材料获取　·　03 全文资格与统计量可用性

**构念与效应量编码**　04 理论定位与编码方案　·　05 原始统计量提取与研究质量评价　·　06 构念归并与调节变量赋值　·　07 效应量换算与分析样本

**统计分析与预测**　08 效应量整合与异质性　·　09 小样本效应与稳健性分析　·　10 Meta-SEM 与直接及间接效应　·　11 HLM 与调节效应　·　12 条件预测与管理情境

**流程图与论文写作**　13 PRISMA 流程图　·　14 引言与理论贡献　·　15 理论框架与假设推导　·　16 研究方法　·　17 结果报告　·　18 讨论与管理启示

**主文与附录定稿**　19 主文表格与概念图　·　20 完成整篇 Manuscript　·　21 完成 Web Appendix　·　22 主文与附录联合复审及定稿

## 怎样写简短的文献依据

把一句简短依据放在它解释的决定旁边。方法写清数据特征怎样影响估计选择。理论段用具体研究支持预测。讨论把发现放回引言引用的研究，明确哪一项已有判断得到了补充或需要限定。保留影响解释的结果与不确定性，操作记录和给作者的建议单独交付。

以下英文句子是独立写法示范，不属于调用指令。只有在方法、设计与实际证据相符时才可用于论文。各节文献链接供核对，完整的来源索引见文末。

## 01　联合检索与摘要初筛

```text
$publishable-meta-analysis 请只完成本次任务「联合检索与摘要初筛」。沿用已确认的研究范围和规则。本轮到上述交付为止，保留原文件。

研究主题与材料　【研究主题、核心关系、研究对象、时间和语言范围】。可附核心论文、已有检索式和上轮清单。

1. 围绕核心构念、同义词、旧称与关键比较设计检索式，用已知代表作检查召回。优先检索 Scopus、Semantic Scholar 和 ProQuest，覆盖期刊与学位论文。按主题补充 PubMed、出版商平台、机构库、公开网络及关键论文的前后向引文。只报告实际访问的来源与范围，密钥留在本机安全配置中。

2. 分别记录每库的检索日期、完整检索式、筛选条件、命中量、实际导出量及未完成部分。先用 DOI，再结合题名、作者和年份去重，保留来源编号和版本关系。学位论文与期刊稿可能共享样本，先建立关联。

3. 初筛从宽。主题相关时，empirical study、样本量、SEM、回归分析、experiment、survey、组间差异或结果描述中任一线索均可进入全文。题名相关而摘要缺失或方法不明也先保留。纯二手数据、纯综述、纯定性或其他明确不合格的报告初筛排除。混合研究留到全文逐项判断。只有文献身份或主题仍不清楚时才标待确认。

4. 用“进入全文获取、待确认、初筛排除”三类互斥决定。止于摘要初筛，未开展的全文和纳入节点标为 Pending。

另给可直接用于英文论文的简短依据。解释为何扩展来源和保留方法未明的候选记录。参照 PRISMA-S 记录检索过程，单独说明本项目的纳入范围。可核对 Rethlefsen et al. (2021) 的 PRISMA-S 和 Page et al. (2021) 的 PRISMA 2020。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　检索日志、逐篇 Excel 清单和阶段性 PRISMA 图。保留题名、作者、年份、来源、摘要及获取状态、DOI 或链接、线索和决定理由。
```

**英文示例**　We recorded each database, search date, and search strategy to make the search reproducible (Rethlefsen et al., 2021). We retained topical records with sparse abstracts for full-text assessment.

**JR 作者稿的处理**　作者稿的 Data collection 交代来源、范围和检索截止日，附录 III 列筛选流程。检索时先保留写出这两部分需要的字段。

**可核对的文献**　[Rethlefsen et al. (2021)](https://doi.org/10.1186/s13643-020-01542-z)　·　[Page et al. (2021)](https://doi.org/10.1136/bmj.n71)

## 02　全文与补充材料获取

```text
$publishable-meta-analysis 请只完成本次任务「全文与补充材料获取」。沿用已确认的研究范围和规则。本轮到上述交付为止，保留原文件。

研究主题与材料　【初筛候选清单、已有 PDF 目录及可用文献库】。如有 PRISMA 图或计数表，请一并使用。仅有本轮材料时更新已知节点，先前未知计数标待核，不反推。

1. 按候选编号逐篇获取正文和相关补充材料。题名相关而摘要缺失的记录照常处理。优先查 DOI 和出版商，其次查授权数据库、机构库、作者公开稿与学位论文库。

2. 核对题名、作者、年份、DOI、版本和实际页文。区分完整论文、摘要页、补充文件和错误下载。将论文不同版本与可能共用数据的报告关联，保留各自编号。

3. 分列已取得、已尝试未取得、尚未尝试。未取得的报告不计入全文排除。按实际尝试数更新流程图，资格评估仍待开展。本轮只做获取与版本整理。

另给可直接用于英文论文的简短依据。简述为何区分报告版本、获取状态与科学资格。仅记录实际使用的获取方式。可参考 Li et al. (2024) 的 Cochrane Handbook 第 5 章。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　按编号命名的正文与附件、含稳定链接的获取清单、待补全文清单和更新后的流程图。
```

**英文示例**　We linked companion reports by study and recorded retrieval separately for each report (Li et al., 2024).

**JR 作者稿的处理**　附录 IV 列出纳入研究。取得全文时就关联文献版本和样本，便于后续生成准确的研究名录。

**可核对的文献**　[Li et al. (2024)](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05)　·　[Page et al. (2021)](https://doi.org/10.1136/bmj.n71)

## 03　全文资格与统计量可用性

```text
$publishable-meta-analysis 请只完成本次任务「全文资格与统计量可用性」。沿用已确认的研究范围和规则。本轮到上述交付为止，保留原文件。

研究主题与材料　【全文、补充材料、纳入标准、研究对象、目标关系及比较条件】。如有 PRISMA 图或计数表，请一并使用。仅有本轮材料时更新已知节点，先前未知计数标待核，不反推。

1. 逐篇读方法与结果，按报告、研究、样本判断。只纳入本研究新收集的一手问卷或研究者施加操纵并设有比较的实验。实验可记录行为，相关问卷无需对照组。排除既有问卷或实验的再分析、历史交易、平台日志、网络评论及其他纯二手证据。新招募参与者在平台完成问卷属于一手收集。

2. 混合论文仅保留能独立提取的合格研究。逐项检查对象、操纵或测量、比较组、时间点、重复样本和目标统计量。检查 r、组均值、离散程度、样本量、检验量、自由度、频数及可用的补充数据。一条可用路径即可进入相应关系的候选集。

3. 区分设计合格、统计量可用、可编码、待补证据和最终贡献。整篇排除只记一个主要理由，部分保留的报告不计整篇排除。另列每项研究的证据位置与待查信息。本轮不估计合并效应。

另给可直接用于英文论文的简短依据。用研究问题说明一手调查与实验的范围。用报告指南说明筛选单位，切勿将本项目对二手数据的取舍归因于 PRISMA。可核对 Page et al. (2021) 对报告与研究的区分。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　报告及研究层面的资格表、统计量可用性表、排除依据与更新后的 PRISMA 图。
```

**英文示例**　We focused on surveys and experiments that elicited responses directly from participants. For multistudy reports, we assessed each study separately and summarized exclusions at the report level (Page et al., 2021).

**JR 作者稿的处理**　作者稿的附录 III、IV、V 分别回答研究如何进入样本、哪些研究入选、各样本提供什么证据。三类数量分开记录。

**可核对的文献**　[Page et al. (2021)](https://doi.org/10.1136/bmj.n71)　·　[Li et al. (2024)](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05)

## 04　理论定位与编码方案

```text
$publishable-meta-analysis 请只完成本次任务「理论定位与编码方案」。沿用已确认的研究范围和规则。本轮到上述交付为止，保留原文件。

研究主题与材料　【研究问题、最接近的综述与原始研究、拟纳入文献、已有理论和模型约束】。

1. 先说明本项目要解释的分歧。对读最接近的综述和有代表性的原始研究，逐项比较研究对象、参照对象、测量、情境和时间。区分真正相互冲突的预测与研究对象或结局不同造成的表面差异。

2. 如理论尚未确定，比较最有解释力的候选理论，写出能够区分它们的可观察预测，选择与现有证据匹配的理论。定义 X、M、Y、层级、效应正方向、研究设计与分析单位，区分测量指标和独立结局。已确定的构念、路径和特殊比较完整保留。

3. 拟定调节变量编码本。每项给出正式定义、理论来源、所调节的具体关系、层级、可观察依据、参照组、缺失规则及边界例。区分理论调节与方法控制。预先说明主要比较、依赖处理和拟开展的敏感性分析。已看过结果的探索决策按实际时间说明。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。引言先提出购物决策，再说明按技术属性与任务区分证据有何理论价值。附录 I 和 II 承接既有综述和调节研究的详细对照。范文只作写作参考，只有其发现直接支持当前命题时才引用。

另给可直接用于英文论文的简短依据。为核心构念与每项重要边界提供直接文献依据。先说明定义差异会改变哪项预测，再提出编码规则。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　理论定位短稿、可检验命题与分析对应表、可直接试编的编码本及简明分析计划。
```

**英文示例**　Treating AR/VR as a single intervention leaves open which feature helps shoppers with a particular task. Li et al. (2026) address this question by distinguishing four attributes and relating them to outcomes at different points in the customer journey.

**JR 作者稿的处理**　引言先提出购物决策，再说明按技术属性与任务区分证据有何理论价值。附录 I 和 II 承接既有综述和调节研究的详细对照。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Blut et al. (2026)](https://doi.org/10.1007/s11747-026-01222-9)　·　[Grewal et al. (2018)](https://doi.org/10.1007/s11747-017-0570-5)

## 05　原始统计量提取与研究质量评价

```text
$publishable-meta-analysis 请只完成本次任务「原始统计量提取与研究质量评价」。沿用已确认的研究范围和规则。本轮到上述交付为止，保留原文件。

研究主题与材料　【合格全文、原文附录、Excel 编码模板、编码本及适用的研究质量评价标准】。

1. 逐项核实新纳入研究为一手调查或实验。用 PaperID、StudyID、SampleID、EffectID 关联来源。同一样本多个结局、时间或对比保留不同记录，同一效应的多种统计表示共用编号。识别共用对照、样本重叠和重复发表。

2. 优先使用提供的模板，缺省使用技能内的编码模板。保留变量原名、定义、量表与信度、操纵、组别、样本量、原始统计量、符号、自由度、调整变量、时间及页表位置。精确 p 与阈值分开。不按方向或显著性筛选。提取阶段保留原值，另设派生字段。

3. 依研究设计记录可能影响解释的偏倚来源和判断依据，如抽样与测量、实验分配、流失及选择性报告。若指定工具则按其适用范围评价。只报告真实发生的复核、人员分工与一致性估计。分歧或信息不足单列。

另给可直接用于英文论文的简短依据。解释以样本和效应分别编号的理由。评价工具如有使用，引用其方法原文，避免把编码完整度当作研究质量。多报告归并可核对 Li et al. (2024) 的 Cochrane Handbook 第 5 章。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　原始提取工作簿、质量或偏倚判断表、重叠样本清单、待核项和各层数量。
```

**英文示例**　We linked publications drawing on the same sample and retained separate records for distinct outcomes and time points (Li et al., 2024).

**JR 作者稿的处理**　表 1 给读者较短的构念定义与编码规则，附录 V 承接样本层面的覆盖。原始提取时为两个层级都保留证据。

**可核对的文献**　[Li et al. (2024)](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05)　·　[Higgins et al. (2024)](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)

## 06　构念归并与调节变量赋值

```text
$publishable-meta-analysis 请只完成本次任务「构念归并与调节变量赋值」。沿用已确认的研究范围和规则。本轮到上述交付为止，保留原文件。

研究主题与材料　【已提取的数据、题项或操纵描述、构念定义、调节变量编码本及既定例外】。

1. 按理论含义、测量对象、分析层级、题项内容及测量时点，对每项效应的两个端点分别映射。保留原始名称、分面、上位构念和在该关系中的角色。中介可以在不同关系中位于不同端点。已规定单一 DV 时保留该 DV，其不同指标分别记录。

2. 按已定规则处理边界比较。每个易混淆的构念举一个纳入例和一个相邻排除例，说明哪项内容改变归类。疑难条目保留原始记录，不按系数符号归并。

3. 按指定层级编码调节变量，二元规则写成 1 = 目标条件，0 = 参照条件。保留未报告、未适用、无法判定的差别。由年份、国家或样本统计量推定的变量标出来源、阈值和推定规则。外部指数匹配地区及年份。核对每条路径和每个类别的独立样本覆盖。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。表 1 在一张表内区分构念别名和调节变量的操作规则。相同正式术语一直用到结果与讨论。范文只作写作参考，只有其发现直接支持当前命题时才引用。

另给可直接用于英文论文的简短依据。引用原始定义或量表说明合并依据。把项目自定的操作阈值写成编码决定，区别于文献中的理论定义。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　双端点映射、可分析的调节变量表、编码词典、构念与路径覆盖表及争议条目。
```

**英文示例**　Pan et al. (2025) distinguish purchase intention from purchase behavior. Preserving this distinction in the coding identifies whether a measure captures a planned purchase or a completed transaction.

**JR 作者稿的处理**　表 1 在一张表内区分构念别名和调节变量的操作规则。相同正式术语一直用到结果与讨论。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Pan et al. (2025)](https://doi.org/10.1007/s11747-024-01052-7)　·　[Blut et al. (2026)](https://doi.org/10.1007/s11747-026-01222-9)

## 07　效应量换算与分析样本

```text
$publishable-meta-analysis 请只完成本次任务「效应量换算与分析样本」。沿用既定样本、编码和模型，只有本次明确授权的新分析才运行。已有冻结结果时按原设定核对并报告，不擅自重估。

研究主题与材料　【原始统计量、构念映射、目标效应尺度、正方向、参照组及各模型的纳入规则】。

1. 按设计选择可以恢复的目标效应及抽样方差。区分零阶相关、调整系数、独立组、配对组与重复测量。保留换算公式、输入、方向、所用样本量和必要假设。若以 r 为目标，按既定方法转换至 Fisher z，标记回转尺度。缺少方向、相关参数或精确值时只计算有依据的部分。

2. 对每个关系、矩阵单元、调节模型与敏感性版本建立样本对应表。把原始效应、归并后估计单位、独立样本、报告和推断聚类分别列明，记录缺失协变量及共用对照造成的差别。跨路径重复使用的参与者不重复累计。

3. 对新分析限定为符合方案的一手调查或实验。已冻结的分析只核对并解释差异，保留原样。独立复算典型换算、方向反转及边界案例，交付可复用脚本。本轮不拟合合并模型。

另给可直接用于英文论文的简短依据。解释目标尺度如何保留研究比较的含义，说明重复测量或共享样本影响了哪一项方差计算。设计与换算可参照 Higgins et al. (2024) 的 Cochrane Handbook 第 6 章。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　效应量和方差数据集、换算脚本、按分析编号对应的样本清单、各模型 k 与 N 的明确口径。
```

**英文示例**　We retained the pairing in within-participant comparisons when deriving sampling variances (Higgins et al., 2024).

**JR 作者稿的处理**　Coding procedure 用指标能否相互比较解释取舍。照此说明本项目实际保留的统计量，按本项目的换算规则执行。

**可核对的文献**　[Higgins et al. (2024)](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)　·　[Li et al. (2024)](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05)　·　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)

## 08　效应量整合与异质性

```text
$publishable-meta-analysis 请只完成本次任务「效应量整合与异质性」。沿用既定样本、编码和模型，只有本次明确授权的新分析才运行。已有冻结结果时按原设定核对并报告，不擅自重估。

研究主题与材料　【分析数据、目标关系、正方向、权重与估计方法、依赖处理、区间水平】。

1. 按关系整合可比效应，保留只贡献某一条路径的研究。说明各关系的估计目标。处理同样本多个指标、共用对照与跨报告重叠。按既定方案聚合或采用适用的多层、多变量或稳健方法。区分抽样协方差和真实效应异质性。需要新选方法时，依据设计和独立信息量说明选择。

2. 若按 Fisher z 整合相关，说明变换、权重和方差，回转报告 r 与区间。分别给出效应数、独立样本数、论文数、可核实的 N 和 k 的单位。报告合并效应及置信区间，按模型给出 Q、τ²、I² 和适用的预测区间，说明多层异质性分解。

3. 核对有贡献的唯一报告与纳入流程，解释符合资格但未进入特定模型的情况。保留既定的主分析。复算关键结果，保存脚本、软件版本及输出。

另给可直接用于英文论文的简短依据。用研究情境差异引出所选模型，分别解释均值精度和跨研究差异。只为实际使用的方法配引文。随机效应与预测区间可查 Higgins et al. (2009)。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　整合表、适用的森林图、异质性与样本说明、可复算结果和可直接用于英文 Methods 与 Results 的短段落。
```

**英文示例**　Because study settings varied, we estimated a mean effect across settings and used a prediction interval to characterize the range of true effects expected in a new setting (Higgins et al., 2009).

**JR 作者稿的处理**　表 2 按关系呈现效应与异质性，正文按核心关系成组解释。原稿采用的信度校正仅在本项目确实采用时报告。

**可核对的文献**　[Higgins et al. (2009)](https://doi.org/10.1111/j.1467-985X.2008.00552.x)　·　[Pustejovsky & Tipton (2022)](https://doi.org/10.1007/s11121-021-01246-3)

## 09　小样本效应与稳健性分析

```text
$publishable-meta-analysis 请只完成本次任务「小样本效应与稳健性分析」。沿用既定样本、编码和模型，只有本次明确授权的新分析才运行。已有冻结结果时按原设定核对并报告，不擅自重估。

研究主题与材料　【主分析、独立研究及聚类信息、拟检验的具体威胁、获准的诊断与敏感性设定】。

1. 对每个关键结论明确最可能改变推断的假设，再选择有信息量且已授权的检验。按关系检查独立信息量、效应尺度和精度差异，选择合适的小样本效应检验、漏斗图或选择模型。结合设计与异质性解释图形。

2. 区分异常值、高精度研究和有影响力的研究。只有存在明确规则且获准重估时才制作 with/without 对照，按正确独立单位移除并保持其他设定可比。报告样本变化、估计、区间和结论变化，保留原主结果。若仅需判断必要性，给出判断及依据即可。

3. 如已有 FSN，核实方法、方向、阈值和实际数值，分清零、未计算与不适用。证据不足时单列原因。把足以改变核心结论的敏感性发现写入主文建议，详细输出留给附录。

另给可直接用于英文论文的简短依据。说明为何该诊断能检验本项目的具体风险。把不对称解释为需要结合设计判断的证据，避免作绝对的无偏声明。漏斗图解释可查 Sterne et al. (2011)，再核对适用于本项目效应尺度的方法。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　与主结果配对的诊断及敏感性表、必要图形、可复算脚本、精简英文报告和适合放入附录的明细。
```

**英文示例**　We examined whether effect estimates varied with study precision and considered differences in study design when interpreting funnel plot asymmetry (Sterne et al., 2011).

**JR 作者稿的处理**　作者稿将影响诊断与漏斗图放入附录 VII 和 VIII，主文交代会影响解释的结果。是否重估由风险与批准方案决定。

**可核对的文献**　[Sterne et al. (2011)](https://doi.org/10.1136/bmj.d4002)　·　[Higgins et al. (2009)](https://doi.org/10.1111/j.1467-985X.2008.00552.x)

## 10　Meta-SEM 与直接及间接效应

```text
$publishable-meta-analysis 请只完成本次任务「Meta-SEM 与直接及间接效应」。沿用既定样本、编码和模型，只有本次明确授权的新分析才运行。已有冻结结果时按原设定核对并报告，不擅自重估。

研究主题与材料　【已确定的结构路径、矩阵或逐研究相关及协方差信息、各单元样本、估计方法与可选的限制模型】。

1. 核对各单元相关、k 的单位、N、重叠样本、变量顺序、矩阵可用性和协方差。缺测相关保留缺测。区别正式两阶段 MASEM、单阶段方法和汇总相关矩阵加工作 N 的 SEM。按实际方法处理不确定性。若使用调和平均 N，写明计算单元及依据，与参与者总数区分。

2. 按批准模型保留直接路径、各中介及其关系。报告路径、特定间接效应、总间接、直接和总效应及相应区间，列出可用的 SE、p 与 R²。直接检验涉及的路径差或乘积差。仅在有意义且有依据时报告中介比例。

3. 检查模型识别并按同一参数化核对独立矩数与自由参数。恰好识别且 df = 0 时用一句话解释原因，主文聚焦路径和区间，省略机械拟合值。df > 0 时报告适用的实际拟合指标。仅在明确授权下另估限制模型，在附录写清约束、共同输入和比较结果。不得为增加自由度而自行删路径。

另给可直接用于英文论文的简短依据。说明估计方法如何利用相关信息和处理不确定性。恰好识别时另查可比发表先例，区分统计原理与论文示范。正式 TSSEM 可查 Cheung & Chan (2005)，饱和模型的报告先例可查 Blut et al. (2026, Table 7)。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　矩阵及覆盖表、路径与效应分解表、模型语法、估计输出、英文方法和结果段落。限制模型仅在实际完成时附上。
```

**英文示例**　The model estimated one free parameter for each independent moment (df = 0). We therefore report the path estimates and their confidence intervals, consistent with the treatment of the saturated specification in Blut et al. (2026, Table 7).

**JR 作者稿的处理**　表 3 与图 2 解释路径，附录 IX 给输入矩阵。若确有模型比较，再对应实际估计版本。沿用当前项目批准的路径。

**可核对的文献**　[Cheung & Chan (2005)](https://doi.org/10.1037/1082-989X.10.1.40)　·　[Blut et al. (2026)](https://doi.org/10.1007/s11747-026-01222-9)　·　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)

## 11　HLM 与调节效应

```text
$publishable-meta-analysis 请只完成本次任务「HLM 与调节效应」。沿用既定样本、编码和模型，只有本次明确授权的新分析才运行。已有冻结结果时按原设定核对并报告，不擅自重估。

研究主题与材料　【目标关系、效应量与抽样方差、层级和聚类、调节变量及参照组、既定模型】。

1. 只对指定关系进行多层元回归。若指定 X–Y 总体比较，就只以该关系的效应量为因变量。说明抽样误差、真实效应差异、研究内相关及推断聚类分别如何处理，依数据结构选择层级。保留批准的变量和编码。

2. 先交代被解释的效应量和分析子集，再按调节变量的理论类别分段报告，最后简述方法控制。说明每个调节变量应改变哪条关系及理由。检查二元两组的效应和独立样本覆盖、连续范围、缺失、共线性与有效自由度。清楚区分未报告和参照组。既定缺失处理另保留派生列。

3. 报告 b、SE、CI、p、适用的自由度、联合检验、方差成分及有明确定义的 R²。组间差异使用对应对比检验。区分未调整组均值和调整后的系数。已做过的探索筛选如实单列。不得以显著项数量筛选主模型或将样本层差异解释为个体效应。

另给可直接用于英文论文的简短依据。把理论上的边界条件与统计上的依赖处理分别说明。三层模型、工作协方差和稳健推断各按实际使用的方法引用。三层模型可查 Cheung (2014)，稳健推断可查 Pustejovsky & Tipton (2022)。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　带参照组和组别支持量的调节表、样本分母、必要诊断、可运行脚本、拟合对象及可用于论文的英文说明。
```

**英文示例**　When a study contributed several estimates, the three-level model separated variation among effects within studies from variation between studies (Cheung, 2014).

**JR 作者稿的处理**　表 4 与附录 VI 分别承载调节估计与层级方程。正文按实质类别解释，方法控制单独简述。

**可核对的文献**　[Cheung (2014)](https://doi.org/10.1037/a0032968)　·　[Pustejovsky & Tipton (2022)](https://doi.org/10.1007/s11121-021-01246-3)　·　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Barari et al. (2026)](https://doi.org/10.1007/s11747-026-01186-w)

## 12　条件预测与管理情境

```text
$publishable-meta-analysis 请只完成本次任务「条件预测与管理情境」。沿用既定样本、编码和模型，只有本次明确授权的新分析才运行。已有冻结结果时按原设定核对并报告，不擅自重估。

研究主题与材料　【最终拟合对象或完整系数与协方差、变量编码、分析样本、目标情境与比较水平】。

1. 从最终模型恢复预测方程、估计尺度、中心化、参照组及交互项。优先选择能代表真实决策且有联合样本支持的对比。二元变量可取 0 和 1，连续变量结合观察范围选有实义的水平。明确其余协变量固定值或边际平均分布。

2. 按完整设计向量和系数协方差计算预测均值与区间，再回转到解释尺度。若声称两情境不同，直接计算差异和对应区间，考虑共同模型引起的协方差与非线性变换。分别标明均值 CI 和新研究 PI。若缺协方差等关键输入，仅交付可支持的量。

3. 把单个调节变量的水平预测与同时改变多个取值的情境模拟分开。前者解释一个条件变化，后者说明整组设定。逐项给出管理者、可选行动、参照情境、预测效应和决策含义。相关系数仍用相关尺度解释。保留完整模型，不因展示选择删去非显著项。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。图 3 呈现单个条件的预测，表 6 对照完整管理情境，附录 XIX 给计算规则与取值依据。三个层次分别表达。范文只作写作参考，只有其发现直接支持当前命题时才引用。

另给可直接用于英文论文的简短依据。说明为何对比这两个情境，以及预测均值和新研究真实效应分别回答什么问题。软件引用仅适用于实际使用的软件。区间含义可查 Higgins et al. (2009)。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　情境预测表、可复算脚本、必要的黑白图和英文管理解释。表中列明具体设定、预测值、区间、差异与实际含义。
```

**英文示例**　We estimated the mean effect at each moderator level. The confidence intervals describe uncertainty in those means, while prediction intervals also reflect heterogeneity across settings (Higgins et al., 2009).

**JR 作者稿的处理**　图 3 呈现单个条件的预测，表 6 对照完整管理情境，附录 XIX 给计算规则与取值依据。三个层次分别表达。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Higgins et al. (2009)](https://doi.org/10.1111/j.1467-985X.2008.00552.x)　·　[Viechtbauer (2010)](https://doi.org/10.18637/jss.v036.i03)

## 13　PRISMA 流程图

```text
$publishable-meta-analysis 请只完成本次任务「PRISMA 流程图」。沿用已确认的研究范围和规则。本轮到上述交付为止，保留原文件。

研究主题与材料　【研究主题、当前进度、检索和去重日志、逐篇决定、全文获取记录及已有的分析样本】。

1. 仅绘制或更新当前阶段的英文 PRISMA 2020 流程图。按技能的 PRISMA 提示词核对记录、报告和研究三种单位。区分检索命中与实际导出、文献重复与样本重叠。引文追溯仅计去重后的净新增，并在实际进入的环节接入。

2. 区分候选全文、已尝试、未取得、已评估、全文排除、符合编码资格和对综合有贡献的报告。每份完整排除报告只用一个主要原因，部分入选研究另存。核对每步流入流出和原因合计，若分流或单位变化则显式表示。未知或未开展标为 Pending，仅在真实为零时填零。

3. 采用 Study identification and selection 黄底标题、左侧浅蓝阶段条、左列主流程和右列排除框。引文新增箭头汇入主线，初筛框浅黄、纳入框浅蓝。其余白底、细线、无线条文字和额外图注。示例仅决定版式。

另给可直接用于英文论文的简短依据。说明流程中为何区分报告与研究，明确一份报告含多项研究时的计数方式。报告指南引用放在方法文字中。流程报告可查 Page et al. (2021)。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。表述直接、准确，保留重要不确定性。把文件核查和待解决事项留给作者，不写入论文。

本次交付　可编辑 SVG、高清 PNG、逐节点计数表和简短英文选择过程。依据放在单独回复。
```

**英文示例**　The flow diagram traces records through screening and reports through eligibility assessment. We counted the studies contributing to the synthesis separately (Page et al., 2021).

**JR 作者稿的处理**　附录 III 对应筛选流程，附录 IV 对应研究清单。以项目实际筛选阶段更新两者。

**可核对的文献**　[Page et al. (2021)](https://doi.org/10.1136/bmj.n71)　·　[Rethlefsen et al. (2021)](https://doi.org/10.1186/s13643-020-01542-z)

## 14　引言与理论贡献

```text
$publishable-meta-analysis 请只完成本次任务「引言与理论贡献」。以最新作者稿和已确认输出为准，保留原有编码、模型、样本、术语和明确删除项。只修改要求的内容，不重估。

研究主题与材料　【研究主题、最接近的综述及原始论文、实际可检验的关系、主要发现、目标期刊与已有引言】。

1. 直接写完整英文 Introduction。开头从一个会因文献判断不同而改变的实际决策或理论预测切入。给出比较对象、受影响者与结果，删去不能服务该问题的行业背景。

2. 查阅最接近的综述及一手证据。具体写出各研究比较了什么、测了什么、在何种条件下得出何种判断。区分对同一问题的预测冲突与不同指标或参照组形成的差异。避免仅用“结论不一致、尚缺元分析”概括缺口。

3. 指出现有综述已经确立哪条认识，哪项区分会改变它，本研究用何种可观察比较去判断。逐项写清原认识、本文证据与修正后的理论含义。只承诺研究确实回答的问题。若尚无结果，写可检验的理论增量，不预告发现。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。从具体选择切入，识别既有分类合并了哪些有实质差异的对象，推导这种区分对预测的影响。结尾承诺的每一项贡献都在讨论中得到回答。范文只作写作参考，只有其发现直接支持当前命题时才引用。

从相关研究的具体判断推导本研究的必要性。优先核实最近综述和产生分歧的一手证据，方法名称不充当理论贡献。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。用正式学术英语直接陈述有依据的结论。本节专注理论问题，估计细节随结果报告，未测解释留给未来研究。避免自我辩解，内部核查与作者疑问另列。

本次交付　完整英文引言及实际引用的参考文献。另给作者一份简短的“先前命题、本文检验、讨论应回答什么”对应表。
```

**英文示例**　Customer journey research distinguishes the tasks that precede a purchase from the transaction itself and the experience that follows (Lemon & Verhoef, 2016). For a retailer choosing how to present a product online, the question is which feature of the shopping interface best supports each task.

**JR 作者稿的处理**　从具体选择切入，说明为什么把一种技术作为整体会掩盖关键差异，再分解到属性、解释路径和应用条件。结尾承诺的每一项贡献都在讨论中得到回答。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Lemon & Verhoef (2016)](https://doi.org/10.1509/jm.15.0420)　·　[Pan et al. (2025)](https://doi.org/10.1007/s11747-024-01052-7)

## 15　理论框架与假设推导

```text
$publishable-meta-analysis 请只完成本次任务「理论框架与假设推导」。以最新作者稿和已确认输出为准，保留原有编码、模型、样本、术语和明确删除项。只修改要求的内容，不重估。

研究主题与材料　【已确认理论、构念与量表、关系图、假设或开放问题、对应的分析设计】。

1. 完成英文 Conceptual framework and hypothesis development。每个核心构念先界定对象、层级及与相邻构念的差别，再说明理论为何预测某个比较下的变化。统一名称，与实际指标和操纵相符。只用已有理论构念，保持既定 DV 数量与模型结构。

2. 按研究的核心关系、解释路径和适用条件推进。理论部分按共同原理解释调节变量，结果部分再按可观察的编码类别组织。对中介分别推导 X 与 M、给定 X 后 M 与 Y 的关系和具体间接路径。区分平行与序列。对调节变量说明目标路径、参照状态、理论改变条件及观察层级。将纯方法控制与理论调节分开。对分组假设明确差异应如何直接检验。

3. 每个方向性假设必须有事前逻辑与可对应的检验。证据允许多种方向时保留竞争性预测或开放问题。不得依据已知符号倒推事前假设。拟议的新机制只在未来研究中处理。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。先用图 1 定位构念，再论证核心关系、作用路径和边界条件。按共同理论原理解释条件差异，报告时按变量类别归组。范文只作写作参考，只有其发现直接支持当前命题时才引用。

一手理论来源解释机制，直接相关的实证研究支持方向或边界。用一句话说明为何在当前对照和测量下能区分理论预测。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。用正式学术英语直接陈述有依据的结论。本节专注理论问题，估计细节随结果报告，未测解释留给未来研究。避免自我辩解，内部核查与作者疑问另列。

本次交付　完整英文理论与假设、引用文献、供作者查看的假设与检验对应表。只在要求时另绘概念图。
```

**英文示例**　Pan et al. (2025) identify source credibility as a route through which influencer characteristics relate to consumer responses. Barari et al. (2026) show that virtual influencers receive lower credibility ratings but higher novelty ratings than human influencers. Together, these findings suggest that the weight consumers place on novelty matters for how a credibility disadvantage translates into an overall evaluation.

**JR 作者稿的处理**　先用图 1 定位构念，再论证核心关系、作用路径和边界条件。按共同理论原理解释条件差异，报告时按变量类别归组。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Pan et al. (2025)](https://doi.org/10.1007/s11747-024-01052-7)　·　[Barari et al. (2026)](https://doi.org/10.1007/s11747-026-01186-w)

## 16　研究方法

```text
$publishable-meta-analysis 请只完成本次任务「研究方法」。以最新作者稿和已确认输出为准，保留原有编码、模型、样本、术语和明确删除项。只修改要求的内容，不重估。

研究主题与材料　【检索日志、资格与编码记录、分析数据及脚本、模型输出、已确认方案、目标期刊】。

1. 撰写可用于投稿的英文 Methods。可沿用 Data collection、Coding procedure、Integration of effect sizes、Meta-analytic structural equation modeling、Moderating effects 的次序，按实际研究调整。按读者理解研究的顺序，说明实际来源、检索截止日、文献类型、资格与筛选、构念和调节变量编码、统计量提取与转换、研究质量评价、依赖与异质性处理及实际完成的模型。明确最终样本和各分析子集的单位。

2. 对影响结论的取舍，用简短的研究理由连接操作与方法出处。必要处区分参与者总数、工作样本量和推断聚类。解释已采用的合并尺度、抽样方差、缺失处理、估计方法和区间。模型顺序与 Results 对齐。把可复算的细节放到已有对应附录。

3. 仅写真实发生的注册、双人编码、分歧解决、联系作者、一致性与偏倚评估。保留重要分析选择的时间属性和足以影响解释的条件。材料缺口先核查，仍需作者确认时将问题单列。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。原稿用统计量的可比性解释效应尺度，用效应的嵌套结构解释 HLM。每项决定只展开影响读者理解的理由。范文只作写作参考，只有其发现直接支持当前命题时才引用。

优先写“证据的结构如何决定方法”。直接陈述方法作用，统计出处紧跟对应句。仅在实际采用该方法时使用示例。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。用正式学术英语直接陈述有依据的结论。方法只解释研究怎样开展以及为什么采用这些方法，发现留给结果部分。避免自我辩解，内部核查与作者疑问另列。

本次交付　英文 Methods、必要的附录引文和经核实的参考文献。附上确实需要作者补充的关键信息。
```

**英文示例**　Several samples contributed multiple effect sizes. We therefore used cluster-robust inference to account for dependence among estimates from the same sample (Pustejovsky & Tipton, 2022).

**JR 作者稿的处理**　原稿用统计量的可比性解释效应尺度，用效应的嵌套结构解释 HLM。每项决定只展开影响读者理解的理由。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Pustejovsky & Tipton (2022)](https://doi.org/10.1007/s11121-021-01246-3)　·　[Page et al. (2021)](https://doi.org/10.1136/bmj.n71)　·　[Rethlefsen et al. (2021)](https://doi.org/10.1186/s13643-020-01542-z)

## 17　结果报告

```text
$publishable-meta-analysis 请只完成本次任务「结果报告」。以最新作者稿和已确认输出为准，保留原有编码、模型、样本、术语和明确删除项。只修改要求的内容，不重估。

研究主题与材料　【已批准结果、未舍入输出、关系与模型对应表、主表和附录、目标期刊范文】。

1. 只写英文 Results，保留分析和原始编码。适用时依次使用 Effect size integration、Meta-SEM results、HLM results、Prediction of effect sizes。省略未开展的小节，实际完成的独立实验另述。按发现组织段落，不复述 RQ 编号。

2. 每一节先点明表格或图对应的比较。整合时按关系组概括，结构模型按核心预测变量串联直接和间接路径，HLM 按调节变量类别组织，预测回到具体应用条件。先回答每项实质问题，再给关键估计、区间和必要的比较。说明总体关联与控制其他变量后的路径分别代表什么。报告特定间接效应和总效应。核实 df 和识别情况，恰好识别时解释缘由，省略机械拟合数值。可检验模型按实际输出报告拟合。

3. 调节部分交代因变量、参照组、样本基础和直接对比。预测写清情境及尺度。纳入影响理论判断的接近零且区间较窄的估计、方向反转和敏感性变化。数字以同一版本的输出为准，表格承载完整统计量，正文解释决定性证据。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。表 2 承接关系组，表 3 和图 2 承接直接与间接路径，表 4 承接条件差异，图 3 把系数还原到便于比较的尺度。范文只作写作参考，只有其发现直接支持当前命题时才引用。

让估计本身支持发现。需要解释模型、指标或比较方法时才引用先例，理论对话留给讨论。需要方法引文时用一两句说明其作用并核对原文，另附完整出处。用正式学术英语直接陈述有依据的结论。保留关键方法、估计不确定性和改变结论的发现。避免自我辩解，内部核查与作者疑问另列。

本次交付　完整英文 Results 和必要表图、附录引用。若文表冲突，先定位可靠数值，未决处另报作者。
```

**英文示例**　Across [k] independent samples, [X] was associated with [Y] (r = [estimate], 95% CI [lower, upper]). The estimate for [condition A] exceeded that for [condition B] by [contrast] on the [scale] scale (95% CI [lower, upper]).

**JR 作者稿的处理**　表 2 承接关系组，表 3 和图 2 承接直接与间接路径，表 4 承接条件差异，图 3 把系数还原到便于比较的尺度。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Pan et al. (2025)](https://doi.org/10.1007/s11747-024-01052-7)　·　[Blut et al. (2026)](https://doi.org/10.1007/s11747-026-01222-9)　·　[Barari et al. (2026)](https://doi.org/10.1007/s11747-026-01186-w)

## 18　讨论与管理启示

```text
$publishable-meta-analysis 请只完成本次任务「讨论与管理启示」。以最新作者稿和已确认输出为准，保留原有编码、模型、样本、术语和明确删除项。只修改要求的内容，不重估。

研究主题与材料　【引言、理论与假设、主要和敏感性结果、最相关的一手论文及既有综述】。

1. 撰写英文 General discussion、Theoretical implications、Managerial implications、Limitations and future research。开头直接回答引言中最重要的理论争议。用最具区分力的发现推进论证。

2. 每个理论贡献段回到引言点名的研究，准确陈述其判断，再用本研究对应的估计或直接差异说明哪条判断得到支持、补充或限定。说明修订后在什么条件下预期什么结果。区分总体效应、条件路径、间接效应与跨研究调节，避免把不同估计对象写成矛盾。

3. 管理段落写清谁在何种条件下可比较哪两项行动，哪项证据与决策最相关。限定到实际测量的结局。把尚未测量的解释、实际设计边界和可排除竞争解释的新检验集中到最后一节，每项给出能改变理论判断的预期证据。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。讨论先解释属性差异，再回答路径和边界问题。管理段按具体行动展开。最后把反常发现转化为有区分力的后续研究。范文只作写作参考，只有其发现直接支持当前命题时才引用。

用原研究支持原判断，用本研究的真实证据支持新解释。在同一段落讲清理论认识具体改变了哪一步。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。用正式学术英语直接陈述有依据的结论。保留关键方法、估计不确定性和改变结论的发现。避免自我辩解，内部核查与作者疑问另列。

本次交付　完整英文讨论与文献表。另给作者一份简明对照，指出引言中的每项承诺在讨论何处得到回答。
```

**英文示例**　Lemon and Verhoef (2016) distinguish the tasks consumers face across the customer journey. Li et al. (2026) show why that distinction matters for interface design. Among the attributes examined, immersion was most closely associated with prepurchase outcomes and vividness with purchase outcomes. A retailer’s choice of feature thus depends on the task it seeks to support.

**JR 作者稿的处理**　讨论先解释属性差异，再回答路径和边界问题。管理段按具体行动展开。最后把反常发现转化为有区分力的后续研究。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Lemon & Verhoef (2016)](https://doi.org/10.1509/jm.15.0420)　·　[Pan et al. (2025)](https://doi.org/10.1007/s11747-024-01052-7)　·　[Barari et al. (2026)](https://doi.org/10.1007/s11747-026-01186-w)

## 19　主文表格与概念图

```text
$publishable-meta-analysis 请只完成本次任务「主文表格与概念图」。以最新作者稿和已确认输出为准，保留原有编码、模型、样本、术语和明确删除项。只修改要求的内容，不重估。

研究主题与材料　【指定图表或拟回答的问题、作者旧版表格、构念及编码本、最终结果和排版要求】。

1. 仅制作指定图表。有作者认可的样式时保持列序和分组。依研究内容选取必要展项，不按范文数量凑表。

2. 合并构念与调节变量表使用 Construct、Definition、Aliases/Coding Rules 三列。定义配贴切原文，别名用于主要构念，二元调节变量简写 1 = 目标组，0 = 参照组。整合表明确 k、N、估计和区间，依现有分析再列观察值范围、异质性和可解释的 FSN。空缺、未估计和零分别表示。

3. 结构表按预测变量和效应类型组织直接、间接与总效应。HLM 表说明目标关系、分组、参照和估计精度。情境表连接决策、调节对比、回转预测和管理含义。应用与未来研究表每行连接变量、发现、行动和可检验的新问题。

4. 概念图只显示批准构念与路径，调节箭头指向实际被调节的关系，按组列出主模型调节变量。平行中介间不添加方向箭头，结果图另行标系数。只要求图时不修改主文。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。表 1 合并定义与编码，表 6 让决策者比较情境，表 7 让每条研究发现对应一项行动和下一项检验。按研究实际需要选表。范文只作写作参考，只有其发现直接支持当前命题时才引用。

定义引用理论或量表原文，图表的解释紧扣测量与比较。对情境示例标明假设，计算细节留在对应附录。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。避免自我辩解，内部核查与作者疑问另列。英语 Times New Roman 12 pt，中文宋体 12 pt，表格单倍行距、紧凑无底色。

本次交付　指定的可编辑三线表或高清黑白图，必要时出矢量版。表格紧凑、单倍行距、无底色。核对所有表注、组别和符号。
```

**英文示例**　We pair each predicted effect with the retail decision it informs and describe the assumptions underlying each scenario in the appendix (see Li et al., 2026, for a retail application).

**JR 作者稿的处理**　表 1 合并定义与编码，表 6 让决策者比较情境，表 7 让每条研究发现对应一项行动和下一项检验。按研究实际需要选表。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Pan et al. (2025)](https://doi.org/10.1007/s11747-024-01052-7)

## 20　完成整篇 Manuscript

```text
$publishable-meta-analysis 请只完成本次任务「完成整篇 Manuscript」。以最新作者稿和已确认输出为准，保留原有编码、模型、样本、术语和明确删除项。只修改要求的内容，不重估。

研究主题与材料　【研究主题、最新作者稿或提纲、批准的编码及结果、核心文献、范文、目标期刊与字数】。

1. 直接交付完整英文 manuscript。已有文稿时以最新人工修改版为底稿，无稿时从证据和研究问题写起。先厘清争议、测量、检验和发现的关系，再组织正文。Title、Abstract 和 Keywords 在正文完成后定稿。摘要用简洁语言写问题、研究范围、关键发现和理论意义，默认不列数值和引文，遵循目标期刊的明确要求。

2. Introduction 从实际决策和文献分歧展开，对照最接近的综述提出本文改变的具体认识。Conceptual background and hypothesis development 先界定构念及理论框架，再推导可检验的关系、机制与边界。Methodology 用研究理由解释关键选择。Results 在适用时依次为 Effect size integration、Meta-SEM results、HLM results、Prediction of effect sizes，按关系组解释整合结果，按预测变量串联直接和间接路径，按调节类别解释系数，再以情境比较说明预测含义，省略 RQ 编号。仅对已有的后续实验证据另设一节。

3. General discussion 按引言承诺逐项回应原始文献与综述。管理启示说明决策对象和适用范围。Limitations and future research 由哪些判断仍待区分推导下一项检验。核实参考文献、每个关键数字、术语、表图与附录指向。保留明确删除项。本轮附录只核对，另报同步建议。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。依次推进现实问题、理论分歧、可检验比较、分析和解释。后续实验位于元分析结果之后，只有项目已完成时才单列。范文只作写作参考，只有其发现直接支持当前命题时才引用。

把简短文献依据放在构念定义、关键方法与理论推论附近。经验结果由本项目估计支持，摘要与结果无需机械配文献。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。用正式学术英语直接陈述有依据的结论。保留关键方法、估计不确定性和改变结论的发现。避免自我辩解，内部核查与作者疑问另列。英语 Times New Roman 12 pt，中文宋体 12 pt，表格单倍行距、紧凑无底色。

本次交付　带标题、摘要、关键词、正文、引用文献和必要展项的新版 Word 主文。另附极简作者说明，标出关键取舍及尚需证据的内容。
```

**英文示例**　An overall estimate of retail technology effectiveness leaves a practical question open. Which feature best serves the customer’s immediate task? Li et al. (2026) address this question by relating individual AR/VR attributes to distinct stages of the customer journey.

**JR 作者稿的处理**　依次推进现实问题、理论分歧、可检验比较、分析和解释。后续实验位于元分析结果之后，只有项目已完成时才单列。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Grewal et al. (2018)](https://doi.org/10.1007/s11747-017-0570-5)　·　[Pan et al. (2025)](https://doi.org/10.1007/s11747-024-01052-7)

## 21　完成 Web Appendix

```text
$publishable-meta-analysis 请只完成本次任务「完成 Web Appendix」。以最新作者稿和已确认输出为准，保留原有编码、模型、样本、术语和明确删除项。只修改要求的内容，不重估。

研究主题与材料　【最新主文、已有附录、明确删除项、编码本、分析输出及期刊补充材料要求】。

1. 只编写或修订英文 Web Appendix。先从主文逐处确定读者需要查阅的证据。按用途合并短小重复的材料，保留既有编号体系和明确删除项。缺少必要报告信息时另提出对应位置。每节用一两句写明研究问题、该项分析的作用和样本，再给可独立理解的表、图、方程或说明。

2. 按需要选择已有证据。可包含先前综述对照、筛选与研究名录、构念别名与编码示例、效应换算、偏倚或影响分析、结构矩阵及路径分解、层级方程及调节变量覆盖、情境预测公式与取值依据。后续实验仅在已实施时列入。只有确实估计过的限制模型和剔除后模型才能进入相应对照表。

3. 主文情境表对应附录中的预测规则和情境取值，主文路径表对应实际使用的相关矩阵，主文调节表对应层级方程。每项注明样本单位、参照组、尺度、区间和必要引用。若比较改变结论，给出主文应同步的具体句子。逐一核对正文引用的附录标题、面板、样本、模型和数字，保留独立附录参考文献或遵循期刊规则。主文保持原样。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。作者稿的附录 VI 对应 HLM，IX 对应结构模型输入，XIX 对应情境预测。按当前稿件调整编号和篇幅。范文只作写作参考，只有其发现直接支持当前命题时才引用。

说明一项附加分析能澄清的具体问题。为方法、量表或外部情境取值引用直接来源。以独立读懂为准，省去内部操作记录。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。用正式学术英语直接陈述有依据的结论。保留关键方法、估计不确定性和改变结论的发现。避免自我辩解，内部核查与作者疑问另列。英语 Times New Roman 12 pt，中文宋体 12 pt，表格单倍行距、紧凑无底色。

本次交付　可提交的独立 Web Appendix Word 文件，较长时含目录。另交主文需同步的引文或结果句。
```

**英文示例**　The scenarios combine moderator values that correspond to distinct retail decisions. For each scenario, we first calculated the complete fitted value on the Fisher z scale and then transformed it to a correlation (see Li et al., 2026, for a retail application).

**JR 作者稿的处理**　作者稿的附录 VI 对应 HLM，IX 对应结构模型输入，XIX 对应情境预测。移植的是这种对应关系，编号和篇幅按当前稿件决定。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Pan et al. (2025)](https://doi.org/10.1007/s11747-024-01052-7)　·　[Blut et al. (2026)](https://doi.org/10.1007/s11747-026-01222-9)

## 22　主文与附录联合复审及定稿

```text
$publishable-meta-analysis 请只完成本次任务「主文与附录联合复审及定稿」。以最新作者稿和已确认输出为准，保留原有编码、模型、样本、术语和明确删除项。只修改要求的内容，不重估。

研究主题与材料　【最新主文、Web Appendix、已确认的统计输出、原始引文、作者保留或删除决定、期刊要求】。

1. 以审稿人标准复审，再直接修订两份文件。第一轮按理论、方法及编辑三个角度独立阅读。追踪每个贡献承诺是否有相应检验和讨论，识别最可能改变论文判断的问题。判断引文是否支持原句、讨论是否真正回答引言、结论是否超过设计可支持的范围。

2. 以批准结果为准，逐项核对报告与独立样本、效应数、模型分母、变量名称、比较方向、系数、CI、p、拟合指标及关键敏感性变化。双向检查每条正文指引和附录的具体内容。核实文内引用与文后条目，检查已删内容是否意外恢复、图表分页和匿名要求。

3. 直接修正解释、结构、引用及格式。保持已批准的分析和纳入决定。若结论所需证据不足，收窄到已有证据支持的判断，将关键缺口及解决方式单独告诉作者。修订后重新打开成稿，第二轮复读理论逻辑与所有改动关联处，确认两份文件一致。

写作优先参考 Li et al. (2026, Journal of Retailing, https://doi.org/10.1016/j.jretai.2026.08.003) 的论证方式。把引言贡献与讨论小节配对，把主表与提供证据的附录配对。对照正文的实际论断复读每个目标表格。范文只作写作参考，只有其发现直接支持当前命题时才引用。

修订时把关键命题与原始研究直接对应，保留对结论有实质影响的差异。作者说明可以直接指出问题，论文只呈现学术解释和证据。用一至两句解释关键选择，引用已核对原文的直接依据，给出作者、年份及完整出处。自定规则如实说明。用正式学术英语直接陈述有依据的结论。保留关键方法、估计不确定性和改变结论的发现。把未测机制和研究边界集中写入局限与未来研究。避免自我辩解，内部核查与作者疑问另列。英语 Times New Roman 12 pt，中文宋体 12 pt，表格单倍行距、紧凑无底色。

本次交付　同一版本号的清洁主文与 Web Appendix 两份 Word 文件，以及单独的作者简报。只在实际完成相应检查后报告其结果。
```

**英文示例**　The evidence reported by Li et al. (2026) links immersion most closely to prepurchase outcomes. For retailers seeking to support product evaluation, that pattern makes immersion a promising feature to test.

**JR 作者稿的处理**　把引言贡献与讨论小节配对，把主表与提供证据的附录配对。对照正文的实际论断复读每个目标表格。

**可核对的文献**　[Li et al. (2026)](https://doi.org/10.1016/j.jretai.2026.08.003)　·　[Barari et al. (2026)](https://doi.org/10.1007/s11747-026-01186-w)

## 文献索引与适用范围

Li et al. (2026). [Testing the effects of augmented and virtual reality attributes on the customer journey in online retailing: A meta-analysis](https://doi.org/10.1016/j.jretai.2026.08.003). *Journal of Retailing*. 主要写作范本。作者提供的 R3 稿将理论问题、作用路径和情境差异贯穿全文。表 6 对应附录 XIX 的情境推算。

Rethlefsen et al. (2021). [PRISMA-S: An extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews](https://doi.org/10.1186/s13643-020-01542-z). *Systematic Reviews, 10, 39*. 逐库记录检索来源、日期、策略和去重方法。

Page et al. (2021). [The PRISMA 2020 statement: An updated guideline for reporting systematic reviews](https://doi.org/10.1136/bmj.n71). *BMJ, 372, n71*. 区分记录、报告与研究，说明筛选和实际纳入。

Li et al. (2024). [Chapter 5: Collecting data](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05). *Cochrane Handbook for Systematic Reviews of Interventions, version 6.5*. 关联同一研究的多份报告，保留原始提取信息。

Higgins et al. (2024). [Chapter 6: Choosing effect measures and computing estimates of effect](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). *Cochrane Handbook for Systematic Reviews of Interventions, version 6.5*. 根据结局类型和研究设计选择效应量，处理重复测量和多组比较。

Grewal et al. (2018). [Meta-analysis: Integrating accumulated knowledge](https://doi.org/10.1007/s11747-017-0570-5). *Journal of the Academy of Marketing Science, 46*. 以营销理论问题组织效应整合、调节和结构模型。

Higgins et al. (2009). [A re-evaluation of random-effects meta-analysis](https://doi.org/10.1111/j.1467-985X.2008.00552.x). *Journal of the Royal Statistical Society: Series A, 172, 137–159*. 区分平均效应的精度与新研究中真实效应的分布。

Cheung (2014). [Modeling dependent effect sizes with three-level meta-analyses: A structural equation modeling approach](https://doi.org/10.1037/a0032968). *Psychological Methods, 19, 211–229*. 用三层模型区分研究内与研究间异质性。抽样误差相关性需另行考虑。

Pustejovsky & Tipton (2022). [Meta-analysis with robust variance estimation: Expanding the range of working models](https://doi.org/10.1007/s11121-021-01246-3). *Prevention Science, 23, 425–438*. 依据依赖结构选择工作模型和稳健推断。

Cheung & Chan (2005). [Meta-analytic structural equation modeling: A two-stage approach](https://doi.org/10.1037/1082-989X.10.1.40). *Psychological Methods, 10, 40–64*. 正式两阶段结构方程模型的估计逻辑。普通汇总相关矩阵加单一 N 的做法需另述。

Sterne et al. (2011). [Recommendations for examining and interpreting funnel plot asymmetry in meta-analyses of randomised controlled trials](https://doi.org/10.1136/bmj.d4002). *BMJ, 343, d4002*. 解释漏斗图不对称的多重来源。原文讨论随机试验，其他设计另选合适的检验。

Viechtbauer (2010). [Conducting meta-analyses in R with the metafor package](https://doi.org/10.18637/jss.v036.i03). *Journal of Statistical Software, 36(3), 1–48*. 仅在使用 metafor 时引用软件。预测功能另见对应版本说明。

Pan et al. (2025). [Influencer marketing effectiveness: A meta-analytic review](https://doi.org/10.1007/s11747-024-01052-7). *Journal of the Academy of Marketing Science, 53, 52–78*. 表 1 比较已有综述。网络附录 E、F、J、K 展示结构模型的输入与效应分解。

Blut et al. (2026). [Authenticity in marketing: A conceptual model and meta-analysis](https://doi.org/10.1007/s11747-026-01222-9). *Journal of the Academy of Marketing Science*. 对照构念维度和整体评价。表 7 中模型 1 为饱和模型，作者重点讨论模型 3。

Barari et al. (2026). [Virtual influencer marketing: A meta-analytic review](https://doi.org/10.1007/s11747-026-01186-w). *Journal of the Academy of Marketing Science, 54, 1209–1233*. 比较虚拟与真人影响者。表 9 和表 10 展示分组路径和组间比较。

Lemon & Verhoef (2016). [Understanding customer experience throughout the customer journey](https://doi.org/10.1509/jm.15.0420). *Journal of Marketing, 80(6), 69–96*. 与 Li et al. (2026) 对读，示范引言提出的理论区分怎样回到讨论与具体决策。
