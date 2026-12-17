# 图2.6 修订审核报告

日期：2026-12-12　范围：小范围修订，不重做设计　改动文件：`gen_fig2_6.py`、`fig2_6_data.csv`、`fig2_6.png`、`fig2_6.pdf`、`fig2_6_notes.md`、本报告（新增）

数值层面零改动：44 行数据、所有 response_value 与 factor_value 与修订前逐一相同。修订只涉及浓度口径表述与逐点 value_status。

## 1. P23 进水浓度口径

原文（Mwalusambo et al. 2025）自相矛盾：正文/图注写 "500 mg L⁻¹ of NH₄⁺"（未说明是按 NH₄Cl 还是 NH₄⁺-N 计），Table 4 的 "This study" 行写 3.78 mM。三种读法都不等于 3.78 mM：

| 若 500 mg/L 指 | 换算摩尔浓度 | 与 3.78 mM |
|---|---|---|
| NH₄Cl | 9.35 mM | 不符 |
| NH₄⁺ | 27.7 mM | 不符 |
| NH₄⁺-N | 35.7 mM | 不符 |

旧写法 "500 mg/L NH₄Cl（3.78 mM）" 是两种口径强行拼接，不成立。

处理：P23 四条 series 的 fixed_conditions 统一为
`50 mL、500 mg/L（原文溶质/氮基准不明，另有3.78 mM表述；不用于统一浓度轴）`
CSV 中 12 行 P23 记录全部生效（脚本内已核验 stale 计数 = 0）。notes 新增"口径存疑与呈现约定"节，记录三种换算与原文出处，并注明该浓度不参与任何统一浓度轴、不做同浓度跨文献对比。图面说明格新增一行 "P23进水浓度原文口径不明（500 mg/L与3.78 mM并存），不用于统一浓度轴"。

遗留提示（不属本图，未处理）：3.78 mM ≈ 53 mg-N/L，若以此为准，P23 整个系列落在低浓度档而非高浓度档。图 2.1d 已把 P23 标 unknown，两条图口径一致。

## 2. P16 碳负载：拒绝"视觉统一降级"

核对原 Excel（`FCDI除氨实验数据汇编.xlsx` → `实验数据详表_Experiments` → P16 `EXP_05_PDMC_Content`）及原文结果句：

- 5 wt.%：正文明确 R = 73.9%（最优）
- 9 wt.%：正文明确 R 降至 70.4%（原文 "when the content reached 9%, the removal efficiency dropped to 70.4%"）
- 3 wt.%：标 "Fig. 6e–f [估读]"
- 7 wt.%：标 "Fig. 6e–f [估读]"

判定：5 与 9 保留 exact，3 与 7 保留 estimated。旧版"为统一呈现把所有点降为 estimated"的理由不成立，已撤销。CSV 中该系列 value_status 由 `estimated×4` 改为 `estimated, exact, estimated, exact`。

同构成因：原脚本的图例逻辑用 `if exact_x: ... elif est_x: ...`，一个系列只要有一个 exact 点就走实心标签分支，混合状态会被静默吞掉。现已改为逐点 scatter，实心/空心按每个点的 status 独立绘制，并单独补图例代理，因此 mixed 系列可以正确显示（见 B 面板 P16：3 与 7 空心、5 与 9 实心）。

## 3. 图例补齐

第三格（说明格）图例改为显式两行：

- 实心=正文精确值（exact）
- 空心=估读（estimated）

并在说明正文首行增加"逐点标注：同一系列可同时含实心与空心点"。图副标题同步改为"实心=正文精确值；空心=估读（同一系列可混合）"。原图上此信息只隐含在"实心点为正文精确值，空心点为原图估读值"里，没有作为图例条目，且未说明混合可能性。

## 4. 重跑与产物

`python3 gen_fig2_6.py` 正常退出，输出 `Generated 44 data rows and figure files`。

- `fig2_6_data.csv`：44 行（不含表头），UTF-8 with BOM，列结构不变
- `fig2_6.png`：300 dpi
- `fig2_6.pdf`：矢量，fonttype 42
- `fig2_6_notes.md`：图注建议、A–D 节固定条件、新增口径存疑节
- `fig2_6_revision.md`：本报告

## 未触及

- 面板布局、配色、marker、ylim、其他三篇文献（P07、P16 电压/流速、P17）的任何条件与状态
- P07 pH 系列、P17 电解质系列
- 证据库、Excel 源表、其他图的任何文件
