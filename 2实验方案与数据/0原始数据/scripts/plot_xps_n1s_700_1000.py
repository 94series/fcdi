"""python3 plot_xps_n1s_700_1000.py  (numpy scipy xlrd matplotlib pillow).
All paths relative to the script. Read only the original XLS and optional thesis table.
"""

from pathlib import Path
import csv
import hashlib
import json
import os
import sys
import tempfile
import zipfile
from xml.etree import ElementTree as ET

import numpy as np
import scipy
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import least_squares
import xlrd

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parents[1]
OUT = BASE / "论文级图表" / "fig3_xps_n1s_700_1000"
SRC = ROOT / "2实验方案与数据/yjx数据/XPS+电导率/NCS1000-(600-1000)XPS"
DOC = ROOT / "1论文写作与大纲/学位论文初稿_第1至5章_20261217/学位论文初稿_第1至5章_含图表.docx"
TEMP = (700, 800, 900, 1000)
NAMES = ["N-6", "N-5", "N-Q", "N-X"]
LOW = np.array([[0, 398.1, 1], [0, 399.5, 1], [0, 400.9, 1], [0, 402.2, 1]])
HIGH = np.array([[np.inf, 398.8, 2.4], [np.inf, 400.3, 2.4], [np.inf, 401.7, 2.4], [np.inf, 403.8, 2.6]])
NOTE = "仅作历史偏移口径溯源，不作正文依据"


def source(path):
    return dict(path=str(path.relative_to(ROOT)), sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def legacy():
    if not DOC.exists():
        return {}
    with zipfile.ZipFile(DOC) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    for table in root.iterfind(".//{*}tbl"):
        rows = [
            ["".join(t.text or "" for t in c.iterfind(".//{*}t")) for c in r.findall("{*}tc")]
            for r in table.findall("{*}tr")
        ]
        if rows and rows[0][-3:] == ["吡啶氮 / %", "吡咯氮 / %", "石墨氮 / %"]:
            return {t: list(map(float, r[-3:])) for t in TEMP for r in rows if r[0] == f"NCS1000-{t}"}
    return {}


def read(t):
    path = SRC / f"2506258813-NCS{t}" / f"{t}.xls"
    book = xlrd.open_workbook(path)

    def scan(name):
        s = book.sheet_by_name(name + " Scan")
        return np.array([s.col_values(j, 16) for j in (0, 2, 4)], float)

    table = book.sheet_by_name("Peak Table")
    peaks = {table.cell_value(i, 1).strip(): table.row_values(i) for i in range(2, table.nrows)}
    e, c, _ = scan("C1s")
    pos = float(e[c.argmax()])
    if pos != 284.80 or np.sum(c == c.max()) != 1:
        raise ValueError(f"{t}: C 1s maximum {pos}, review before analysis. No shift applied.")
    x, y, b = scan("N1s")
    idx = np.flatnonzero((395 <= x) & (x <= 406))[::-1]
    assert np.allclose(x[idx], np.linspace(395, 406, 111)) and peaks["N1s"][14] == "Smart"
    info = dict(
        sample=f"NCS{t}",
        C1s_scan_eV=pos,
        C1s_peak_table_eV=peaks["C1s"][3],
        shift_eV=0.00,
        N_total_at_pct=peaks["N1s"][9],
    )
    return info, source(path), x[idx], y[idx], b[idx]


def shirley(x, y):
    # Low to high binding energy. Average only for anchoring noisy endpoints.
    a, b = y[:5].mean(), y[-5:].mean()
    bg = np.linspace(a, b, len(y))
    for iteration in range(1, 501):
        integral = cumulative_trapezoid(y - bg, x, initial=0)
        if integral[-1] <= 0:
            raise ValueError("Nonpositive total signal")
        new = a + (b - a) * integral / integral[-1]
        if np.max(abs(new - bg)) < 1e-8:
            return new, iteration
        bg = new
    raise RuntimeError("Shirley did not converge")


def profiles(x, p):
    # Each term has unit full-line area and the same FWHM.
    area, center, width = np.asarray(p).reshape(-1, 3).T
    z = 2 * (x[:, None] - center) / width
    g = np.sqrt(np.log(2) / np.pi) * np.exp(-np.log(2) * z * z)
    lorentz = 1 / (np.pi * (1 + z * z))
    return area * (0.7 * g + 0.3 * lorentz) * 2 / width


def fit(x, y, b, n, total):
    lo, hi = LOW[:n], HIGH[:n]
    net = y - b
    candidates = []
    for w in (1.15, 1.7, 2.25):
        for r in (0.2, 0.5, 0.8):
            p = np.column_stack(
                (np.full(n, max(1, net.sum() * 0.1 / n)), lo[:, 1] * (1 - r) + hi[:, 1] * r, np.full(n, w))
            )
            result = least_squares(
                lambda q: profiles(x, q).sum(1) - net,
                p.ravel(),
                bounds=(lo.ravel(), hi.ravel()),
                x_scale="jac",
                ftol=1e-11,
                xtol=1e-11,
                gtol=1e-11,
                max_nfev=3000,
            )
            if result.success:
                candidates.append(result)
    sol = min(candidates, key=lambda s: s.cost)
    p = sol.x.reshape(n, 3)
    res = -sol.fun
    rss = res @ res
    m, k = sol.jac.shape
    inv = np.linalg.pinv(sol.jac)
    cov = inv @ inv.T * rss / (m - k)
    err = np.sqrt(cov.diagonal()).reshape(n, 3)
    area = p[:, 0]
    frac = area / area.sum()
    deriv = (np.eye(n) - frac[:, None]) / area.sum()
    se = np.sqrt(np.maximum(0, np.diag(deriv @ cov[::3, ::3] @ deriv.T)))
    band = res[(x >= 402) & (x <= 404)]
    stats = dict(
        R2=1 - rss / np.sum((y - y.mean()) ** 2),
        RMSE_cps=np.sqrt(rss / m),
        BIC=m * np.log(rss / m) + k * np.log(m),
        rank=int(np.linalg.matrix_rank(sol.jac)),
        starts_converged=len(candidates),
        res402_404_mean_cps=band.mean(),
        res402_404_sd_cps=band.std(ddof=1),
        res402_404_median_cps=np.median(band),
        res402_404_positive=int(sum(band > 0)),
        res402_404_n=len(band),
        res402_404_min_cps=band.min(),
        res402_404_max_cps=band.max(),
    )
    peaks = []
    for i, ((a, e, w), (da, de, dw)) in enumerate(zip(p, err)):
        edge = [
            key + side
            for j, key in enumerate(["area", "center", "width"])
            for side, limit in [("_min", lo), ("_max", hi)]
            if abs(p[i, j] - limit[i, j]) < 1e-5
        ]
        peaks.append(
            dict(
                species=NAMES[i],
                center_eV=e,
                center_se_eV=de,
                FWHM_eV=w,
                FWHM_se_eV=dw,
                area_cps_eV=a,
                area_se_cps_eV=da,
                relative_pct=100 * frac[i],
                relative_se_pp=100 * se[i],
                absolute_at_pct=total * frac[i],
                absolute_se_at_pct=total * se[i],
                bounds_hit=" ".join(edge),
            )
        )
    return dict(metrics=stats, peaks=peaks, residual_cps=res.tolist(), covariance=cov.tolist())


def choose(three, four):
    a, b = three["metrics"], four["metrics"]
    nx = four["peaks"][-1]

    def noise(m):
        return m["res402_404_sd_cps"] / np.sqrt(m["res402_404_n"])

    checks = dict(
        positive_bias=a["res402_404_mean_cps"] > 2 * noise(a) and a["res402_404_median_cps"] > 0,
        bias_removed=abs(b["res402_404_mean_cps"]) < min(2 * noise(b), abs(a["res402_404_mean_cps"]) / 2),
        BIC_improved=b["BIC"] < a["BIC"],
        NX_interior=not nx["bounds_hit"],
        NX_resolved=nx["area_cps_eV"] > 2 * nx["area_se_cps_eV"] and b["rank"] == 12,
    )
    return dict(main=4 if all(checks.values()) else 3, checks={k: bool(v) for k, v in checks.items()})


def analyse(t, old, rows):
    info, src, x, y, b = read(t)
    a, it = shirley(x, y)
    total = info["N_total_at_pct"]
    fits = {bg: {n: fit(x, y, z, n, total) for n in (3, 4)} for bg, z in [("Shirley", a), ("Smart", b)]}
    decision = choose(fits["Shirley"][3], fits["Shirley"][4])
    for bg, models in fits.items():
        for n, model in models.items():
            for i, p in enumerate(model["peaks"]):
                sh, sm = [fits[z][n]["peaks"][i]["relative_pct"] for z in ("Shirley", "Smart")]
                historic = old[i] if i < len(old) else None
                rows.append(
                    {
                        **info,
                        "C1s_scan_eV": f"{info['C1s_scan_eV']:.2f}",
                        "shift_eV": "0.00",
                        "background": bg,
                        "model_peaks": n,
                        "main_figure": bg == "Shirley" and decision["main"] == n,
                        **p,
                        **model["metrics"],
                        "smart_minus_shirley_pp": sm - sh,
                        "legacy_opju_relative_pct": historic,
                        "legacy_opju_note": NOTE if historic is not None else "",
                        "minus_legacy_pp": p["relative_pct"] - historic if historic is not None else None,
                        "caution": ("低信噪比，强本底敏感；" if t == 1000 else "")
                        + "局部标准误，触界及峰重叠时不稳",
                    }
                )
    return dict(
        **info,
        source=src,
        energy_eV=x.tolist(),
        counts_cps=y.tolist(),
        Shirley=a.tolist(),
        Smart=b.tolist(),
        iterations=it,
        background_rms_cps=np.sqrt(np.mean((a - b) ** 2)),
        fits=fits,
        selection=decision,
        legacy_opju_pct=old,
    )


def plot(data):
    import matplotlib as mpl

    mpl.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MaxNLocator
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    from PIL import Image

    colors = ["#0072B2", "#D55E00", "#009E73", "#CC79A7"]
    species = ["吡啶氮", "吡咯氮", "石墨氮", "氧化氮"]
    styles = ["-", "--", "-.", ":"]
    n = max(d["selection"]["main"] for d in data)
    mpl.rcParams.update(
        {
            "font.family": ["DejaVu Sans", "Heiti TC", "Songti SC"],
            "font.size": 8.5,
            "pdf.fonttype": 42,
            "svg.fonttype": "none",
            "svg.hashsalt": "N1s",
            "axes.linewidth": 0.7,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "xtick.major.size": 3,
            "ytick.major.size": 3,
            "xtick.major.width": 0.7,
            "ytick.major.width": 0.7,
            "axes.unicode_minus": False,
            "text.color": "#101821",
        }
    )
    fig = plt.figure(figsize=(7.2, 8.1), facecolor="white")
    legend = [
        Line2D([], [], color="#343e49", marker="o", mfc="white", ms=3, mew=0.65, lw=0, label="实测"),
        Line2D([], [], color="#111827", lw=1.4, label="总拟合"),
        Line2D([], [], color="#555", ls="--", lw=1, label="Shirley 本底"),
    ]
    legend += [
        Patch(facecolor=c, edgecolor=c, label=f"{NAMES[i]} {species[i]}") for i, c in enumerate(colors[:n])
    ]
    fig.legend(
        handles=legend,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.996),
        ncol=len(legend),
        frameon=False,
        handlelength=1.5,
        handletextpad=0.45,
        columnspacing=1.45,
        fontsize=8.4,
    )
    fig.text(
        0.5,
        0.936,
        "N 1s     |     C 1s = 284.80 eV  (ΔE = 0.00 eV)     |     GL(30)     |     竖虚线为各拟合峰位",
        ha="center",
        fontsize=8.5,
    )
    plotted = []
    for i, d in enumerate(data):
        m = d["selection"]["main"]
        fitdata = d["fits"]["Shirley"][m]
        pp = fitdata["peaks"]
        plotted.append(pp)
        x = np.array(d["energy_eV"])
        y = np.array(d["counts_cps"])
        xx = np.linspace(x.min(), x.max(), 1101)
        b = np.interp(xx, x, d["Shirley"])
        z = profiles(xx, [[p["area_cps_eV"], p["center_eV"], p["FWHM_eV"]] for p in pp])
        ax = fig.add_axes([0.106, 0.735 - i * 0.207, 0.48, 0.146])
        ax.set_title(f"({chr(97 + i)})  {d['sample']}", loc="left", weight="bold", fontsize=9.2, pad=5)
        ax.set_title(
            f"N  {d['N_total_at_pct']:.2f} at.%     R² = {fitdata['metrics']['R2']:.3f}",
            loc="right",
            fontsize=8.4,
            pad=5,
        )
        for j, p in enumerate(pp):
            ax.axvline(p["center_eV"], ls=(0, (3, 3)), color="#80868d", lw=0.65, zorder=0)
            ax.fill_between(xx, b, b + z[:, j], color=colors[j], alpha=0.32, lw=0)
            ax.plot(xx, b + z[:, j], color=colors[j], lw=1, ls=styles[j])
        ax.plot(xx, b, "--", color="#414853", lw=0.9)
        ax.plot(x, y, "o", mfc="white", mec="#34404c", mew=0.55, ms=2.4, clip_on=False)
        ax.plot(xx, b + z.sum(1), color="#111827", lw=1.25)
        ax.yaxis.set_major_locator(MaxNLocator(4, steps=[1, 2, 2.5, 5, 10]))
        ax.margins(y=0.08)
        ax.set_xticks([406, 404, 402, 400, 398, 396, 395])
        ax.set_xlim(406, 395)
        ax.tick_params(labelbottom=i == 3, labelsize=8)
        if i == 3:
            ax.set_xlabel("结合能 / eV", fontsize=9.5)
    fig.text(0.016, 0.497, "计数率 / (counts/s)", rotation=90, ha="center", va="center", fontsize=9.5)
    for j, (bottom, key, cap, lim, ticks) in enumerate(
        [
            (0.557, "relative_pct", "(e)  氮物种相对组成", 90, [0, 20, 40, 60, 80]),
            (0.114, "absolute_at_pct", "(f)  各物种的表面氮含量", 5.6, range(6)),
        ]
    ):
        ax = fig.add_axes([0.695, bottom, 0.284, 0.324])
        ax.set_title(cap, loc="left", fontsize=9.4, pad=6)
        for i, pp in enumerate(plotted):
            if i:
                ax.axhline(i - 0.5, color="#aab2ba", lw=0.55)
            for k, p in enumerate(pp):
                v = p[key]
                yy = i + (k - (len(pp) - 1) / 2) * 0.78 / n
                ax.barh(yy, v, 0.60 / n, facecolor=colors[k], edgecolor="#253542", lw=0.35)
                ax.text(v + lim * 0.024, yy, f"{v:.{1 + j}f}", va="center", fontsize=8)
        ax.set_yticks(range(4), [f"{t} ℃" for t in TEMP])
        ax.set_xticks(ticks)
        ax.set(xlim=(0, lim), ylim=(3.5, -0.5), xlabel=["相对面积 / %", "原子分数 / at.%"][j])
        ax.set_axisbelow(True)
        ax.grid(axis="x", lw=0.45, color="#d7dde2")
        ax.tick_params(labelsize=8)
    fig.text(
        0.5,
        0.022,
        "各谱纵轴独立。柱值为拟合估计，NCS700 峰重叠，NCS1000 信号弱且对本底敏感。",
        ha="center",
        fontsize=8.4,
    )
    for ext in ("png", "pdf", "svg"):
        fig.savefig(OUT.with_suffix("." + ext), dpi=600, facecolor="white", transparent=False)
    with Image.open(OUT.with_suffix(".png")) as im:
        assert im.getchannel("A").getextrema() == (255, 255)
        pixels = im.size
    plt.close(fig)
    return dict(
        size_inches=[7.2, 8.1],
        dpi=600,
        pixels=pixels,
        pdf_fonttype=42,
        svg_fonts="text",
        matplotlib=mpl.__version__,
        alt="四样 N 1s 原谱与分峰，右侧自上而下按图例次序排列。总氮随温度升高从 8.85 降至 2.36 at.%。",
    )


def main():
    OUT.parent.mkdir(exist_ok=True)
    rows = []
    old = legacy()
    data = [analyse(t, old.get(t, []), rows) for t in TEMP]
    with tempfile.TemporaryDirectory() as cache:
        os.environ.setdefault("MPLCONFIGDIR", cache)
        figure = plot(data)
    with OUT.with_name(OUT.name + "_summary.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        w = csv.DictWriter(stream, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    report = dict(
        script=source(Path(__file__).resolve()),
        python=sys.version,
        numpy=np.__version__,
        scipy=scipy.__version__,
        xlrd=xlrd.__version__,
        figure=figure,
        historical_table=source(DOC) if old else None,
        legacy_opju_note=NOTE + "。取自初稿表 3.1，未从 OPJU 重算。",
        order=NAMES,
        bounds_eV={"center_FWHM_min": LOW[:, 1:].tolist(), "center_FWHM_max": HIGH[:, 1:].tolist()},
        method=[
            "C1s Scan 列 0、2 自下标 16 行取最高计数点。核验导出轴与参考值一致，不能据此追溯校准操作。N 1s 不平移。",
            "N1s Scan 原始计数，395–406 eV 闭区间，0.1 eV 步长。两端各 5 点均值锚定 Shirley，梯形积分迭代至变化 <1e-8 cps，不平滑或截负。Smart 直接取列 4。",
            "GL(30) 等宽单位面积 Gaussian 70% + Lorentzian 30%，全峰解析面积归一。非负面积，9 初值无权有界最小二乘取 RSS 最小。绝对值为 Peak Table N at.% 乘面积分数。",
            "残差为实测减本底及分峰和。R² 分母用原计数总离差平方和，RMSE 分母 111。402–404 eV 含两端共 21 点。",
            "主图逐样用 Shirley。三峰带内均值超过 2 倍 SD/√21 且中位数为正，四峰后均值绝对值减半以上并低于 2 倍 SD/√21，BIC 降低、N-X 不触界且面积超过 2 SE、满秩时才取四峰。描述性筛查，不作独立重复显著性检验。",
            "协方差按每峰面积、位置、FWHM 排序。J⁺(J⁺)ᵀ RSS/(111−参数数)，分数用含协方差的一阶传播。SE 为局部 1σ，不含总氮、本底或模型误差。触界和强共线时近似不可靠，超过 100 个百分点的 SE 照录。",
            "NCS1000 信号弱，Shirley 高结合能端锚点略低于低结合能端，未强制改变方向。两本底差异见 CSV。历史样品，使用前核实批号及授权。",
        ],
        samples=data,
    )
    OUT.with_suffix(".export.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
