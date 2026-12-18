# PRISMA 2020 文献识别与筛选流程图

可单独复制下文。将方括号内的内容换成项目资料，沿用同一版式逐阶段更新。

请根据【检索与去重日志、逐篇初筛清单、全文获取记录、资格评估及排除清单、最终分析样本中已有的资料】，为【研究主题】生成或更新英文 PRISMA 2020 流程图。当前进度为【摘要初筛／全文获取／全文评估与编码资格／最终定量整合】。只处理已完成的工作。以实际记录为准，示例图只提供版式。

## 版式

- 白色背景，左侧主流程、右侧补充和排除信息。页面宽高比约 1.14，按来源和排除原因的行数调整高度。
- 顶部用黄色圆角横条，居中加粗 **Study identification and selection**。左侧用浅蓝色竖条标注 **Identification**、**Screening**、**Included**，文字自下向上。Screening 覆盖初筛、全文获取和全文评估。
- 主流程用向下的细实线箭头连接。各排除框的箭头由左向右。**Citation searches** 从右向左汇入去重后、初筛前的主流程线。引文追溯仅计跨来源去重后新增且进入同一轮初筛的记录。
- **Title/abstract screening** 框用浅黄色，最终纳入框用浅蓝色，其余框白底。统一深灰色细边框、轻微圆角、英文居中。框标题加粗，数量另起一行，格式为 (n = 1,234)。各来源和各排除原因用常规字重，每项一行，过长时换行并增加框高。
- 所有箭头连接框边缘或主流程线，线上不写文字。不加阴影、渐变、装饰图标、额外图例或图注。

## 节点与内容

| 左侧主流程，自上而下 | 右侧节点 |
|---|---|
| 按来源逐行列出实际记录数，例如 Scopus、PubMed、Semantic Scholar、ProQuest 各自的 (n = …) | **Duplicates removed**。如有其他筛查前移除记录，另行列明。下方单列 **Citation searches**，用反向箭头汇入主流程。 |
| **Title/abstract screening** | **Records excluded at title/abstract screening** |
| **Reports sought for retrieval** | **Reports not retrieved** |
| **Full-text reports assessed for eligibility** | **Full-text reports excluded**，列出总数及每项主要原因的数量 |
| **Reports included in the meta-analysis** | 留空 |

同一来源的多轮检索可汇总展示，日志中保留每轮记录。未开展引文追溯时省略该支路。若已将引文结果并入来源框，不能在右侧再次相加。另行进入全文阶段的引用或独立筛选批次，应在实际进入的环节接入，必要时分流绘制。

全文排除框只保留实际发生的原因，逐行列出，不用项目符号。可采用 Scope or population mismatch、Review or theoretical report、Secondary data analysis、Qualitative-only evidence、Ineligible research design、Target statistics unavailable、Duplicate or overlapping sample、Retracted report 等名称。每篇被排除的报告只记一个主要原因。保留部分子研究的报告不再计为整篇排除，子研究的处理另存。

## 分阶段更新

1. **摘要初筛**。填写来源、去重、引文追溯、初筛与初筛排除数。尚未寻求全文时将第三个主框标为 **Reports selected for full-text retrieval**，填写已核对的候选报告数。题名相关但摘要缺失、方法不明的记录可进入候选。未开展的后续节点保留框体并显示 **Pending**。
2. **全文获取**。第三个主框改为 **Reports sought for retrieval**，仅计已经寻求获取的报告。区分尚未尝试、仍在获取、未取得、已取得和已评估。未取得的全文不属于全文评估后排除。
3. **全文评估与编码资格**。更新已评估报告数、排除总数和原因明细。单列 **Reports eligible for quantitative coding**。仅纳入经全文核实的一手问卷或实验效应，排除二手数据及不可分离的混合估计。最终贡献报告数仍显示 **Pending**。
4. **最终定量整合**。按实际贡献效应的唯一报告编号填写最终纳入数。若有符合编码条件但未进入本次整合的报告，单独列明数量和去向。所有待定项解决后移除 Pending。研究数、独立样本数与效应量数分别核对，不替代报告数。

## 数量核对与交付

- 初筛记录数 = 各来源实际进入去重流程的记录数合计 − 重复记录 − 其他筛查前移除记录 + 未在左框计入的引文追溯净新增记录。检索界面命中数与实际导出数分开记录。
- 初筛记录数 = 初筛排除数 + 待定记录数 + 保留记录数。按记录与报告的对应关系核实候选报告数，再区分已寻求获取和尚未尝试。
- 已寻求获取数 = 已取得数 + 确认未取得数 + 获取中数量。已取得数 = 已评估数 + 尚未评估数。
- 已评估数 = 各主要原因排除数之和 + 资格待定数 + 具备编码资格的报告数。最终纳入数从实际分析清单复核。
- 未进行的环节写 Pending，已核实的零值写 (n = 0)。来源缺失、计数冲突或单位不同的地方标明待核，给出差额和需要核对的环节，禁止为了配平补造数量。
- 交付同一版图的白底 **600 dpi PNG**、**矢量 PDF**、**可编辑 SVG**，另附节点核对表，逐项列出数量、计数单位、来源和计算依据。逐一检查文字、箭头、边框、长标签及数字，确认各格式与清单一致。
