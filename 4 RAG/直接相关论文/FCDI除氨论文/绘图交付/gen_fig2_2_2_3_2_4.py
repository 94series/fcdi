#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成论文图2.2 / 图2.3 / 图2.4（第2版：按 #97/#100 修订）

数据：同目录 fig2_2_2_3_2_4_data.csv（由 Excel 实验数据详表逐条转录，
      value_status = exact / estimated / converted，本轮修订未改动任何数值）
输出：fig2_2.png/pdf, fig2_3.png/pdf, fig2_4.png/pdf
样式：Okabe-Ito 色盲安全色板；实心圆=正文精确值，空心圆=图估读值，菱形=单位换算值。

本版相对初稿的修订（只改图面组织，不改数值）：
  图2.2  (a) 每条 series 独立成线并标注其真实运行时间（P07 的 30/60/90 min 三条）；
         (b) P38 浓度基准冲突 → 只作有序水平轴，不进 mg N/L 轴；
         (c) P12 面比去除速率（唯一同单位完整系列）；
         (d) 吸附容量按基准拆为 (d1) mg NH4Cl/g 与 (d2) 基准未注明，绝不共轴；
         (e) 浓度—浓缩倍数；(f) 浓度—浓缩液浓度，颜色编码运行时间。
  图2.3  (a) 仅 kWh/kg-N，按文献着色，文献内连线；
         (b) 只在同一文献、同一响应名内连线，去除率圆点、回收率方点；
         (c) P12 ENRS（μmol/J）单列；
         (d) 全部能耗记录按基准分组的分布（仅作记录，精确匹配单位）；
         (e) 基准未明 / 其他基准的逐条文字清单，不与 kWh/kg-N 同轴。
  图2.4  (a) 只画单位为 % 的氨氮去除率配对；(b) 只画明确 kWh/kg-N 的配对；
         (c) 液相氨回收率 / 氨回收率 η 单独成面板；(d) 其余配对只作记录清单。
         P36 配方×浓度（CSV 面板 2.4c/2.4d）为控制图面密度未绘，数据全留 CSV。
"""
import os
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.colors import LogNorm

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
           C["sky"], "#6A3D9A", "#B15928", C["grey"], "#1B9E77", "#D95F02", "#7570B3"]

STATUS_HANDLES = [
    Line2D([], [], marker="o", ls="none", mfc="#444", mec="white", label="正文精确值"),
    Line2D([], [], marker="o", ls="none", mfc="white", mec="#444", mew=1.2, label="图估读值"),
    Line2D([], [], marker="D", ls="none", mfc="#444", mec="white", label="单位换算值"),
]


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


def plot_point(ax, x, y, status, color, marker=None, **kw):
    if marker == "s":
        ax.plot(x, y, marker="s", mfc=color, mec="white", mew=0.5, ls="none", **kw)
        return
    if status == "estimated":
        ax.plot(x, y, marker="o", mfc="white", mec=color, mew=1.2, ls="none", **kw)
    elif status == "converted":
        ax.plot(x, y, marker="D", mfc=color, mec="white", mew=0.5, ls="none", **kw)
    else:
        ax.plot(x, y, marker="o", mfc=color, mec="white", mew=0.5, ls="none", **kw)


def series_ax(ax, rows, xkey, ykey, logx=False, logy=False):
    """按 series 分组；≥3 点实线，2 点虚线，单点不连线"""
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
    if logx:
        ax.set_xscale("log")
    if logy:
        ax.set_yscale("log")


def finish(fig, fname, suptitle, note, tight=True, top=0.985, left=0.075):
    fig.suptitle(suptitle, fontsize=9.5, y=0.985)
    fig.text(0.005, -0.035, note, fontsize=6.3, color="#444", va="top", linespacing=1.4)
    fig.legend(handles=STATUS_HANDLES, loc="lower center", bbox_to_anchor=(0.5, -0.025),
               ncol=3, fontsize=7, handletextpad=0.4, columnspacing=1.6)
    if tight:
        fig.tight_layout(rect=[0, 0.01, 1, top])
    else:
        fig.subplots_adjust(top=top, bottom=0.11, left=left, right=0.985)
    fig.savefig(os.path.join(HERE, fname + ".png"), dpi=300)
    fig.savefig(os.path.join(HERE, fname + ".pdf"))
    plt.close(fig)


# ============================================================
# 图2.2
# ============================================================
def fig22():
    fig, axes = plt.subplots(2, 3, figsize=(8.6, 5.9))

    # (a) 浓度—去除率：每条 series（文献×时间×材料）各一条曲线，标签写其真实运行时间
    ax = axes[0, 0]
    rows = [r for r in BY_PANEL["2.2a"] if r["time_min"] is not None]
    series_all = {}
    for r in rows:
        series_all.setdefault(r["series"], []).append(r)
    order = sorted(series_all.items(),
                   key=lambda kv: (kv[0].split("-")[0], min(x["time_min"] for x in kv[1])))
    for ci, (sname, srs) in enumerate(order):
        color = PALETTE[ci % len(PALETTE)]
        srs.sort(key=lambda r: r["conc_mgN_per_L"])
        xs = [r["conc_mgN_per_L"] for r in srs]
        ys = [r["response_value"] for r in srs]
        if len(xs) >= 3:
            ax.plot(xs, ys, color=color, lw=1.2, zorder=2, alpha=0.9)
        elif len(xs) == 2:
            ax.plot(xs, ys, color=color, lw=1.0, ls=":", zorder=2, alpha=0.85)
        for r in srs:
            plot_point(ax, r["conc_mgN_per_L"], r["response_value"], r["value_status"], color, zorder=3)
        pid = srs[0]["paper_id"]
        tm = int(srs[0]["time_min"])
        tag = ""
        if pid == "P18":
            tag = " CA" if "CA" in sname else " AC"
        elif pid == "P19":
            tag = " F" if sname.startswith("P19-F") else " T"
        ax.plot([], [], color=color, marker="o", ms=3.2, ls="none", label=f"{pid}{tag} {tm} min")

    ax.set_xscale("log")
    ax.set_xlim(3.5, 320)
    ax.set_xticks([5, 10, 20, 50, 100, 200])
    ax.set_xticklabels(["5", "10", "20", "50", "100", "200"])
    ax.minorticks_off()
    ax.set_ylim(0, 118)
    ax.set_xlabel("进水初始氨氮浓度（mg N/L，对数轴）")
    ax.set_ylabel("氨氮去除率（%）")
    ax.set_title("(a) 浓度—去除率（每条曲线为一个工况）", loc="left", fontsize=8.2, pad=4)
    ax.legend(fontsize=5.2, loc="lower right", labelspacing=0.1, columnspacing=0.4,
              handletextpad=0.2, ncol=2, frameon=True, framealpha=0.92)

    # (b) P38 浓度水平—去除率：基准冲突，只作有序水平轴
    ax = axes[0, 1]
    rs = sorted(BY_PANEL["2.2b"], key=lambda r: float(str(r["_factor_raw"]).split()[0]))
    xs = np.arange(len(rs))
    for i, r in enumerate(rs):
        plot_point(ax, xs[i], r["response_value"], r["value_status"], C["vermilion"], zorder=3)
    ax.plot(xs, [r["response_value"] for r in rs], color=C["vermilion"], lw=1.2, zorder=2)
    ax.set_xticks(xs)
    ax.set_xticklabels(["100", "500", "1000"])
    ax.set_xlim(-0.5, len(rs) - 0.5)
    ax.set_ylim(0, 108)
    ax.set_xlabel("原文浓度水平（mg/L，基准未定；非数值轴）")
    ax.set_ylabel("氨氮去除率（%）")
    ax.set_title("(b) P38 浓度水平—去除率（330 min）", loc="left", fontsize=8.2, pad=4)
    ax.text(0.5, 0.06, "详表写 NH4+-N、概览表写 NH4Cl，二者互斥；\n只按水平序号作图，不进 (a) 的 mg N/L 轴",
            transform=ax.transAxes, ha="center", va="bottom", fontsize=5.8,
            color="#A03030", linespacing=1.3)

    # (c) P12 浓度—面比去除速率
    ax = axes[0, 2]
    series_ax(ax, BY_PANEL["2.2c"], "conc_mgN_per_L", "response_value", logx=True)
    ax.set_xlim(3.5, 520)
    ax.set_xticks([5, 10, 50, 100, 300])
    ax.set_xticklabels(["5", "10", "50", "100", "300"])
    ax.minorticks_off()
    ax.set_xlabel("进水初始氨氮浓度（mg N/L，由 (NH$_4$)$_2$SO$_4$ 换算）")
    ax.set_ylabel("ASRR（μmol/(cm²·min)）")
    ax.set_title("(c) P12 浓度—面比去除速率", loc="left", fontsize=8.2, pad=4)
    ax.text(0.97, 0.06, "原文未报告运行时间", transform=ax.transAxes,
            ha="right", va="bottom", fontsize=5.6, color="#A03030")

    # (d) 吸附容量：按原文基准拆成上下两个子轴，绝不共轴
    spec = axes[1, 0].get_subplotspec()
    axes[1, 0].remove()
    sub = spec.subgridspec(2, 1, hspace=0.42)
    ax_t = fig.add_subplot(sub[0])
    ax_b = fig.add_subplot(sub[1])

    rs_07 = sorted([r for r in BY_PANEL["2.2d"] if "NH4Cl" in r["response_unit"]],
                   key=lambda r: r["conc_mgN_per_L"])
    ax_t.plot([r["conc_mgN_per_L"] for r in rs_07], [r["response_value"] for r in rs_07],
              color=PALETTE[0], lw=1.2, zorder=2)
    for r in rs_07:
        plot_point(ax_t, r["conc_mgN_per_L"], r["response_value"], r["value_status"],
                   PALETTE[0], zorder=3)
    ax_t.set_xscale("log")
    ax_t.set_xlim(15, 130)
    ax_t.set_ylim(0, 8)
    ax_t.set_xticks([20, 50, 100])
    ax_t.set_xticklabels(["20", "50", "100"])
    ax_t.minorticks_off()
    ax_t.tick_params(axis="x", labelsize=6.2)
    ax_t.set_ylabel("mg NH4Cl/g", fontsize=7)
    ax_t.set_title("(d1) P07：容量基准 = mg NH$_4$Cl/g", loc="left", fontsize=7.5, pad=3)

    groups19 = {}
    for r in BY_PANEL["2.2d"]:
        if "NH4Cl" not in r["response_unit"]:
            groups19.setdefault(r["series"], []).append(r)
    for i, (sname, srs) in enumerate(sorted(groups19.items())):
        color = PALETTE[1 + i % 3]
        srs = sorted(srs, key=lambda r: r["conc_mgN_per_L"])
        label = "T" if "T-" in sname else "F"
        ax_b.plot([r["conc_mgN_per_L"] for r in srs], [r["response_value"] for r in srs],
                  color=color, lw=1.2, zorder=2)
        for r in srs:
            plot_point(ax_b, r["conc_mgN_per_L"], r["response_value"], r["value_status"],
                       color, zorder=3)
        # 两条曲线在低浓度端接近，标签放到左端并上下分开（F 在上、T 在下）
        # 曲线标签只写 F/T，说明放在右下角
        last = srs[-1]
        ax_b.annotate(label, xy=(last["conc_mgN_per_L"], last["response_value"]),
                      textcoords="offset points", xytext=(8, 6) if "F-" in sname else (8, -8),
                      ha="left", va="center", fontsize=6.2, color=color, weight="bold")
    ax_b.set_xscale("log")
    ax_b.set_xlim(6, 220)
    ax_b.set_ylim(0, 90)
    ax_b.set_xticks([10, 20, 50, 100])
    ax_b.minorticks_off()
    ax_b.set_xlabel("进水初始氨氮浓度（mg N/L，对数轴）", fontsize=7.5)
    ax_b.set_ylabel("mg/g（基准未注明）", fontsize=7)
    ax_b.set_title("(d2) P19：原文未注明被吸附物基准", loc="left", fontsize=7.5, pad=3)
    ax_b.text(0.98, 0.05, "F = F-FCDI（循环）\nT = T-FCDI（首轮）", transform=ax_b.transAxes,
              ha="right", va="bottom", fontsize=5.4, color="#444", linespacing=1.3)

    # (e) 浓度—浓缩倍数：43 mg N/L 处有三点，标签逐点指定偏移，避免互相覆盖
    ax = axes[1, 1]
    rs = sorted(BY_PANEL["2.2f"], key=lambda r: r["conc_mgN_per_L"])
    for i, r in enumerate(rs):
        color = PALETTE[i % len(PALETTE)]
        x, y = r["conc_mgN_per_L"], r["response_value"]
        plot_point(ax, x, y, r["value_status"], color, zorder=3)
        # P32(78.7)/P20(23.4)/P33(21.6) 同在 43 mg/L，必须上下分开；
        # P11 在最右端点，标签向左；P03/P31 在低位，标签向右。
        # 43 mg/L 处三点纵向分开；P07 与 P11 是左右两端点，标签向内；P03 在右下方
        # 逐点指定：P07 左下（远离 43 处三点），P20/P33/P32 右列上下排开，
        # P31/P03 右方低位，P11 左方（在最右端）
        # P20(43,23.4) 与 P07(20,16.1) 相邻，P20 标签左上、P07 标签右下，两者错开
        # 全部标签放点的右上方或右下方（右半区 x=50~1120 无点），避免压到 y 轴或被裁
        off = {"P32": (17, 15), "P20": (15, 5), "P33": (15, -12),
               "P07": (15, -16), "P31": (15, 9), "P03": (15, 7),
               "P11": (-15, 12)}.get(r["paper_id"], (12, 4))
        ha = "right" if off[0] < 0 else "left"
        ax.annotate(f"{r['paper_id']} {int(r['time_min'])} min", xy=(x, y), xytext=off,
                    textcoords="offset points", fontsize=5.3, color=color,
                    ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", color=color, lw=0.4,
                                    shrinkA=0, shrinkB=2, alpha=0.55))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.minorticks_off()
    ax.set_xlim(13, 4200)
    ax.set_ylim(3.2, 420)
    ax.set_xticks([20, 50, 100, 300, 1000, 3000])
    ax.set_xticklabels(["20", "50", "100", "300", "1000", "3000"])
    ax.set_yticks([4, 10, 30, 100])
    ax.set_yticklabels(["4", "10", "30", "100"])
    ax.set_xlabel("进水氨氮浓度（mg N/L，对数轴）")
    ax.set_ylabel("浓缩倍数（浓缩液/进水，对数轴）")
    ax.set_title("(e) 浓度—浓缩倍数（每点标时间）", loc="left", fontsize=8.2, pad=4)


    # (f) 浓度—浓缩液绝对浓度，颜色编码运行时间
    ax = axes[1, 2]
    rs = sorted(BY_PANEL["2.2e"], key=lambda r: r["time_min"])
    cmap = plt.get_cmap("viridis")
    tmax = max(r["time_min"] for r in rs)
    tnorm = LogNorm(vmin=10, vmax=tmax)
    for r in rs:
        color = cmap(tnorm(r["time_min"]))
        x, y = r["conc_mgN_per_L"], r["response_value"]
        plot_point(ax, x, y, r["value_status"], color, zorder=3)
        # P20(1007) 与 P33(927) 几乎重合：P20 标签置于右上方，P33 置于右下方
        # P31(175) 与 P07(322) 在同一低区，P20/P33 在 43 mg/L 同 x，
        # 逐点指定方向与距离，保证 7 个标签互不重叠且都在框内
        # P07(20,322) 与 P31(40,175) 在左下，P20(43,1007)/P33(43,927) 在同一 x，
        # P32(43,3386) 在其上方；全部标签向右并纵向拉开
        # 低区两点（P07 322、P31 175）标签一律朝右上，避免落到坐标框外
        # x=43 一列三点：P32 最高(P32 上)、P20 居中(右)、P33 最低(下)；
        # P07/P31 在左下低区，标签右下错开
        # 左下低区 P07(322) 与 P31(175)：P07 标签在其上方，P31 在其下方，纵向拉开
        # P07(x=20) 是最左点，标签必须向右；P31(x=40,175) 标签向右下；x=43 三点纵向排开
        # P07(20,322)/P33(43,927)/P20(43,1007) 三点靠得很近：
        # P07 标签左下、P33 标签右下、P20 标签右上，各带引线
        # P07(20,322) 与 P31(40,175) 相邻：P07 标签左上、P31 标签右下，避免互相压住
        off = {"P07": (13, 13), "P31": (14, -13), "P32": (12, 12),
               "P20": (26, 16), "P33": (26, -16), "P03": (11, 10),
               "P11": (-11, 11)}.get(r["paper_id"], (8, 3))
        ha = "right" if off[0] < 0 else "left"
        ax.annotate(f"{r['paper_id']} {int(r['time_min'])} min", xy=(x, y), xytext=off,
                    textcoords="offset points", fontsize=5.2, color="#333",
                    ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", color="#888", lw=0.4,
                                    shrinkA=0, shrinkB=2, alpha=0.6))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.minorticks_off()
    ax.set_xlim(12, 3000)
    ax.set_ylim(60, 1.8e5)
    ax.set_xticks([20, 50, 100, 300, 1000, 3000])
    ax.set_xticklabels(["20", "50", "100", "300", "1000", "3000"])
    ax.set_yticks([200, 1000, 3000, 10000, 30000])
    ax.set_yticklabels(["200", "1000", "3000", "10000", "30000"])
    ax.yaxis.get_offset_text().set_visible(False)
    ax.xaxis.get_offset_text().set_visible(False)
    ax.set_xlabel("进水氨氮浓度（mg N/L，对数轴）")
    ax.set_ylabel("浓缩液氨氮浓度（mg N/L，对数轴）")
    ax.set_title("(f) 浓度—浓缩液浓度（颜色=运行时间）", loc="left", fontsize=8.2, pad=4)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=tnorm)
    sm.set_array([])
    cb = fig.colorbar(sm, ax=ax, pad=0.02, fraction=0.05)
    cb.set_label("运行时间（min）", fontsize=7)
    cb.ax.tick_params(labelsize=6)


    finish(fig, "fig2_2",
           "图2.2 进水浓度与去除率 / 面比去除速率 / 吸附容量 / 富集的关系",
           "各子图坐标轴与基准相互独立，不可跨子图读数；跨文献仅作散点与文献内连线，不作同工况因果结论。\n"
           "SCC=短路闭环混合循环，ICC=独立闭环循环，SC=单循环；逐条条件、文献编号、图表页码与估读标记见 CSV。\n"
           "P38 的 NH4+-N/NH4Cl 基准冲突只在 (b) 作水平轴；P07（mg NH4Cl/g）与 P19（基准未注明）在 (d1)/(d2) 分面，不共轴。")


# ============================================================
# 图2.3
# ============================================================
def resp_class(r):
    return "回收率" if "回收率" in r["factor"] else "去除率"


def fig23():
    fig = plt.figure(figsize=(8.6, 7.2))
    gs = fig.add_gridspec(2, 3, hspace=0.62, wspace=0.42, top=0.86, bottom=0.12)

    # (a) 浓度—能耗，仅 kWh/kg-N，按文献着色
    ax = fig.add_subplot(gs[0, 0])
    rs = [r for r in BY_PANEL["2.3a"] if r["response_unit"] == "kWh/kg-N"]
    papers = sorted({r["paper_id"] for r in rs})
    COLOR_OF = {pid: PALETTE[i % len(PALETTE)] for i, pid in enumerate(papers)}
    for pid in papers:
        color = COLOR_OF[pid]
        srs = sorted([r for r in rs if r["paper_id"] == pid], key=lambda r: r["conc_mgN_per_L"])
        xs = [r["conc_mgN_per_L"] for r in srs]
        ys = [r["response_value"] for r in srs]
        if len(xs) >= 3:
            ax.plot(xs, ys, color=color, lw=1.0, zorder=2, alpha=0.85)
        for r in srs:
            plot_point(ax, r["conc_mgN_per_L"], r["response_value"], r["value_status"], color, zorder=3)
    for pid in papers:
        ax.plot([], [], color=COLOR_OF[pid], marker="o", ms=3.4, ls="none", label=pid)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.minorticks_off()
    ax.set_xlim(18, 420)
    ax.set_xticks([20, 50, 100, 200])
    ax.set_xticklabels(["20", "50", "100", "200"])
    ax.set_ylim(0.45, 110)
    ax.set_xlabel("进水氨氮浓度（mg N/L，对数轴）")
    ax.set_ylabel("单位能耗（kWh/kg-N，对数轴）")
    ax.set_title("(a) 浓度—能耗（仅 kWh/kg-N）", loc="left", fontsize=8.2, pad=4)
    ax.legend(ncol=4, fontsize=4.5, loc="upper center", labelspacing=0.03,
              columnspacing=0.25, handletextpad=0.08, frameon=False,
              bbox_to_anchor=(0.5, -0.21), borderaxespad=0.0)
    ax.text(0.99, 0.97, "同一文献内为不同材料/工况/时间，连线不表示趋势",
            transform=ax.transAxes, ha="right", va="top", fontsize=5.4, color="#444")

    # (b) 去除率/回收率—能耗：只在同一 series 内连线，去除率圆点、回收率方点
    ax = fig.add_subplot(gs[0, 1])
    rs = [r for r in BY_PANEL["2.3b"] if r["response_unit"] == "kWh/kg-N"]
    groups = {}
    for r in rs:
        groups.setdefault(r["series"], []).append(r)
    for i, (sname, srs) in enumerate(sorted(groups.items())):
        color = PALETTE[i % len(PALETTE)]
        for cls in ("去除率", "回收率"):
            sub = sorted([r for r in srs if resp_class(r) == cls], key=lambda r: r["factor_value"])
            if len(sub) >= 3:
                ax.plot([r["factor_value"] for r in sub], [r["response_value"] for r in sub],
                        color=color, lw=1.1, zorder=2, alpha=0.9)
            for r in sub:
                plot_point(ax, r["factor_value"], r["response_value"], r["value_status"],
                           color, marker="s" if cls == "回收率" else None, zorder=3)
        ax.plot([], [], color=color, marker="o", ms=3.4, ls="none", label=sname)
    ax.set_yscale("log")
    ax.set_ylim(0.85, 220)
    ax.set_xlim(0, 108)
    ax.set_xlabel("氨氮去除率（%，圆点）｜回收率（%，方点）")
    ax.set_ylabel("单位能耗（kWh/kg-N，对数轴）")
    ax.set_title("(b) 去除率、回收率—能耗（系列内连线）", loc="left", fontsize=8.2, pad=4)
    ax.legend(fontsize=4.7, loc="upper center", labelspacing=0.02, handletextpad=0.1,
              ncol=5, columnspacing=0.3, bbox_to_anchor=(0.5, -0.24), borderaxespad=0.0,
              frameon=False)
    ax.text(0.02, 0.97, "P10 的 0 V 对照能耗为 0，对数轴不可显示，见 CSV",
            transform=ax.transAxes, ha="left", va="top", fontsize=5.3, color="#A03030")

    # (c) P12 ENRS
    ax = fig.add_subplot(gs[1, 0])
    series_ax(ax, BY_PANEL["2.3c"], "conc_mgN_per_L", "response_value", logx=True)
    ax.set_ylim(3.1, 6.2)
    ax.minorticks_off()
    ax.set_xlabel("进水初始氨氮浓度（mg N/L）")
    ax.set_ylabel("ENRS（μmol/J）")
    ax.set_title("(c) P12 浓度—ENRS", loc="left", fontsize=8.2, pad=4)
    ax.text(0.97, 0.05, "ENRS 与 kWh/kg-N 不同量纲，不换算、不共轴",
            transform=ax.transAxes, ha="right", va="bottom", fontsize=5.5, color="#A03030")

    # (d) 基准未明 / 其他基准的逐条清单（不与kWh/kg-N共轴）
    ax = fig.add_subplot(gs[1, 1:])
    ax.axis("off")
    ax.set_title("(d) 基准未明/其他基准清单（仅登记）", loc="left", fontsize=8.2, pad=3)
    ax.text(0.0, 0.99, "不与 kWh/kg-N 同轴比较；数值未改。", transform=ax.transAxes,
            va="top", fontsize=6.0, color="#A03030")
    rows_d = sorted(BY_PANEL["2.3d"],
                    key=lambda r: (r["response_unit"], r["paper_id"], r["response_value"]))
    lines, prev = [], None
    for r in rows_d:
        if r["response_unit"] != prev:
            lines.append(f"[{r['response_unit']}]")
            prev = r["response_unit"]
        conc = (f"{r['conc_mgN_per_L']:g} mgN/L" if r["conc_mgN_per_L"] else "—")
        if r["paper_id"] == "P23":
            conc = "浓度基准未明"
        st = {"estimated": " 估读", "converted": " 换算"}.get(r["value_status"], "")
        lines.append(f"  {r['paper_id']:<4} {r['material'][:18]:<18} {conc:<13} "
                     f"{r['response_value']:g}{st}")
    ax.text(0.0, 0.90, "\n".join(lines), transform=ax.transAxes, va="top", ha="left",
            fontsize=5.5, linespacing=1.5)
    ax.text(0.0, 0.02, "明确为 kWh/kg-N 的配对（P16、P18 等）已进 (a)(b)；\n"
                       "P23/P25/P36/P38 分母原文未写明，只登记不入能耗轴。",
            transform=ax.transAxes, va="bottom", fontsize=5.6, color="#444", linespacing=1.45)

    finish(fig, "fig2_3",
           "图2.3 浓度—能耗与去除率/回收率—能耗（按报告基准分面板）",
           "能耗基准不可比：kWh/kg-N、kWh/kg-NH4+、kWh/kg（基准未明）、μmol/J 分属不同面板，"
           "未作跨基准换算，未作合并回归。\n"
           "点为原文报告值（exact）或图估读值（estimated），换算值以菱形标出；"
           "逐条条件、文献编号与图表页码见 CSV。\n"
           "P18 Fig.6d 绝对能耗刻度稀疏、需外推，除摘要明确的 0.98 kWh/kg-N 外不录；"
           "P23 的 AEC 分母原文未注明，不进 (a)(b)。",
           tight=False, top=0.90)


# ============================================================
# 图2.4
# ============================================================
MAT_ALIAS = {
    "Na-zeolite+CB（钠型沸石）": "Na-zeolite", "Na-zeolite/CB": "Na-zel/CB",
    "AC+CB": "AC+CB", "纯AC（0 wt.% KTO）": "纯AC", "KTO-600 25 wt.% + AC": "KTO-600",
    "AC（商用活性炭）": "AC", "CA（N/O共掺杂碳气凝胶）": "CA",
    "OP-400（未负载生物炭）": "OP-400", "OP-400@0.5（MgO负载）": "OP@0.5",
    "BC（原始生物炭）": "BC", "M-BC-0.336（Mg(OH)2浸渍）": "M-BC",
    "SDS-AC（十二烷基硫酸钠改性）": "SDS-AC", "AC1800（~1800 nm）": "AC1800",
    "AC200（~200 nm，球磨）": "AC200", "CB": "CB", "Ni-CB（镍负载炭黑）": "Ni-CB",
    "AC": "AC", "AC/CB": "AC/CB", "NH2-CNT-FE（氨基化碳管）": "NH2-CNT",
    "回收室 OCB（湿法氧化炭黑）": "OCB", "回收室 CB": "CB",
}


def short_mat(m):
    if m in MAT_ALIAS:
        return MAT_ALIAS[m]
    base = m.split("（")[0]
    for k, v in MAT_ALIAS.items():
        if base == k.split("（")[0]:
            return v
    return base[:10]


def dumbbell(ax, pairs, labels, xlab, logx=False, show_delta=False):
    """改性前/后哑铃图：仅同一文献、同一响应、同一单位、同一固定条件下配对"""
    for i, (key, d) in enumerate(pairs):
        color = PALETTE[i % len(PALETTE)]
        b, m = d["改性前"], d["改性后"]
        v0, v1 = b["response_value"], m["response_value"]
        ax.plot([v0, v1], [i, i], color=color, lw=2.0, zorder=2, alpha=0.45)
        plot_point(ax, v0, i, b["value_status"], color, zorder=3)
        plot_point(ax, v1, i, m["value_status"], color, zorder=3)
        lo, hi = (v0, v1) if v0 < v1 else (v1, v0)
        ax.annotate("", xy=(hi, i), xytext=(lo, i),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.0,
                                    shrinkA=6, shrinkB=6, alpha=0.85))
        txt = f"{v0:g}→{v1:g}"
        if show_delta:
            # 用绝对百分点差，不用相对变化率：低基线时相对值会被放大，易误读
            txt += f"（{v1 - v0:+.1f} pp）"
        ax.text(hi, i - 0.28, txt, fontsize=5.7, color=color, ha="center", va="bottom")
    ax.set_yticks(range(len(pairs)))
    ax.set_yticklabels(labels, fontsize=5.4)
    ax.tick_params(axis="y", pad=8)
    ax.set_ylim(len(pairs) - 0.30, -0.72)
    ax.set_xlabel(xlab)
    if logx:
        ax.set_xscale("log")


def pair_rows(panel, unit_ok=None):
    groups = {}
    for r in BY_PANEL[panel]:
        if unit_ok is not None and not unit_ok(r):
            continue
        key = (r["paper_id"], r["response"], r["response_unit"], r["conditions"])
        groups.setdefault(key, {})[r["_factor_raw"]] = r
    return sorted([(k, v) for k, v in groups.items() if "改性前" in v and "改性后" in v],
                  key=lambda kv: (kv[0][0], kv[0][1]))


def fig24():
    fig = plt.figure(figsize=(9.0, 7.4))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.45, 1.0], hspace=0.78, wspace=0.62,
                          left=0.14, right=0.985, top=0.90, bottom=0.11)

    # (a) 只画 % 单位的氨氮去除率配对
    ax = fig.add_subplot(gs[0, 0])
    keep = pair_rows("2.4a", unit_ok=lambda r: r["response_unit"] == "%" and "回收率" not in r["response"])
    labels = [f"{k[0]}  {short_mat(d['改性前']['material'])}→{short_mat(d['改性后']['material'])}"
              for k, d in keep]
    dumbbell(ax, keep, labels, "氨氮去除率（%）", show_delta=True)
    ax.set_xlim(0, 132)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xticklabels(["0", "20", "40", "60", "80", "100"])
    ax.set_title(f"(a) 改性前后氨氮去除率（{len(keep)} 对，%）", loc="left", fontsize=8.6, pad=6)
    ax.text(0.99, 0.02, "仅 % 单位去除率；\n回收率见 (c)", transform=ax.transAxes,
            ha="right", va="bottom", fontsize=5.4, color="#A03030", linespacing=1.3)

    # (b) 只画明确 kWh/kg-N 的能耗配对
    ax = fig.add_subplot(gs[0, 1])
    keep_b = pair_rows("2.4b", unit_ok=lambda r: r["response_unit"] == "kWh/kg-N")
    labels = []
    for k, d in keep_b:
        cond = d["改性前"]["conditions"]
        tag = "5 mA" if "5 mA" in cond else ("1.2 V/12 h" if "12 h" in cond else "")
        labels.append(f"{k[0]}  {short_mat(d['改性前']['material'])}→{short_mat(d['改性后']['material'])}"
                      + (f" [{tag}]" if tag else ""))
    dumbbell(ax, keep_b, labels, "单位能耗（kWh/kg-N，对数轴）", logx=True)
    ax.set_xlim(0.35, 110)
    ax.set_xticks([0.5, 1, 5, 10, 50, 100])
    ax.set_xticklabels(["0.5", "1", "5", "10", "50", "100"])
    ax.minorticks_off()
    ax.set_title(f"(b) 改性前后能耗（{len(keep_b)} 对，仅明确 kWh/kg-N）", loc="left",
                 fontsize=8.6, pad=6)
    drop = pair_rows("2.4b", unit_ok=lambda r: r["response_unit"] != "kWh/kg-N")
    ax.text(0.0, -0.20, f"移出 {len(drop)} 对基准非 kWh/kg-N 的配对\n"
                        "（P23/P25 基准未明、P24 为 kWh/kg-NH4+），见 CSV，数值未改",
            transform=ax.transAxes, va="top", ha="left", fontsize=5.7,
            color="#A03030", linespacing=1.4)

    # (c) 回收率类单独成面板
    ax = fig.add_subplot(gs[1, 0])
    keep_c = pair_rows("2.4a", unit_ok=lambda r: "回收率" in r["response"])
    labels = ["P04 液相氨回收率\nCB→Ni-CB" if k[0] == "P04" else "P05 氨回收率 η\nCB→OCB"
              for k, d in keep_c]
    dumbbell(ax, keep_c, labels, "回收率（%；两种口径，仅文献内可比）")
    ax.set_xlim(0, 108)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xticklabels(["0", "20", "40", "60", "80", "100"])
    ax.set_title(f"(c) 改性前后回收率（{len(keep_c)} 对，与去除率分开）", loc="left",
                 fontsize=8.6, pad=6)
    ax.text(0.0, -0.24, "P04 为液相氨回收率、P05 为氨回收率 η，二者定义不同，只能各自文献内比较；\n"
                        "P04 Ni-CB 相对 CB 无改善，为待解释的负结果",
            transform=ax.transAxes, va="top", ha="left", fontsize=5.7,
            color="#A03030", linespacing=1.4)

    # (d) 基准非 kWh/kg-N 的配对：只作记录清单，不做数值比较
    ax = fig.add_subplot(gs[1, 1])
    ax.axis("off")
    ax.set_title("(d) 基准非 kWh/kg-N 的配对（记录清单，不做数值比较）", loc="left",
                 fontsize=8.6, pad=6)
    lines = ["文献   材料（前 -> 后）             报告值（前→后）     基准"]
    for k, d in drop:
        b, m = d["改性前"], d["改性后"]
        pair_txt = f"{short_mat(b['material'])}→{short_mat(m['material'])}"
        lines.append(f"  {k[0]}   {pair_txt:<22}  {b['response_value']:g}→{m['response_value']:g}"
                     f"          {k[2]}")
    ax.text(0.0, 0.92, "\n".join(lines), transform=ax.transAxes, va="top", fontsize=5.9,
            linespacing=1.8)
    ax.text(0.0, 0.02, "同一文献、同一工况内改性前后可比；跨文献、跨基准不可比。\n"
                       "P23 进水浓度另有 500 mg/L NH4+ 与 3.78 mM 互斥，未裁定。",
            transform=ax.transAxes, va="bottom", fontsize=5.7, color="#A03030", linespacing=1.5)

    finish(fig, "fig2_4",
           "图2.4 改性前后同文献同工况配对（去除率 / 回收率 / 能耗分面板）",
           "配对仅限同一文献、同一响应、同一单位、同一固定条件；不跨论文配对，不作跨论文因果结论。"
           "箭头恒指向数值较大一侧，不表示优劣。\n"
           "负结果保留：P04 的 Ni-CB 液相氨回收率 58.0%（CB 60.0%）、能耗 1.96 kWh/kg-N"
           "（CB 2.0 kWh/kg-N），无实质改善。\n"
           "P36 配方×浓度交互及 Fig. S4 单溶质对照保留在 CSV（面板 2.4c/2.4d），"
           "为避免图面过密未绘。",
           tight=False, top=0.90, left=0.13)


if __name__ == "__main__":
    fig22()
    fig23()
    fig24()
    print("done ->", HERE)
