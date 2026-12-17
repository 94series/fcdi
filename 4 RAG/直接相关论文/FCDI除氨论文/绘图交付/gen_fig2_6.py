#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""图2.6：FCDI运行参数对氨氮去除率的影响。数据内嵌，生成CSV、PNG与PDF。"""
from pathlib import Path
import csv
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

OUT = Path(__file__).resolve().parent
COLUMNS = ["figure_id", "panel", "paper_id", "series_id", "material", "factor",
           "factor_value", "factor_unit", "response", "response_value", "response_unit",
           "time_min", "mode", "fixed_conditions", "source_fig_page", "value_status", "notes"]

# P23进水浓度：正文写“500 mg/L of NH4+”（溶质与氮/离子基准均未写明），Table 4写“3.78 mM”。
# 两者口径不同且不可互相换算，故并列登记、不作换算，也不用于任何统一浓度轴。
P23_CONC = "50 mL、500 mg/L（原文溶质/氮基准不明，另有3.78 mM表述；不用于统一浓度轴）"
P23 = {
    "voltage": f"SCC；{P23_CONC}；2.5 wt.% OP-400@0.5；10 mL/min；初始pH 6；120 min",
    "carbon": f"SCC；{P23_CONC}；1.2 V；10 mL/min；初始pH 6；120 min",
    "flow": f"SCC；{P23_CONC}；2.5 wt.% OP-400@0.5；1.2 V；初始pH 6；120 min",
    "ph": f"SCC；{P23_CONC}；2.5 wt.% OP-400@0.5；1.2 V；10 mL/min；120 min",
}
P16 = {
    "voltage": "SCC；100 mL、10 mM NH4Cl；100 mL电极液含5 wt.% PDMC+1 g石墨粉+20 mM NaCl；5 mL/min；120 min",
    "carbon": "SCC；100 mL、10 mM NH4Cl；100 mL电极液含PDMC+1 g石墨粉+20 mM NaCl；1.2 V；5 mL/min；120 min",
    "flow": "SCC；100 mL、10 mM NH4Cl；5 wt.% PDMC+1 g石墨粉；1.2 V；120 min",
}
P07_PH = "SCC；130 mL、20 mg-N/L NH4Cl；130 mL电极液含5 wt.% AC+1.5 wt.%石墨粉；1.2 V；6.38 mL/min；60 min"
P17 = "SC；25 mL进水含5 mM NH4Cl+20 mM NaCl，10 mL/min；40 mL流动电极含5 wt.%（25% KTO-600+75% AC）+0.5 wt.% CNT，20 mL/min；1.2 V；60 min"

SPECS = {
    "A": [
        ("P23", "P23_voltage", "OP-400@0.5生物炭（P23）", "外加电压", "V", [0.6, 0.8, 1.0, 1.2], [50.6, 57.5, 78.3, 86.5], ["exact"]*4, 120, "SCC", P23["voltage"], "Fig. 12, pp. 11–12", ""),
        ("P16", "P16_voltage", "PDMC（P16）", "外加电压", "V", [0.6, 0.8, 1.0, 1.2], [63.3, 71.5, 72.1, 73.9], ["exact"]*4, 120, "SCC", P16["voltage"], "Fig. 6a–b, pp. 5–7", ""),
    ],
    "B": [
        ("P23", "P23_carbon", "OP-400@0.5生物炭（P23）", "碳负载", "wt.%", [1, 1.5, 2, 2.5], [54, 68, 78, 86.5], ["exact", "estimated", "estimated", "exact"], 120, "SCC", P23["carbon"], "Fig. 14, pp. 12–13", "1.5/2.0 wt.%取P23.vision_raw.md独立视觉估读"),
        ("P16", "P16_carbon", "PDMC（P16）", "碳负载", "wt.%", [3, 5, 7, 9], [69, 73.9, 72, 70.4], ["estimated", "exact", "estimated", "exact"], 120, "SCC", P16["carbon"], "Fig. 6e–f, pp. 6–7；5/9 wt.%取正文", "3/7 wt.%为P16 Excel EXP_05的Fig. 6e–f图估读；5 wt.%（73.9%）与9 wt.%（70.4%）正文结果句明确，保留exact；同系列mixed状态按逐点显示"),
    ],
    "C": [
        ("P23", "P23_flow", "OP-400@0.5生物炭（P23）", "流速", "mL/min", [5, 7.5, 10, 12.5], [54.7, 68.9, 86.5, 69.5], ["exact"]*4, 120, "SCC", P23["flow"], "Fig. 11, pp. 11–12", ""),
        ("P16", "P16_flow", "PDMC（P16）", "流速", "mL/min", [2.5, 5, 7.5, 10, 12.5], [66.3, 73.9, 81.8, 87.3, 79.5], ["exact", "exact", "exact", "exact", "estimated"], 120, "SCC", P16["flow"], "Fig. 6c–d, Table 1, pp. 6–8", "12.5 mL/min为图估读"),
    ],
    "D": [
        ("P23", "P23_ph", "OP-400@0.5生物炭（P23）", "初始pH", "", [5, 6, 7, 8], [75.6, 86.7, 82, 67.7], ["exact"]*4, 120, "SCC", P23["ph"], "Fig. 13, p. 12", ""),
        ("P07", "P07_ph", "AC+石墨粉（P07）", "初始pH", "", list(range(2, 13)), [67.5, 84, 87, 80, 80, 84, 81, 82, 80.5, 78, 55], ["estimated", "estimated", "exact", "estimated", "estimated", "estimated", "estimated", "estimated", "estimated", "estimated", "estimated"], 60, "SCC", P07_PH, "Fig. 4a, p. 6；pH 4取正文", "除pH 4=87.00%外均取P07.vision_raw.md的60 min独立视觉估读"),
    ],
    "E": [
        ("P17", "P17_electrolyte", "KTO-600/AC+CNT（P17）", "流动电极NaCl浓度", "mM", [0, 10, 20, 30], [44, 58, 64.8, 54], ["estimated", "estimated", "exact", "estimated"], 60, "SC", P17, "SI Fig. S1, p. S7；20 mM取正文", "进水本身固定含20 mM NaCl；横轴为额外加入流动电极的NaCl"),
    ],
}

def records():
    for panel, series in SPECS.items():
        for (paper, sid, material, factor, unit, xs, ys, statuses, t, mode,
             fixed, source, note) in series:
            for x, y, status in zip(xs, ys, statuses):
                yield dict(figure_id="fig2_6", panel=panel, paper_id=paper, series_id=sid,
                           material=material, factor=factor, factor_value=x, factor_unit=unit,
                           response="氨氮去除率", response_value=y, response_unit="%", time_min=t,
                           mode=mode, fixed_conditions=fixed, source_fig_page=source,
                           value_status=status, notes=note)

def main():
    rows = list(records())
    with (OUT / "fig2_6_data.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader(); w.writerows(rows)

    plt.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": ["Arial Unicode MS", "PingFang HK", "Heiti TC", "DejaVu Sans"],
        "font.size": 9.2, "axes.labelsize": 10, "axes.titlesize": 11, "axes.titleweight": "bold",
        "legend.fontsize": 8.2, "legend.frameon": False, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.8,
        "grid.color": "#D8DDE3", "grid.alpha": 0.55, "grid.linewidth": 0.65,
        "lines.linewidth": 1.9, "lines.markersize": 5.8, "pdf.fonttype": 42, "ps.fonttype": 42,
        "savefig.dpi": 300, "savefig.bbox": "tight",
    })
    colors = {"P23": "#009E73", "P16": "#0072B2", "P07": "#D55E00", "P17": "#CC79A7"}
    markers = {"P23": "o", "P16": "s", "P07": "^", "P17": "D"}
    titles = {"A": "A  外加电压", "B": "B  碳负载", "C": "C  流速", "D": "D  初始pH", "E": "E  支持电解质"}
    xlabels = {"A": "外加电压（V）", "B": "碳负载（wt.%）", "C": "流速（mL/min）",
               "D": "初始pH", "E": "流动电极NaCl浓度（mM）"}
    fig = plt.figure(figsize=(10.4, 10.0), facecolor="white")
    gs = fig.add_gridspec(3, 2, left=0.075, right=0.98, top=0.91, bottom=0.105, hspace=0.46, wspace=0.25)
    for i, panel in enumerate("ABCDE"):
        ax = fig.add_subplot(gs[i // 2, i % 2])
        for series in SPECS[panel]:
            paper, sid, material, factor, unit, xs, ys, statuses = series[:8]
            color = colors[paper]
            ax.plot(xs, ys, color=color, zorder=2, alpha=0.9)
            exact_x = [x for x, s in zip(xs, statuses) if s == "exact"]
            exact_y = [y for y, s in zip(ys, statuses) if s == "exact"]
            est_x = [x for x, s in zip(xs, statuses) if s == "estimated"]
            est_y = [y for y, s in zip(ys, statuses) if s == "estimated"]
            if exact_x:
                ax.scatter(exact_x, exact_y, marker=markers[paper], s=42, color=color,
                           edgecolor=color, linewidth=1.0, zorder=4, label=material)
            elif est_x:
                ax.scatter([], [], marker=markers[paper], s=42, facecolor="white", edgecolor=color,
                           linewidth=1.5, label=material)
            if est_x:
                ax.scatter(est_x, est_y, marker=markers[paper], s=42, facecolor="white",
                           edgecolor=color, linewidth=1.5, zorder=4)
        ax.set_title(titles[panel], loc="left", pad=8)
        ax.set_xlabel(xlabels[panel]); ax.set_ylabel("氨氮去除率（%）")
        ax.set_ylim(35 if panel == "E" else 40, 95)
        ax.set_yticks(range(40, 100, 10) if panel != "E" else range(40, 100, 10))
        ax.grid(axis="y"); ax.grid(axis="x", visible=False)
        ax.legend(loc="best", handlelength=1.2, borderaxespad=0.2)
        if panel in "BCE": ax.set_xticks(SPECS[panel][0][5])
    axD = fig.axes[3]; axD.set_xticks(range(2, 13, 2))
    # 第六格用于统一图例与跨文献比较提示，避免挤压数据面板。
    ax_note = fig.add_subplot(gs[2, 1]); ax_note.axis("off")
    ax_note.text(0, 0.93, "数据标识与阅读说明", fontsize=11, weight="bold", va="top")
    handles = [Line2D([0], [0], marker="o", color="#4B5563", markerfacecolor="#4B5563", lw=0, markersize=7, label="实心=正文精确值（exact）"),
               Line2D([0], [0], marker="o", color="#4B5563", markerfacecolor="white", markeredgewidth=1.5, lw=0, markersize=7, label="空心=估读（estimated）")]
    ax_note.legend(handles=handles, loc="upper left", bbox_to_anchor=(0, 0.84), labelspacing=1.0)
    ax_note.text(0, 0.49, "• 逐点标注：同一系列可同时含实心与空心点。\n"
                          "• 每条折线仅连接同一文献、同一材料、同一响应。\n"
                          "• 不同文献的进水浓度、材料、装置与时间不同，\n  不据折线高低作跨文献性能排序。\n"
                          "• P23进水浓度原文口径不明（500 mg/L与3.78 mM并存），\n  不用于统一浓度轴。\n"
                          "• P07的pH系列采用新的Fig. 4a视觉估读，\n  仅pH 4采用正文精确值87.00%。",
                 fontsize=9.2, va="top", linespacing=1.65, color="#374151")
    fig.suptitle("图2.6  运行参数对FCDI氨氮去除率的影响（文献数据）", fontsize=15, weight="bold", y=0.975)
    fig.text(0.075, 0.935, "同图比较用于识别参数趋势；实心=正文精确值；空心=估读（同一系列可混合）", fontsize=10, color="#4B5563")
    fig.text(0.075, 0.045, "注：P23与P16运行120 min，P07与P17运行60 min；P17为SC模式，其余为SCC模式。各系列关键固定条件详见fig2_6_notes.md。",
             fontsize=8.6, color="#4B5563")
    fig.savefig(OUT / "fig2_6.png", dpi=300)
    fig.savefig(OUT / "fig2_6.pdf")
    plt.close(fig)
    print(f"Generated {len(rows)} data rows and figure files in {OUT}")

if __name__ == "__main__":
    main()
