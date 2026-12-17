#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""图 2.1 与图 2.5 生成脚本。

数据源（唯一）：
  1) FCDI除氨文献实验数据汇编.xlsx  （文献概览表_Overview / 实验数据详表_Experiments）
  2) FCDI除氨文献综合分析与实验设计建议.md （仅取"本文设计取值"标记线）

输出：
  fig2_1_2_5_data.csv   绘图数据总表（长表，panel 字段区分图/子图）
  fig2_1.png / fig2_1.pdf
  fig2_5.png / fig2_5.pdf

口径说明（详见 fig2_1_2_5_notes.md）：
  * 图 2.1 的所有计数均为"论文级"，每篇文献只计一次；运行模式按"电极浆料循环构型"
    人工归并为 6 个互斥类，不做字符串出现次数统计。
  * 图 2.5 的区间条画的是各实验组"完整参数梯度"字段中的**设计水平**（非响应值、
    非估读值）；0 V / 0 wt.% 等对照水平以空心标记单列，不参与 vmin/vmax。
  * 跨文献不连线、不作同工况因果结论。
"""
import csv
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
from matplotlib.patches import FancyArrowPatch, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER_DIR = os.path.dirname(HERE)
XLSX = os.path.join(PAPER_DIR, "FCDI除氨文献实验数据汇编.xlsx")

# ----------------------------------------------------------------------------
# 0. 绘图样式（academic-plotting skill：Workflow 2，Okabe-Ito 色盲安全色板）
# ----------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": ["Times New Roman", "Songti SC", "Arial Unicode MS"],
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 8.5,
    "legend.fontsize": 7.5,
    "legend.frameon": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.18,
    "grid.linestyle": "-",
    "lines.linewidth": 1.2,
    "lines.markersize": 4,
    "axes.unicode_minus": False,
})
C_BLUE, C_SKY, C_GREEN, C_ORANGE, C_VERM, C_PINK = (
    "#0072B2", "#56B4E9", "#009E73", "#E69F00", "#D55E00", "#CC79A7")
C_GREY, C_DARK = "#B0BEC5", "#37474F"
FIG_FULL = (7.2, 5.9)

# ----------------------------------------------------------------------------
# 1. 论文级归并表（人工判读，38 篇，互斥归并）
#    mode_class: 电极浆料循环构型；scenario: 主研究场景；target: 目标污染物体系
#    conc_level: 基准进水氨氮浓度档（低 ≤100 / 中 100–500 / 高 >500 mg N/L）
#    benchmark: 低浓度 SCC 对标子集（自述 SCC 混合循环且无模式冲突 + 基准氨氮
#               ≤100 mg N/L + 氨氮为响应之一）
# ----------------------------------------------------------------------------
SCC = "SCC 混合循环"
ICC = "ICC 独立闭环"
MIX = "多模式耦合或对比"
SC = "单路串联（原文标 SC）"
NA_MODE = "原文未写明"
CONFLICT = "原文自述冲突"

PAPERS = [
    # id, year, mode_class, scenario, target, conc_level, baseline_conc, benchmark, note
    ("P01", 2025, SCC, "非氨氮或无氨氮数据", "非氨氮体系", "不适用", "KH2PO4 4–600 mg/L（无氨氮）", False,
     "除磷体系，全部实验组排除出图 2.5"),
    ("P02", 2019, MIX, "市政污水及二级出水", "氨氮+磷", "低", "NH4+-N 10 mg/L", False,
     "FCDI-S 分离流与 FCDI-C 混合流对比"),
    ("P03", 2022, ICC, "工业高浓度废水", "氨氮单一", "中", "NH4+-N 240–250 mg/L", False, ""),
    ("P04", 2022, ICC, "工业高浓度废水", "氨氮单一", "中", "NH4+-N 255 mg/L", False, ""),
    ("P05", 2024, MIX, "工业高浓度废水", "氨氮单一", "中", "NH4+-N 248.5 mg/L", False,
     "脱盐室 SCC + 回收室 ICC 耦合"),
    ("P06", 2025, ICC, "污泥与餐厨厌氧发酵液", "氨氮+磷+有机酸", "中", "NH4+-N 370 mg/L", False, ""),
    ("P07", 2018, SCC, "市政污水及二级出水", "氨氮单一", "低", "NH4+-N 20 mg N/L", True,
     "0 V 对照仅在 Fig. S3，正文无定量"),
    ("P08", 2020, MIX, "畜禽与农业废水", "氨氮单一", "高", "100 mM NH4Cl ≈ 1400 mg N/L", False,
     "目标离子 ICC + 副产物离子 SCC"),
    ("P09", 2021, SCC, "市政污水及二级出水", "氨氮单一", "低", "20 mg/L NH4Cl（正文另写 20 mg/L NH4+-N）", True,
     "浓度口径原文自相矛盾：2.1 节写 20 mg/L NH4+-N，表 S1 与图 5b 对应 20 mg/L NH4Cl（≈5.2 mg N/L）；"
     "两种口径均 ≤100 mg N/L，浓度档仍为低"),
    ("P10", 2024, ICC, "市政污水及二级出水", "氨氮单一", "低", "NH4+-N 40 mg N/L", False, ""),
    ("P11", 2022, SCC, "畜禽与农业废水", "氨氮单一", "高", "80 mM NH4HCO3 ≈ 1120 mg N/L", False, ""),
    ("P12", 2026, SC, "模拟含氨废水（材料与机理）", "氨氮单一", "低", "50 mg/L (NH4)2SO4 ≈ 10.6 mg N/L", False,
     "物理连接与 P13/P38 同为单罐混合，原文标 single-cycle"),
    ("P13", 2023, SCC, "污泥与餐厨厌氧发酵液", "氨氮单一", "中", "NH4+-N 180–200 mg/L", False, ""),
    ("P14", 2025, SCC, "污泥与餐厨厌氧发酵液", "氨氮单一", "中", "NH4+-N 200 mg/L", False, ""),
    ("P15", 2025, NA_MODE, "污泥与餐厨厌氧发酵液", "氨氮单一", "低", "NH4+-N 55 mg/L", False,
     "仅写「流动电极 50 mL 以 30 mL/min 循环」，未写明阴阳极是否共槽"),
    ("P16", 2023, SCC, "模拟含氨废水（材料与机理）", "氨氮单一", "中", "10 mM NH4Cl ≈ 140 mg N/L", False, ""),
    ("P17", 2020, SC, "市政污水及二级出水", "氨氮单一", "低", "5 mM NH4Cl ≈ 70 mg N/L", False,
     "物理连接与 P13/P38 同为单罐混合，原文标 single-cycle"),
    ("P18", 2025, SCC, "市政污水及二级出水", "氨氮单一", "低", "100 mg/L NH4Cl ≈ 26.2 mg N/L", True, ""),
    ("P19", 2026, SCC, "市政污水及二级出水", "氨氮单一", "低", "100 mg/L NH4Cl ≈ 26.2 mg N/L", True, ""),
    ("P20", 2026, CONFLICT, "市政污水及二级出水", "氨氮单一", "低", "NH4+-N 43 mg/L", False,
     "摘要与引言称 SCC，2.3 节与 Table 1 称两极分别循环（ICC-M-FCDI）"),
    ("P21", 2025, ICC, "市政污水及二级出水", "氨氮单一", "低", "5 mM NH4Cl ≈ 70 mg N/L", False,
     "主体系 ICC；仅双电流阶跃测试改用 SCC"),
    ("P22", 2022, ICC, "畜禽与农业废水", "氨氮单一", "中", "500 mg/L NH4Cl ≈ 131 mg N/L", False,
     "原文自述「正负极液各自独立循环的封闭间歇再生模式（非 SCC）」"),
    ("P23", 2025, SCC, "模拟含氨废水（材料与机理）", "氨氮单一", "unknown",
     "原文 500 mg/L 与 Table 4 的 3.78 mM 互斥", True,
     "基准浓度口径存疑：正文与图注写 500 mg/L（未注明 NH4+-N 或 (NH4)2SO4），Table 4 写 3.78 mM；"
     "按 Eq.(6) 反算与 3.78 mM 自洽（≈53 mg N/L），但两种口径跨越低/中两档，故浓度档标 unknown；"
     "量级上仍满足 ≤100 mg N/L，保留在对标子集，不用于统一浓度轴"),
    ("P24", 2026, SCC, "市政污水及二级出水", "氨氮单一", "低", "5.54 mM NH4Cl ≈ 77.6 mg N/L", True, ""),
    ("P25", 2025, SCC, "市政污水及二级出水", "氨氮+磷", "低", "NH4+-N 50 mg/L", True, "含磷体系"),
    ("P26", 2023, SCC, "污泥与餐厨厌氧发酵液", "氨氮+磷+有机酸", "中", "NH4+-N 110 mg/L", False, ""),
    ("P27", 2023, SCC, "污泥与餐厨厌氧发酵液", "氨氮+磷+有机酸", "中", "NH4+-N 500 mg/L", False, ""),
    ("P28", 2025, SCC, "污泥与餐厨厌氧发酵液", "氨氮+磷+有机酸", "中", "NH4+-N 500 mg/L", False, ""),
    ("P29", 2026, SCC, "污泥与餐厨厌氧发酵液", "氨氮+磷+有机酸", "中", "NH4+-N 500 mg/L", False, ""),
    ("P30", 2026, SCC, "工业高浓度废水", "氨氮单一", "中", "NH4+-N 200 mg/L", False,
     "原文把 SCC 展开为 synchronized current control"),
    ("P31", 2018, ICC, "市政污水及二级出水", "氨氮单一", "低", "NH4+-N 40 mg/L", False,
     "汇编年份记 2018（2017 年 12 月在线首发）"),
    ("P32", 2018, MIX, "市政污水及二级出水", "氨氮单一", "低", "NH4+-N 43 mg/L", False, "ICC 与 SCC 对比"),
    ("P33", 2019, ICC, "市政污水及二级出水", "氨氮单一", "低", "NH4+-N 43 mg/L", False, ""),
    ("P34", 2026, SCC, "污泥与餐厨厌氧发酵液", "氨氮+磷+有机酸", "中", "NH4+-N 500 mg/L", False,
     "常规实验 SCC，赖氨酸迁移实验改 ICC"),
    ("P35", 2026, NA_MODE, "工业高浓度废水", "氨氮单一", "高", "NH4+-N 950–1050 mg/L", False,
     "四通道、阳极与回收室电极各自循环，未写明是否混合再生"),
    ("P36", 2026, SCC, "食品加工二级出水", "氨氮+磷", "低", "NH4+-N 50 mg/L", True, ""),
    ("P37", 2026, ICC, "非氨氮或无氨氮数据", "非氨氮体系", "不适用", "无氨氮基准（Δc = 30 mM 盐）", False,
     "模拟/指标汇总，无分物种实验数据，全部实验组排除出图 2.5"),
    ("P38", 2025, SCC, "畜禽与农业废水", "氨氮+磷", "低", "氨氮 100 mg/L（单溶质）", True,
     "未注明 100 mg/L 是以 N 还是以 NH4Cl 计；两种口径均 ≤100 mg N/L，浓度档仍为低"),
]

# ----------------------------------------------------------------------------
# 2. 图 2.5 参数梯度表（设计水平，取自各实验组"完整参数梯度"字段）
#    字段：param_key, paper, exp_group, levels, control_levels, conversion, note
#    control_levels: 0 V / 0 wt.% 等对照水平，空心标记，不计入 vmin/vmax
# ----------------------------------------------------------------------------
RANGES = [
    # ---- 外加电压 V（充电/工作电压；不含反向放电电压）----
    ("voltage", "P03", "EXP_02_Charging_Voltage", [1.2, 2.5, 4.5], [],
     "", "高充电电压可行性；4.5 V 远超 1.23 V"),
    ("voltage", "P07", "EXP_01_Working_Voltage", [0.2, 0.4, 0.6, 0.8, 1.2], [0.0],
     "", "0 V 对照仅见 Fig. S3，正文无定量"),
    ("voltage", "P10", "EXP_03_Charging_and_Discharging_Voltage",
     [0.5, 0.9, 1.2, 1.6, 2.0, 2.5], [0.0],
     "", "2.4 节文字简述为 0–2 V，Fig. 4 实测 7 水平"),
    ("voltage", "P11", "EXP_01_Voltage_and_Flowrate", [0.6, 0.9, 1.2, 1.5, 1.8], [],
     "", "与进水流速 5×5 双因素"),
    ("voltage", "P16", "EXP_03_Applied_Voltage", [0.6, 0.8, 1.0, 1.2], [], "", ""),
    ("voltage", "P18", "EXP_02_Applied_Voltage", [0.4, 0.8, 1.2], [], "", "CA 与 AC 两组对照"),
    ("voltage", "P19", "EXP_02_Voltage_and_Flowrate", [0.6, 0.9, 1.2], [], "",
     "T-FCDI 与 F-FCDI 两组对照"),
    ("voltage", "P20", "EXP_02_Charging_Voltage_and_HRT", [1.2, 1.6, 2.0, 2.4], [], "", ""),
    ("voltage", "P23", "EXP_04_Applied_Voltage", [0.6, 0.8, 1.0, 1.2], [], "", ""),
    ("voltage", "P30", "EXP_02_Working_Voltage", [0.4, 0.6, 0.8, 1.0, 1.2], [0.0],
     "", "0 V 为物理吸附对照"),
    ("voltage", "P36", "EXP_04_Applied_Voltage_Opt", [1.0, 1.2, 1.5, 1.8], [0.0],
     "", "0 V 为自然吸附对照"),

    # ---- 碳负载 wt.% ----
    ("carbon", "P02", "EXP_01_Carbon_Loading_FCDI_S", [5, 10, 15], [], "", "FCDI-S 分离流"),
    ("carbon", "P03", "EXP_03_Carbon_Content_and_NH3_Adsorption", [2.5, 5, 10], [], "", ""),
    ("carbon", "P05", "EXP_02_Desalination_Chamber_Carbon_Content", [1.3, 2.5, 3.6], [], "",
     "仅脱盐室 CB 含量，回收室固定 2.5 wt.%"),
    ("carbon", "P06", "EXP_04_Carbon_Content_with_0wt_Control", [2.5, 5.0, 7.5], [0.0],
     "", "0 wt.% 为无碳空白对照"),
    ("carbon", "P09", "EXP_01_AC_Content_vs_CF", [5, 10, 15], [], "", "与初始浓缩倍数 3×3 正交"),
    ("carbon", "P12", "EXP_05_Carbon_Slurry_Content", [2.5, 5, 7.5, 10], [], "", ""),
    ("carbon", "P16", "EXP_05_PDMC_Content", [3, 5, 7, 9], [], "",
     "3.3.4 节首句误写 10 wt.%，按 2.4 节与 Fig. 6e–f 取 3/5/7/9"),
    ("carbon", "P18", "EXP_04_Carbon_Dosage", [0.5, 1.0, 1.5], [], "", "CA 与 AC 两组对照"),
    ("carbon", "P19", "EXP_01_Carbon_and_CB_Content", [2.5, 5.0, 7.5], [], "", ""),
    ("carbon", "P20", "EXP_01_Carbon_Content_and_ORR_Control", [2.5, 5.0, 10], [], "", ""),
    ("carbon", "P21", "EXP_01_Carbon_Loading_vs_ED", [2, 5, 10], [0.0], "",
     "0 wt.% 为纯 ED 对照"),
    ("carbon", "P23", "EXP_06_Carbon_Content", [1.0, 1.5, 2.0, 2.5], [], "",
     ">2.5 wt.% 因管路堵塞无法运行"),
    ("carbon", "P32", "EXP_01_Carbon_Content", [2, 5, 10], [0.0], "", "0 wt.% 为无碳对照"),
    ("carbon", "P33", "EXP_01_Carbon_Content", [2, 5, 10], [0.0], "", "0 wt.% 为纯水空白对照"),

    # ---- 电极液 NaCl 浓度 mM ----
    ("nacl", "P17", "EXP_01_Electrolyte_NaCl_Conc_and_ED_Blank", [10, 20, 30], [0.0], "",
     "另设无颗粒纯 ED 空白"),
    ("nacl", "P21", "EXP_03_Electrolyte_Salinity_and_Double_Current_Step",
     [50, 100, 200, 500], [], "0.05/0.1/0.2/0.5 M → mM",
     "与碳固含量 4 水平同组"),

    # ---- 进水流速 mL/min ----
    ("feed_flow", "P07", "EXP_02_Flow_Rates", [5.00, 6.38, 7.75], [], "",
     "5 组进水-电极流速配比中的进水水平；电极水平见电极流速面板"),
    ("feed_flow", "P11", "EXP_01_Voltage_and_Flowrate", [1, 2, 3, 4, 5], [], "",
     "单程进水，与电压 5×5 双因素"),
    ("feed_flow", "P16", "EXP_04_Feed_Flow_Rate", [2.5, 5, 7.5, 10, 12.5], [], "", ""),
    ("feed_flow", "P19", "EXP_02_Voltage_and_Flowrate", [5, 10, 15], [], "", ""),
    ("feed_flow", "P30", "EXP_03_Flow_Rate", [14.4, 19.2, 24.0], [], "",
     "进水与电极等流速；Fig. 4b 另含交叉组合，未纳入"),

    # ---- 电极浆料流速 mL/min ----
    ("elec_flow", "P07", "EXP_02_Flow_Rates", [5.00, 6.38, 7.75], [], "", ""),
    ("elec_flow", "P12", "EXP_06_Electrode_Flow_Rate", [8.2, 20, 40], [], "", ""),
    ("elec_flow", "P18", "EXP_03_Electrode_Flowrate", [10, 20, 30], [], "", "CA 与 AC 两组对照"),
    ("elec_flow", "P23", "EXP_03_Flow_Rate", [5.0, 7.5, 10.0, 12.5], [], "",
     "原文标题为流动电极流速；综合分析 md 另作进水流速引用，此处按原文"),
    ("elec_flow", "P35", "EXP_02_Current_Density_and_Flow_Rate", [20, 38, 48], [], "",
     "原文仅写「循环流速」，未区分进水与电极"),
    ("elec_flow", "P36", "EXP_05_Flow_Rate_Opt", [10, 20, 30, 40, 50], [], "", ""),

    # ---- 水力停留时间 HRT min ----
    ("hrt", "P03", "EXP_04_HRT_Optimization", [0.5, 1.0, 1.2, 1.5], [], "", "单程进水"),
    ("hrt", "P06", "EXP_01_HRT", [3.94, 5.87, 7.45, 10.9], [], "", ""),
    ("hrt", "P20", "EXP_02_Charging_Voltage_and_HRT", [0.5, 1.0, 1.5, 2.0], [], "", ""),
    ("hrt", "P31", "EXP_02_HRT_Feed_FlowRate", [0.98, 1.48, 1.96, 2.94], [], "",
     "对应进水流速 2.55 → 0.85 mL/min"),
    ("hrt", "P32", "EXP_03_HRT_Feed_FlowRate", [0.98, 1.48, 1.96, 2.94], [], "", ""),

    # ---- 初始 pH ----
    ("ph", "P06", "EXP_03_Influent_pH", [2.5, 4.5, 7.5, 10], [], "",
     "2.3 节写 9.5，Fig. 2c 与 3.1.1 节写 10，按图取 10"),
    ("ph", "P07", "EXP_05_Initial_pH_Effect",
     [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], [], "", "11 水平"),
    ("ph", "P11", "EXP_02_Feed_pH_with_Monovalent_Membrane", [7.3, 7.9, 8.5], [], "",
     "单价选择性膜体系"),
    ("ph", "P23", "EXP_05_Initial_pH", [5, 6, 7, 8], [], "", ""),
    ("ph", "P25", "EXP_03_Initial_pH_and_NP_Conc_Ratio", [4, 5, 6, 7, 8, 10], [], "",
     "含磷体系"),
    ("ph", "P27", "EXP_01_Feed_pH_Separation", [5.0, 7.0, 9.0], [], "", ""),
    ("ph", "P28", "EXP_02_Feed_pH_Separation", [5.0, 7.0, 9.0], [], "", ""),
    ("ph", "P30", "EXP_05_Feed_pH_and_Zeta", [2, 4, 6, 8, 10], [], "", ""),
    ("ph", "P34", "EXP_04_Lysine_pH_and_ICC_Migration", [6.5, 9.0, 11.5], [], "",
     "含赖氨酸体系，跨 NH4+ pKa 9.25"),
    ("ph", "P36", "EXP_03_Initial_pH_Opt", [7, 8, 10], [], "", ""),

    # ---- 初始氨氮浓度 mg N/L ----
    ("conc", "P07", "EXP_04_Initial_Concentration_and_EIS", [20, 40, 60, 80, 100], [], "", ""),
    ("conc", "P12", "EXP_07_Influent_Concentration", [5.3, 10.6, 31.8, 169.5, 339.0], [],
     "(NH4)2SO4 25/50/150/800/1600 mg/L × 28/132.14", "原文以 (NH4)2SO4 计"),
    ("conc", "P18", "EXP_05_Initial_NH4Cl_Conc", [5.2, 10.5, 15.7, 20.9, 26.2], [],
     "NH4Cl 20/40/60/80/100 mg/L × 14/53.49", "原文以 NH4Cl 计"),
    ("conc", "P19", "EXP_03_Initial_Conc_and_Single_Ions", [13.1, 26.2, 65.4], [],
     "NH4Cl 50/100/250 mg/L × 14/53.49", "原文以 NH4Cl 计"),
    ("conc", "P25", "EXP_03_Initial_pH_and_NP_Conc_Ratio", [80, 100, 200, 300, 500], [], "",
     "固定 100 mg-P/L 的模拟畜禽废水"),
    ("conc", "P30", "EXP_04_Initial_Concentration", [40, 80, 120, 160, 200], [], "", ""),
    ("conc", "P38", "EXP_04_Initial_Conc_and_Kinetics", [100, 500, 1000], [], "",
     "单溶质 NH4Cl，原文标为氨氮 mg/L"),

    # ---- 电流密度 A/m² ----
    ("current", "P05", "EXP_03_Current_Density", [19.7, 24.7, 29.6, 34.6], [], "", ""),
    ("current", "P06", "EXP_02_Current_Density", [6.7, 10.0, 13.3, 16.6], [], "", ""),
    ("current", "P14", "EXP_03_Current_Optimization", [3.33, 6.67, 13.33], [],
     "5/10/20 mA ÷ Aeff 15.0 cm²", "原文以 mA 计，按有效膜面积换算"),
    ("current", "P15", "EXP_04_Current_Optimization_and_SingleSalt_Mechanism",
     [3.33, 6.67, 13.33], [], "5/10/20 mA ÷ Aeff 15.0 cm²", "原文以 mA 计，按有效膜面积换算"),
    ("current", "P31", "EXP_01_Current_Density", [3.0, 5.8, 11.5, 17.2], [], "",
     "按有效 CEM 面积 34.9 cm² 归一化"),
    ("current", "P32", "EXP_02_Current_Density", [1.8, 3.4, 6.8, 10.4], [], "", ""),
    ("current", "P35", "EXP_02_Current_Density_and_Flow_Rate", [18, 24, 28, 36], [], "", ""),
]

PARAM_META = {
    # key: (面板标签, 单位, x 轴是否对数, 本文设计取值)
    "voltage": ("外加电压", "V", False, 1.2),
    "carbon": ("碳负载", "wt.%", True, 2.0),
    "nacl": ("电极液 NaCl", "mM", True, 8.55),
    "feed_flow": ("进水流速", "mL/min", False, 10.0),
    "elec_flow": ("电极浆料流速", "mL/min", False, 20.0),
    "hrt": ("水力停留时间 HRT", "min", True, None),
    "ph": ("初始 pH", "—", False, 6.5),
    "conc": ("初始氨氮浓度", "mg N/L", True, 30.0),
    "current": ("电流密度", "A/m²", True, None),
}
PARAM_ORDER = ["voltage", "carbon", "nacl", "feed_flow", "elec_flow",
               "hrt", "ph", "conc", "current"]

# ----------------------------------------------------------------------------
# 3. 读取 Excel（年份、来源、固定条件、估读标记）
# ----------------------------------------------------------------------------
wb = openpyxl.load_workbook(XLSX, data_only=True)
ov_rows = list(wb["文献概览表_Overview"].iter_rows(values_only=True))
ex_rows = list(wb["实验数据详表_Experiments"].iter_rows(values_only=True))
ov_data, ex_data = ov_rows[2:], ex_rows[2:]

EXP_BY_GROUP = {}
for r in ex_data:
    EXP_BY_GROUP[(r[0], r[2])] = {
        "topic": r[3] or "",
        "fixed": re.sub(r"\s+", " ", str(r[5] or "")),
        "gradient": re.sub(r"\s+", " ", str(r[6] or "")),
        "results": str(r[7] or ""),
        "source": re.sub(r"\s+", " ", str(r[11] or "")),
        "est_read": "[估读]" in str(r[7] or ""),
    }

OV_BY_ID = {r[0]: {"year": int(str(r[2])), "journal": str(r[3]),
                   "citation": str(r[4])} for r in ov_data}
PAPER_BY_ID = {p[0]: p for p in PAPERS}

# 完整性统计（图 2.1a 用）
STATS = {
    "n_papers": len(ov_data),
    "n_journals": len({str(r[3]) for r in ov_data}),
    "year_min": min(int(str(r[2])) for r in ov_data),
    "year_max": max(int(str(r[2])) for r in ov_data),
    "n_exp_groups": len(ex_data),
    "ov_cells": len(ov_data) * 16,
    "ov_empty": sum(1 for r in ov_data for c in r[:16]
                    if c is None or not str(c).strip()),
    "ex_cells": len(ex_data) * 12,
    "ex_empty": sum(1 for r in ex_data for c in r[:12]
                    if c is None or not str(c).strip()),
    "src_any": sum(1 for r in ex_data if str(r[11] or "").strip()),
    "src_fig": sum(1 for r in ex_data if "Fig" in str(r[11] or "")),
    "src_table": sum(1 for r in ex_data if "Table" in str(r[11] or "")),
    "src_page": sum(1 for r in ex_data
                    if ("pp." in str(r[11] or "") or " p." in str(r[11] or ""))),
    "est_groups": sum(1 for r in ex_data if "[估读]" in str(r[7] or "")),
    "audit_papers": sum(1 for r in ov_data if str(r[15] or "").strip()),
    "si_missing": sum(1 for r in ov_data
                      if any(k in str(r[15] or "") for k in ("未附", "未包含在主 PDF"))),
    "n_pdf": 38,
    "n_md": 35,
}

# ----------------------------------------------------------------------------
# 4. 生成绘图数据总表
# ----------------------------------------------------------------------------
CSV_FIELDS = ["panel", "param", "unit", "paper_id", "year", "journal",
              "exp_group_id", "mode_class", "benchmark_subset", "scenario",
              "target_system", "conc_level", "baseline_conc", "levels",
              "n_levels", "control_levels", "vmin", "vmax", "conversion",
              "results_est_read", "fixed_conditions", "source", "note"]


def paper_fields(pid):
    p = PAPER_BY_ID[pid]
    return {"paper_id": pid, "year": p[1], "journal": OV_BY_ID[pid]["journal"],
            "mode_class": p[2], "benchmark_subset": "是" if p[7] else "否",
            "scenario": p[3], "target_system": p[4], "conc_level": p[5],
            "baseline_conc": p[6]}


rows = []
# 2.1a 流程计数
for k, v in STATS.items():
    rows.append({"panel": "fig2_1a_flow", "param": k, "unit": "计数",
                 "levels": str(v), "note": "流程节点统计量"})
# 2.1b 年份 × 目标体系
for p in PAPERS:
    rows.append({**paper_fields(p[0]), "panel": "fig2_1b_year",
                 "param": "year", "unit": "年", "levels": str(p[1]),
                 "note": p[8]})
# 2.1c 运行模式
for p in PAPERS:
    rows.append({**paper_fields(p[0]), "panel": "fig2_1c_mode",
                 "param": "mode_class", "unit": "类", "levels": p[2],
                 "note": p[8]})
# 2.1d 场景 × 浓度档
for p in PAPERS:
    rows.append({**paper_fields(p[0]), "panel": "fig2_1d_scenario",
                 "param": "scenario", "unit": "类", "levels": p[3],
                 "note": p[8]})
# 2.5 频次与区间
for key, pid, gid, levels, ctrl, conv, note in RANGES:
    meta = PARAM_META[key]
    info = EXP_BY_GROUP[(pid, gid)]
    rows.append({
        **paper_fields(pid),
        "panel": f"fig2_5_range_{key}",
        "param": meta[0], "unit": meta[1], "exp_group_id": gid,
        "levels": ";".join(f"{v:g}" for v in levels),
        "n_levels": len(levels),
        "control_levels": ";".join(f"{v:g}" for v in ctrl),
        "vmin": f"{min(levels):g}", "vmax": f"{max(levels):g}",
        "conversion": conv,
        "results_est_read": "是" if info["est_read"] else "否",
        "fixed_conditions": info["fixed"][:400],
        "source": info["source"],
        "note": note,
    })
freq = {}
for key, pid, *_ in RANGES:
    freq.setdefault(key, {"all": set(), "bm": set()})
    freq[key]["all"].add(pid)
    if PAPER_BY_ID[pid][7]:
        freq[key]["bm"].add(pid)
for key in PARAM_ORDER:
    rows.append({"panel": "fig2_5a_freq", "param": PARAM_META[key][0],
                 "unit": PARAM_META[key][1],
                 "levels": str(len(freq[key]["all"])),
                 "n_levels": len(freq[key]["all"]),
                 "vmin": str(len(freq[key]["bm"])),
                 "note": "vmin 列存放对标子集篇数；levels 列为全库篇数"})

with open(os.path.join(HERE, "fig2_1_2_5_data.csv"), "w", newline="",
          encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=CSV_FIELDS)
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in CSV_FIELDS})

# ----------------------------------------------------------------------------
# 5. 图 2.1
# ----------------------------------------------------------------------------
fig = plt.figure(figsize=(7.6, 6.2))
gs = fig.add_gridspec(2, 2, width_ratios=[1.35, 1.0], height_ratios=[1.0, 1.0],
                      hspace=0.45, wspace=0.46)

# --- (a) 流程 ---
ax = fig.add_subplot(gs[0, 0])
ax.set_axis_off()
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
steps = [
    ("① 语料", f"目录 PDF {STATS['n_pdf']} 篇\n（MD 转换 {STATS['n_md']} + 直接解析 PDF "
              f"{STATS['n_pdf'] - STATS['n_md']}）", C_BLUE),
    ("② 提取", f"{STATS['n_papers']} 篇 · {STATS['n_exp_groups']} 组实验\n"
              f"概览表 {STATS['ov_cells']} 字段 / 实验详表 {STATS['ex_cells']} 字段，空值均为 0",
     C_SKY),
    ("③ 来源登记\n与分层核查",
     f"{STATS['src_any']}/{STATS['n_exp_groups']} 组登记章节·图表·页码\n"
     f"人工逐篇复核 25 篇 · 程序结构校验 13 篇", C_GREEN),
    ("④ 局限登记",
     f"{STATS['audit_papers']}/{STATS['n_papers']} 篇有核验备注\n"
     f"{STATS['si_missing']} 篇补充材料未附", C_ORANGE),
    ("⑤ 归并", "运行模式 6 类 · 研究场景 7 类\n浓度 3 档 + unknown", C_PINK),
]
top, bot, h = 0.97, 0.03, 0.165
gap = (top - bot - len(steps) * h) / (len(steps) - 1)
for i, (title, body, col) in enumerate(steps):
    y = top - h - i * (h + gap)
    ax.add_patch(Rectangle((0.02, y), 0.96, h, facecolor="#F7F7F5",
                           edgecolor="#DDDDDD", linewidth=0.6, zorder=1))
    ax.add_patch(Rectangle((0.02, y), 0.018, h, facecolor=col,
                           edgecolor="none", zorder=2))
    ax.text(0.05, y + h / 2, title, fontsize=7.0, fontweight="bold",
            va="center", ha="left", color=C_DARK, zorder=3, linespacing=1.35)
    ax.text(0.285, y + h / 2, body, fontsize=6.3, va="center", ha="left",
            color="#455A64", zorder=3, linespacing=1.4)
    if i < len(steps) - 1:
        ax.add_patch(FancyArrowPatch((0.5, y - 0.002), (0.5, y - gap + 0.002),
                                     arrowstyle="-|>", mutation_scale=7,
                                     linewidth=0.7, color="#90A4AE", zorder=3))
ax.set_title("(a) 语料获取、提取与分层核查流程（论文级计数）", loc="left", pad=4)

# --- (b) 年份 × 目标体系 ---
ax = fig.add_subplot(gs[0, 1])
years = list(range(STATS["year_min"], STATS["year_max"] + 1))
targets = ["氨氮单一", "氨氮+磷", "氨氮+磷+有机酸", "非氨氮体系"]
tcol = {"氨氮单一": C_BLUE, "氨氮+磷": C_GREEN,
        "氨氮+磷+有机酸": C_ORANGE, "非氨氮体系": C_GREY}
bottom = np.zeros(len(years))
for t in targets:
    vals = np.array([sum(1 for p in PAPERS if p[1] == y and p[4] == t)
                     for y in years], dtype=float)
    ax.bar(years, vals, bottom=bottom, color=tcol[t], label=t,
           edgecolor="white", linewidth=0.5, width=0.72)
    bottom += vals
for x, v in zip(years, bottom):
    ax.text(x, v + 0.12, f"{int(v)}", ha="center", va="bottom", fontsize=7,
            color="#455A64")
ax.set_xticks(years)
ax.set_xticklabels([str(y)[2:] for y in years])
ax.set_xlabel("发表年份（20xx）")
ax.set_ylabel("文献篇数")
ax.set_ylim(0, max(bottom) + 1.6)
ax.legend(loc="upper left", ncol=1, handlelength=1.1, borderaxespad=0.2)
ax.set_title("(b) 年份分布与目标污染物体系（n = 38）", loc="left", pad=4)

# --- (c) 运行模式 ---
ax = fig.add_subplot(gs[1, 0])
mode_order = [SCC, ICC, MIX, SC, NA_MODE, CONFLICT]
mcol = {SCC: C_BLUE, ICC: C_SKY, MIX: C_GREEN, SC: C_ORANGE,
        NA_MODE: C_GREY, CONFLICT: C_VERM}
mvals = [sum(1 for p in PAPERS if p[2] == m) for m in mode_order]
ypos = np.arange(len(mode_order))
ax.barh(ypos, mvals, color=[mcol[m] for m in mode_order], height=0.6,
        edgecolor="white", linewidth=0.5)
for y, v in zip(ypos, mvals):
    ax.text(v + 0.25, y, f"{v}", va="center", fontsize=7.5, color="#455A64")
ax.set_yticks(ypos)
ax.set_yticklabels(mode_order)
ax.invert_yaxis()
ax.set_xlabel("文献篇数")
ax.set_xlim(0, max(mvals) + 3.0)
ax.set_title("(c) 流动电极循环构型（人工归并，每篇只计一次）", loc="left", pad=4)
ax.text(0.98, 0.10,
        "标签不一致：P12/P17 物理连接同 P13/P38 却标 SC；\n"
        "P30 将 SCC 展开为 synchronized current control；\n"
        "P20 摘要称 SCC 而 2.3 节与 Table 1 称 ICC",
        transform=ax.transAxes, ha="right", va="bottom", fontsize=6.0,
        color="#616161", linespacing=1.3)

# --- (d) 场景 × 浓度档 ---
ax = fig.add_subplot(gs[1, 1])
scen_order = ["市政污水及二级出水", "工业高浓度废水", "食品加工二级出水",
              "畜禽与农业废水", "污泥与餐厨厌氧发酵液",
              "模拟含氨废水（材料与机理）", "非氨氮或无氨氮数据"]
levels = ["低", "中", "高", "unknown", "不适用"]
lcol = {"低": C_BLUE, "中": C_ORANGE, "高": C_VERM,
        "unknown": "#90A4AE", "不适用": C_GREY}
left = np.zeros(len(scen_order))
for lv in levels:
    vals = np.array([sum(1 for p in PAPERS if p[3] == s and p[5] == lv)
                     for s in scen_order], dtype=float)
    lab = {"低": "低 ≤100", "中": "中 100–500", "高": "高 >500",
           "unknown": "unknown（原文口径存疑）", "不适用": "不适用"}[lv]
    ax.barh(np.arange(len(scen_order)), vals, left=left, color=lcol[lv],
            label=lab, height=0.62, edgecolor="white", linewidth=0.5)
    left += vals
for y, v in zip(np.arange(len(scen_order)), left):
    ax.text(v + 0.15, y, f"{int(v)}", va="center", fontsize=7.5, color="#455A64")
ax.set_yticks(np.arange(len(scen_order)))
ax.set_yticklabels([s.replace("（材料与机理）", "\n（材料与机理）")
                    for s in scen_order], fontsize=6.8)
ax.invert_yaxis()
ax.set_xlabel("文献篇数\n单位 mg N/L；原文基准口径存疑的不做换算，标 unknown", fontsize=7.4)
ax.set_xlim(0, max(left) * 1.50)
ax.legend(loc="lower right", ncol=1, handlelength=1.0, borderaxespad=0.3,
          fontsize=6.4, labelspacing=0.35)
ax.set_title("(d) 研究场景 × 基准进水氨氮浓度档", loc="left", pad=4)

fig.savefig(os.path.join(HERE, "fig2_1.png"))
fig.savefig(os.path.join(HERE, "fig2_1.pdf"))
plt.close(fig)

# ----------------------------------------------------------------------------
# 6. 图 2.5
# ----------------------------------------------------------------------------
fig = plt.figure(figsize=(7.2, 9.4))
gs = fig.add_gridspec(4, 3, height_ratios=[0.95, 1, 1, 1],
                      hspace=0.52, wspace=0.34)

# --- (a) 考察频次 ---
ax = fig.add_subplot(gs[0, :])
labels = [PARAM_META[k][0] for k in PARAM_ORDER]
n_all = [len(freq[k]["all"]) for k in PARAM_ORDER]
n_bm = [len(freq[k]["bm"]) for k in PARAM_ORDER]
x = np.arange(len(PARAM_ORDER))
ax.bar(x - 0.19, n_all, 0.36, color=C_GREY, label="全库（38 篇）",
       edgecolor="white", linewidth=0.5)
ax.bar(x + 0.19, n_bm, 0.36, color=C_BLUE, label="低浓度 SCC 对标子集（9 篇）",
       edgecolor="white", linewidth=0.5)
for xi, a, b in zip(x, n_all, n_bm):
    ax.text(xi - 0.19, a + 0.15, f"{a}", ha="center", fontsize=7, color="#455A64")
    ax.text(xi + 0.19, b + 0.15, f"{b}", ha="center", fontsize=7, color=C_BLUE)
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=7.4, rotation=20, ha="right")
ax.set_ylabel("考察该参数的文献篇数")
ax.set_ylim(0, max(n_all) + 2.0)
ax.legend(loc="upper right", ncol=2, handlelength=1.1)
ax.set_title("(a) 论文级单因素考察频次（同一实验组内 ≥3 个设计水平才计）",
             loc="left", pad=4)

# --- (b–j) 逐篇梯度区间 ---
panel_letters = "bcdefghij"
for idx, key in enumerate(PARAM_ORDER):
    r, c = divmod(idx, 3)
    ax = fig.add_subplot(gs[r + 1, c])
    name, unit, logx, mine = PARAM_META[key]
    items = [(pid, lv, ct) for (k, pid, _g, lv, ct, _cv, _n) in RANGES if k == key]
    items.sort(key=lambda t: (PAPER_BY_ID[t[0]][1], t[0]))
    ypos = np.arange(len(items))
    for y, (pid, lv, ct) in zip(ypos, items):
        bm = PAPER_BY_ID[pid][7]
        col = C_BLUE if bm else C_GREY
        ax.plot([min(lv), max(lv)], [y, y], color=col, linewidth=1.6,
                solid_capstyle="butt", zorder=2)
        ax.plot(lv, [y] * len(lv), linestyle="none", marker="|", markersize=7,
                markeredgewidth=1.1, color=col, zorder=3)
        if ct:
            ax.plot(ct, [y] * len(ct), linestyle="none", marker="o",
                    markersize=3.6, markerfacecolor="white",
                    markeredgecolor=col, markeredgewidth=1.0, zorder=3)
    ax.set_yticks(ypos)
    ax.set_yticklabels([f"{pid} ({PAPER_BY_ID[pid][1] % 100:02d})"
                        for pid, _l, _c in items], fontsize=6.8)
    ax.invert_yaxis()
    ax.set_ylim(len(items) - 0.4, -0.9)
    if logx:
        ax.set_xscale("log")
    ax.set_xlabel(f"{name} / {unit}" if unit != "—" else name, fontsize=7.6)
    ax.tick_params(axis="x", labelsize=7)
    if mine is not None:
        ax.axvline(mine, color=C_VERM, linestyle="--", linewidth=0.9, zorder=1)
        ax.annotate("本文候选起点", xy=(mine, 0.0), xycoords=("data", "axes fraction"),
                    xytext=(2, 2), textcoords="offset points",
                    color=C_VERM, fontsize=6.0, ha="left", va="bottom",
                    rotation=90)
    n_bm_k = len(freq[key]["bm"])
    note = "" if n_bm_k >= 2 else f"（对标子集仅 {n_bm_k} 篇）"
    ax.set_title(f"({panel_letters[idx]}) {name}{note}", loc="left", pad=3,
                 fontsize=8.8)

fig.text(0.5, 0.005,
         "实心竖线 = 该篇各设计水平（取自实验详表“完整参数梯度”字段）；"
         "空心圆 = 0 V / 0 wt.% 对照水平（不计入区间端点）；"
         "蓝色 = 低浓度 SCC 对标子集，灰色 = 全库其余文献；"
         "红色虚线 = 本文候选起点（取自实验设计建议，非文献值，也不是优化结果）。"
         "各篇固定条件不同，区间不可跨文献直接比较。",
         ha="center", va="bottom", fontsize=6.6, color="#616161", linespacing=1.4)

fig.savefig(os.path.join(HERE, "fig2_5.png"))
fig.savefig(os.path.join(HERE, "fig2_5.pdf"))
plt.close(fig)

# ----------------------------------------------------------------------------
# 7. 控制台核对
# ----------------------------------------------------------------------------
print("STATS:", STATS)
print("mode counts:", {m: sum(1 for p in PAPERS if p[2] == m) for m in mode_order})
print("scenario counts:", {s: sum(1 for p in PAPERS if p[3] == s) for s in scen_order})
print("target counts:", {t: sum(1 for p in PAPERS if p[4] == t) for t in targets})
print("conc counts:", {lv: sum(1 for p in PAPERS if p[5] == lv) for lv in levels})
print("benchmark:", [p[0] for p in PAPERS if p[7]], len([p for p in PAPERS if p[7]]))
print("freq all:", {PARAM_META[k][0]: len(freq[k]["all"]) for k in PARAM_ORDER})
print("freq bm:", {PARAM_META[k][0]: len(freq[k]["bm"]) for k in PARAM_ORDER})
print("papers with >=1 gradient:", len({r[1] for r in RANGES}))
missing = sorted(set(p[0] for p in PAPERS) - {r[1] for r in RANGES})
print("papers without qualifying gradient:", missing)
print("rows written:", len(rows))
