#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成论文图2.2 / 图2.3 / 图2.4（初稿）
数据：同目录 fig2_2_2_3_2_4_data.csv（由 Excel 实验数据详表逐条转录，value_status 标注 exact/estimated/converted）
输出：fig2_2.png/pdf, fig2_3.png/pdf, fig2_4.png/pdf
样式：Okabe-Ito 色盲安全色板；实心圆=正文精确值，空心圆=图估读值，菱形=单位换算值。
"""
import os
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "fig2_2_2_3_2_4_data.csv")

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Songti SC", "Hiragino Sans GB", "Arial Unicode MS", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "font.size": 8.5, "axes.titlesize": 9, "axes.labelsize": 8.5,
    "legend.fontsize": 6.5, "legend.frameon": False,
    "figure.dpi": 300, "savefig.dpi": 300, "savefig.bbox": "tight",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.18, "grid.linestyle": "-",
    "lines.linewidth": 1.3, "lines.markersize": 4.2,
    "xtick.labelsize": 7.2, "ytick.labelsize": 7.2,
})

C = {"orange": "#E69F00", "sky": "#56B4E9", "green": "#009E73", "yellow": "#F0E442",
     "blue": "#0072B2", "vermilion": "#D55E00", "pink": "#CC79A7", "grey": "#8C8C8C"}
PALETTE = [C["blue"], C["vermilion"], C["green"], C["orange"], C["pink"],
           C["sky"], C["grey"], "#6A3D9A", "#B15928"]

STATUS_HANDLES = [
    Line2D([], [], marker="o", ls="none", mfc="#444", mec="white", label="正文精确值"),
    Line2D([], [], marker="o", ls="none", mfc="white", mec="#444", mew=1.2, label="图估读值"),
    Line2D([], [], marker="D", ls="none", mfc="#444", mec="white", label="单位换算值"),
]
NOTE_STYLE = dict(fontsize=6.2, color="#A03030", linespacing=1.35)


def load():
    with open(CSV, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["_factor_raw"] = r["factor_value"]
        for k in ("factor_value", "response_value", "conc_mgN_per_L", "time_min"):
            try:
                r[k] = float(r[k])
            except (TypeError, ValueError):
                r[k] = None
    return rows


ROWS = load()
BY_PANEL = {}
for r in ROWS:
    BY_PANEL.setdefault(r["panel"], []).append(r)


def plot_point(ax, x, y, status, color, **kw):
    if status == "estimated":
        ax.plot(x, y, marker="o", mfc="white", mec=color, mew=1.2, ls="none", **kw)
    elif status == "converted":
        ax.plot(x, y, marker="D", mfc=color, mec="white", mew=0.5, ls="none", **kw)
    else:
        ax.plot(x, y, marker="o", mfc=color, mec="white", mew=0.5, ls="none", **kw)


def series_ax(ax, rows, xkey, ykey, logx=False, logy=False, legend=True, legend_kw=None):
    """按 series 分组；≥3 点实线连接，2 点虚线连接，单点不连线"""
    groups = {}
    for r in rows:
        groups.setdefault(r["series"], []).append(r)
    for i, (sname, rs) in enumerate(sorted(groups.items())):
        color = PALETTE[i % len(PALETTE)]
        rs = sorted([r for r in rs if r[xkey] is not None and r[ykey] is not None],
                    key=lambda r: r[xkey])
        if not rs:
            continue
        xs = [r[xkey] for r in rs]
        ys = [r[ykey] for r in rs]
        if len(rs) >= 3:
            ax.plot(xs, ys, color=color, lw=1.2, zorder=2, alpha=0.9)
        elif len(rs) == 2:
            ax.plot(xs, ys, color=color, lw=1.0, ls=":", zorder=2, alpha=0.85)
        for r in rs:
            plot_point(ax, r[xkey], r[ykey], r["value_status"], color, zorder=3)
        if legend:
            ax.plot([], [], color=color, marker="o", ms=3.8, label=f"{sname}（n={len(rs)}）")
    if logx:
        ax.set_xscale("log")
    if logy:
        ax.set_yscale("log")
    if legend and legend_kw:
        ax.legend(**legend_kw)


def finish(fig, fname, suptitle, note):
    fig.suptitle(suptitle, fontsize=9.5, y=0.995)
    fig.text(0.005, -0.045, note, fontsize=6.3, color="#444", va="top", linespacing=1.4)
    fig.legend(handles=STATUS_HANDLES, loc="lower center", bbox_to_anchor=(0.5, -0.035),
               ncol=3, fontsize=7, handletextpad=0.4, columnspacing=1.6)
    fig.tight_layout(rect=[0, 0.01, 1, 0.985])
    fig.savefig(os.path.join(HERE, fname + ".png"))
    fig.savefig(os.path.join(HERE, fname + ".pdf"))
    plt.close(fig)


# ============================================================
# 图2.2
# ============================================================
def fig22():
    fig, axes = plt.subplots(2, 3, figsize=(8.0, 5.6))

    ax = axes[0, 0]
    series_ax(ax, BY_PANEL["2.2a"], "conc_mgN_per_L", "response_value", logx=True,
              legend_kw=dict(loc="lower right", fontsize=5.8, labelspacing=0.15))
    ax.set_xlabel("进水初始氨氮浓度（mg N/L，对数轴）")
    ax.set_ylabel("氨氮去除率（%）")
    ax.set_title("(a) 浓度—去除率（可换算为 mg N/L）", loc="left")
    ax.set_ylim(0, 108)

    ax = axes[0, 1]
    series_ax(ax, BY_PANEL["2.2b"], "factor_value", "response_value", legend=False)
    ax.set_xlabel("初始浓度（mg/L，原文基准标注冲突）")
    ax.set_ylabel("氨氮去除率（%）")
    ax.set_title("(b) P38 浓度—去除率（330 min）", loc="left")
    ax.set_ylim(0, 108)
    ax.set_xticks([100, 500, 1000])
    ax.text(0.04, 0.05, "基准冲突：详表写 NH4+-N，\n概览表写 NH4Cl，未裁定；\n故不并入 (a) 的 mg N/L 轴",
            transform=ax.transAxes, **NOTE_STYLE)

    ax = axes[0, 2]
    series_ax(ax, BY_PANEL["2.2c"], "conc_mgN_per_L", "response_value", logx=True, legend=False)
    ax.set_xlabel("进水初始氨氮浓度（mg N/L，由 (NH4)2SO4 换算）")
    ax.set_ylabel("ASRR（μmol/(cm²·min)）")
    ax.set_title("(c) P12 浓度—速率（唯一同单位完整系列）", loc="left")
    ax.text(0.04, 0.80, "原文未报告运行时间；\n速率单位与其他文献不可比",
            transform=ax.transAxes, **NOTE_STYLE)

    ax = axes[1, 0]
    series_ax(ax, BY_PANEL["2.2d"], "conc_mgN_per_L", "response_value", logx=True, logy=True,
              legend_kw=dict(loc="upper left", fontsize=5.8, labelspacing=0.15))
    ax.set_xlabel("进水初始氨氮浓度（mg N/L，对数轴）")
    ax.set_ylabel("吸附容量（mg/g，对数轴）")
    ax.set_title("(d) 浓度—吸附容量", loc="left")
    ax.text(0.30, 0.03, "P07 容量基准为 mg NH4Cl/g；\nP19 原文未注明被吸附物基准",
            transform=ax.transAxes, **NOTE_STYLE)
    ax.set_xticks([10, 20, 50, 100])
    ax.set_xticklabels(["10", "20", "50", "100"])
    ax.minorticks_off()

    ax = axes[1, 1]
    for i, r in enumerate(sorted(BY_PANEL["2.2e"], key=lambda r: r["conc_mgN_per_L"])):
        color = PALETTE[i % len(PALETTE)]
        plot_point(ax, r["conc_mgN_per_L"], r["response_value"], r["value_status"], color, zorder=3)
        dy = [6, 8, 2, 10, -6][i % 5]
        ax.annotate(f"{r['paper_id']} ({int(r['time_min'])} min)",
                    (r["conc_mgN_per_L"], r["response_value"]),
                    textcoords="offset points", xytext=(6, dy), fontsize=5.6, color=color)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_ylim(1.1e2, 4.5e4)
    ax.set_xlabel("进水氨氮浓度（mg N/L，对数轴）")
    ax.set_ylabel("浓缩液氨氮浓度（mg N/L，对数轴）")
    ax.set_title("(e) 浓度—浓缩液浓度（散点，不连线）", loc="left")

    ax = axes[1, 2]
    for i, r in enumerate(sorted(BY_PANEL["2.2f"], key=lambda r: r["conc_mgN_per_L"])):
        color = PALETTE[i % len(PALETTE)]
        plot_point(ax, r["conc_mgN_per_L"], r["response_value"], r["value_status"], color, zorder=3)
        ax.annotate(r["paper_id"], (r["conc_mgN_per_L"], r["response_value"]),
                    textcoords="offset points", xytext=(5, 2), fontsize=5.8, color=color)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("进水氨氮浓度（mg N/L，对数轴）")
    ax.set_ylabel("浓缩倍数（浓缩液/进水，对数轴）")
    ax.set_title("(f) 浓度—浓缩倍数（散点，不连线）", loc="left")
    ax.text(0.04, 0.80, "P11 为 mM→mg N/L 换算；\n各点运行时间 12 min 至 50 h 不等",
            transform=ax.transAxes, **NOTE_STYLE)

    finish(fig, "fig2_2",
           "图2.2 进水浓度与去除率 / 速率 / 富集的关系",
           "各子图坐标轴与基准相互独立，不可跨子图读数；跨文献仅作散点，不连线、不作同工况因果结论。\n"
           "SCC=短路闭环混合循环，ICC=独立闭环循环，SC=单循环；逐条条件、文献编号、图表页码与估读标记见 CSV。")

# ============================================================
# 图2.3
# ============================================================
def fig23():
    fig, axes = plt.subplots(2, 2, figsize=(7.8, 5.8))

    ax = axes[0, 0]
    rs = BY_PANEL["2.3a"]
    papers = sorted({r["paper_id"] for r in rs})
    for i, pid in enumerate(papers):
        color = PALETTE[i % len(PALETTE)]
        for r in [x for x in rs if x["paper_id"] == pid]:
            plot_point(ax, r["conc_mgN_per_L"], r["response_value"], r["value_status"], color, zorder=3)
        ax.plot([], [], color=color, marker="o", ms=3.8, ls="none", label=pid)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("进水氨氮浓度（mg N/L，对数轴）")
    ax.set_ylabel("单位能耗（kWh/kg-N，对数轴）")
    ax.set_title("(a) 浓度—能耗（kWh/kg-N，散点，不回归）", loc="left")
    ax.legend(ncol=5, fontsize=6, loc="lower left", labelspacing=0.2, columnspacing=0.7,
              handletextpad=0.3)
    ax.text(0.46, 0.16, "仅基准同为 kWh/kg-N 的记录入图；\n运行时间与模式差异见 CSV",
            transform=ax.transAxes, **NOTE_STYLE)

    ax = axes[0, 1]
    series_ax(ax, BY_PANEL["2.3b"], "factor_value", "response_value", logy=True,
              legend_kw=dict(fontsize=5.5, loc="lower left", labelspacing=0.12, ncol=1))
    ax.set_xlabel("氨氮去除率 / 回收率（%）")
    ax.set_ylabel("单位能耗（kWh/kg-N，对数轴）")
    ax.set_title("(b) 去除率/回收率—能耗（仅文献内同系列连线）", loc="left")
    ax.set_xlim(0, 108)
    ax.text(0.60, 0.93, "P10 的 0 V 对照（去除率≈14%，\n能耗 0 kWh/kg-N）无法在对数轴显示，\n已记入 CSV 但未绘出",
            transform=ax.transAxes, **NOTE_STYLE)

    ax = axes[1, 0]
    series_ax(ax, BY_PANEL["2.3c"], "conc_mgN_per_L", "response_value", logx=True, legend=False)
    ax.set_xlabel("进水初始氨氮浓度（mg N/L，由 (NH4)2SO4 换算）")
    ax.set_ylabel("ENRS（μmol/J）")
    ax.set_title("(c) P12 浓度—ENRS", loc="left")
    ax.text(0.44, 0.06, "ENRS 与 kWh/kg-N 不可互相换算，\n故单列面板",
            transform=ax.transAxes, **NOTE_STYLE)

    ax = axes[1, 1]
    rs = sorted(BY_PANEL["2.3d"], key=lambda r: (r["paper_id"], r["response_value"]))
    pids = sorted({r["paper_id"] for r in rs})
    labels, vals, cols, sts = [], [], [], []
    for r in rs:
        c = r["conc_mgN_per_L"] if r["conc_mgN_per_L"] else r["factor_value"]
        labels.append(f"{r['paper_id']} {r['material'][:18]} | {c:g} mg/L\n{r['response_unit']}")
        vals.append(r["response_value"])
        cols.append(PALETTE[pids.index(r["paper_id"]) % len(PALETTE)])
        sts.append(r["value_status"])
    y = np.arange(len(rs))
    ax.barh(y, vals, color=cols, alpha=0.85, height=0.6)
    for i, (v, s) in enumerate(zip(vals, sts)):
        ax.text(v * 1.04, i, f"{v:g}" + ("（估读）" if s == "estimated" else ""),
                va="center", fontsize=5.8)
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=5.4)
    ax.invert_yaxis()
    ax.set_xscale("log")
    ax.set_xlim(min(vals) * 0.7, max(vals) * 3.2)
    ax.set_xlabel("单位能耗（kWh/kg，对数轴）")
    ax.set_title("(d) 基准未明 / 其他基准的能耗记录（各行不可互比）", loc="left")

    finish(fig, "fig2_3",
           "图2.3 浓度—能耗与去除率—能耗（按能耗基准分面板）",
           "能耗基准不可比：kWh/kg-N、kWh/kg-NH4+、kWh/kg（基准未明）、μmol/J 分属不同面板，未作跨基准换算或回归。\n"
           "P18 Fig.6d 绝对能耗刻度稀疏、需外推，除摘要明确的 0.98 kWh/kg-N 外不录；P23 AEC 的 kg 基准原文未注明，不进 (a)(b)。")

# ============================================================
# 图2.4
# ============================================================
def dumbbell(ax, rows, logx=False):
    """改性前/后哑铃图：仅在同一文献、同一响应、同一单位、同一固定条件下配对"""
    groups = {}
    for r in rows:
        key = (r["paper_id"], r["response"], r["response_unit"], r["conditions"])
        groups.setdefault(key, {})[r["_factor_raw"]] = r
    pairs = sorted([(k, v) for k, v in groups.items() if "改性前" in v and "改性后" in v],
                   key=lambda kv: kv[0][0])
    for i, (key, d) in enumerate(pairs):
        color = PALETTE[i % len(PALETTE)]
        b, m = d["改性前"], d["改性后"]
        v0, v1 = b["response_value"], m["response_value"]
        ax.plot([v0, v1], [i, i], color=color, lw=1.6, zorder=2, alpha=0.85)
        plot_point(ax, v0, i, b["value_status"], color, zorder=3)
        plot_point(ax, v1, i, m["value_status"], color, zorder=3)
        lo, hi = (v0, v1) if v0 < v1 else (v1, v0)
        ax.annotate("", xy=(hi, i), xytext=(lo, i),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.0,
                                    shrinkA=5, shrinkB=5, alpha=0.9))
        ax.text(hi, i - 0.28, f"{v0:g}→{v1:g}", fontsize=5.6, color=color,
                ha="center", va="bottom")
    ax.set_yticks(range(len(pairs)))
    ax.set_yticklabels([f"{k[0]}  {k[1]}\n[{k[2]}]" for k, _ in pairs], fontsize=5.8)
    ax.set_ylim(len(pairs) - 0.4, -0.6)
    if logx:
        ax.set_xscale("log")


def fig24():
    fig, axes = plt.subplots(2, 2, figsize=(8.0, 6.0))

    ax = axes[0, 0]
    dumbbell(ax, BY_PANEL["2.4a"])
    ax.set_xlabel("氨氮去除率 / 回收率（%）")
    ax.set_title("(a) 改性前后去除率（同文献同工况配对）", loc="left")

    ax = axes[0, 1]
    dumbbell(ax, BY_PANEL["2.4b"], logx=True)
    ax.set_xlabel("单位能耗（kWh/kg，对数轴；各行基准不同，不可互比）")
    ax.set_title("(b) 改性前后能耗（同文献同工况配对）", loc="left")

    for ax, panel, title, xlabel, note in [
        (axes[1, 0], "2.4c", "(c) P36 不同浓度下材料响应（二元 N+P，180 min）",
         "进水 NH4+-N 浓度（mg N/L）",
         "配方×浓度交互作用极显著\nF5,24 = 51581.00, p < 0.001"),
        (axes[1, 1], "2.4d", "(d) P36 单溶质对照（Fig. S4）",
         "进水 NH4+-N 浓度（mg N/L）",
         "单溶质体系均高于二元体系，\n反转规律一致"),
    ]:
        groups = {}
        for r in BY_PANEL[panel]:
            groups.setdefault(r["material"], []).append(r)
        for i, (mat, rs) in enumerate(sorted(groups.items())):
            color = PALETTE[i % len(PALETTE)]
            rs = sorted(rs, key=lambda r: r["factor_value"])
            ax.plot([r["factor_value"] for r in rs], [r["response_value"] for r in rs],
                    color=color, lw=1.2, zorder=2)
            for r in rs:
                plot_point(ax, r["factor_value"], r["response_value"], r["value_status"], color, zorder=3)
            ax.plot([], [], color=color, marker="o", ms=3.8, label=mat)
        ax.set_xscale("log")
        ax.set_xticks([50, 500]); ax.set_xticklabels(["50", "500"])
        ax.set_xlim(40, 620)
        ax.set_xlabel(xlabel)
        ax.set_ylabel("RE(N)（%）")
        ax.set_title(title, loc="left")
        ax.legend(fontsize=6, loc="upper right", labelspacing=0.2)
        ax.text(0.04, 0.05, note, transform=ax.transAxes, fontsize=6.2, color="#444")

    finish(fig, "fig2_4",
           "图2.4 改性前后同文献同工况配对比较与不同浓度下材料响应",
           "配对仅限同一文献、同一响应、同一固定条件；不跨论文配对，不作跨论文因果结论。箭头方向恒指向数值较大一侧，不表示优劣。\n"
           "负结果保留：P04 Ni-CB 的回收率（58.0%）与能耗（1.96 kWh/kg-N）相对 CB（60.0%、2.0 kWh/kg-N）无显著改善。")

if __name__ == "__main__":
    fig22()
    fig23()
    fig24()
    print("done ->", HERE)
