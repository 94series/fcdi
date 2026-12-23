#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从相邻目录中的实时工作簿和 PLR_CSV 生成两幅论文插图及溯源表。"""

from __future__ import annotations

import hashlib
import os
import tempfile
import warnings
from PIL import Image
import csv
import json
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

import numpy as np
import openpyxl

SKILL_SCRIPTS = Path.home() / ".agents/skills/scientific-visualization/scripts"
if str(SKILL_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SKILL_SCRIPTS))

from figure_export import export_figure  # noqa: E402
from style_presets import style_context  # noqa: E402


plt.switch_backend("Agg")
HERE = Path(__file__).resolve().parent
RAW_ROOT = HERE.parent
DEFAULT_XLSX = RAW_ROOT / "原始录入" / "实验记录录入表.xlsx"
DEFAULT_PLR_DIR = RAW_ROOT / "PLR_CSV"

RUN_STYLES = {
    "A01": dict(color="#0072B2", marker="o", linestyle="-", zorder=4),
    "A01R1": dict(color="#009E73", marker="s", linestyle="--", zorder=3),
    "A02": dict(color="#1F2937", marker="^", linestyle="-.", zorder=2),
}
BLUE, GREEN, INK = [style["color"] for style in RUN_STYLES.values()]
DARK_GREEN = "#005D40"
GRID_GRAY = "#E5E7EB"


def _is_num(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(float(val))


def _to_float(val: Any) -> float | None:
    if _is_num(val):
        return float(val)
    if isinstance(val, str):
        s = val.strip()
        if not s or s.startswith("="):
            return None
        try:
            num = float(s)
            return num if math.isfinite(num) else None
        except ValueError:
            return None
    return None


@dataclass
class SamplePoint:
    run_id: str
    time_min: float
    sample_id: str
    actual_vol_uL: float | None
    aliquot_vol_uL: float | None
    final_vol_mL: float | None
    dilution_D: float | None
    absorbance_A: float | None
    manual_current_mA: float | None
    feed_cond_uS_cm: float | None
    blank_override_A0: float | None
    delta_A: float | None
    conc_raw_mgN_L: float | None
    conc_clamped_mgN_L: float | None
    clamped_to_zero: bool
    cum_sampled_mL: float
    sampled_N_mg: float | None


@dataclass
class RunRecord:
    run_id: str
    date_str: str
    duration_min: float | None
    mode: str
    material: str
    carbon_wt_pct: float | None
    cb_pct: float | None
    electrolyte: str
    slurry_vol_mL: float | None
    feed_solute: str
    target_conc_mgN_L: float | None
    v0_mL: float | None
    vt_mL: float | None
    voltage_V: float | None
    feed_flow_mL_min: float | None
    slurry_flow_mL_min: float | None
    temp_C: float | None
    plr_file: str
    note: str
    blank1: float | None
    blank2: float | None
    blank_mean_A0: float | None
    samples: list[SamplePoint] = field(default_factory=list)
    # 汇总派生指标（与批次台账公式严格一致）
    total_sampled_mL: float = 0.0
    c0_mgN_L: float | None = None
    ct_mgN_L: float | None = None
    rc_pct: float | None = None
    m0_N_mg: float | None = None
    m_res_N_mg: float | None = None
    m_sampled_N_mg: float = 0.0
    m_removed_N_mg: float | None = None
    rm_pct: float | None = None
    unmeasured_color_samples_count: int = 0
    unmeasured_color_samples_mL: float = 0.0


@dataclass
class WorkbookDataset:
    xlsx_path: Path
    cal_slope_k: float
    cal_intercept_b: float
    cal_r2: float | None
    cal_source: str
    runs: dict[str, RunRecord]


def _linear_fit(xs: list[float], ys: list[float]) -> tuple[float, float, float]:
    x_arr = np.asarray(xs, dtype=float)
    y_arr = np.asarray(ys, dtype=float)
    slope, intercept = np.polyfit(x_arr, y_arr, 1)
    corr = np.corrcoef(x_arr, y_arr)[0, 1]
    return float(slope), float(intercept), float(corr**2)


def load_workbook_data(xlsx_path: Path) -> WorkbookDataset:
    """只读加载实验记录录入表.xlsx，精确复现并核验工作簿公式结果。"""
    if not xlsx_path.exists():
        raise FileNotFoundError(f"未找到实验记录工作簿: {xlsx_path}")

    wb_f = openpyxl.load_workbook(xlsx_path, data_only=False, read_only=True)
    wb_v = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    try:
        # 1. 解析 标曲与质控_QC
        ws_qc = wb_f["标曲与质控_QC"]
        qc_rows = list(ws_qc.iter_rows(min_row=4, max_row=50, values_only=True))
        zero_abs = [
            _to_float(r[3])
            for r in qc_rows
            if _to_float(r[4]) == 1.0 and _to_float(r[2]) == 0.0 and _to_float(r[3]) is not None
        ]
        a_cal0 = float(np.mean(zero_abs)) if zero_abs else None

        fit_c: list[float] = []
        fit_da: list[float] = []
        if a_cal0 is not None:
            for r in qc_rows:
                c_val = _to_float(r[2])
                a_val = _to_float(r[3])
                use_flag = _to_float(r[4])
                if use_flag == 1.0 and c_val is not None and a_val is not None:
                    fit_c.append(c_val)
                    fit_da.append(a_val - a_cal0)

        # 读取右侧汇总区参考参数（K列标签 -> L列数值）
        qc_params: dict[str, float] = {}
        for r in qc_rows[:15]:
            if len(r) >= 12 and isinstance(r[10], str):
                val = _to_float(r[11])
                if val is not None:
                    qc_params[r[10].strip()] = val

        if len(fit_c) >= 3 and len(set(fit_c)) > 1:
            cal_k, cal_b, cal_r2 = _linear_fit(fit_c, fit_da)
            cal_source = "原始标曲点线性拟合"
        else:
            cal_k = qc_params["已标定参考斜率 k_ref"]
            cal_b = qc_params["已标定参考净截距 b_ref"]
            cal_r2 = qc_params.get("已标定参考 R²_ref")
            cal_source = str(ws_qc["M8"].value or "标曲与质控_QC!L8:L9")

        # 2. 解析 批次台账_Runs
        ws_runs = wb_f["批次台账_Runs"]
        run_rows = list(ws_runs.iter_rows(min_row=3, max_row=100, values_only=True))
        r_headers = [str(h).strip() if h is not None else "" for h in run_rows[0]]
        r_idx = {name: idx for idx, name in enumerate(r_headers) if name}

        runs: dict[str, RunRecord] = {}
        for row in run_rows[1:]:
            if not row or row[0] is None or str(row[0]).strip() == "":
                continue
            rid = str(row[0]).strip()
            dt_val = row[r_idx["日期"]]
            date_str = dt_val.strftime("%Y-%m-%d") if hasattr(dt_val, "strftime") else str(dt_val or "")
            t_start = row[r_idx["开始时间"]]
            t_end = row[r_idx["结束时间"]]
            dur_min = _to_float(row[r_idx["运行时长_min"]])
            if dur_min is None and hasattr(t_start, "timestamp") and hasattr(t_end, "timestamp"):
                dur_min = round((t_end - t_start).total_seconds() / 60.0, 1)

            b1 = _to_float(row[r_idx["空白吸光度1"]])
            b2 = _to_float(row[r_idx["空白吸光度2"]])
            blanks = [b for b in (b1, b2) if b is not None]
            b_mean = float(np.mean(blanks)) if blanks else None

            if rid not in RUN_STYLES:
                continue
            runs[rid] = RunRecord(
                run_id=rid,
                date_str=date_str,
                duration_min=dur_min,
                mode=str(row[r_idx["模式"]] or ""),
                material=str(row[r_idx["主体材料"]] or ""),
                carbon_wt_pct=_to_float(row[r_idx["碳负载_wt%"]]),
                cb_pct=_to_float(row[r_idx["炭黑比例_%"]]),
                electrolyte=str(row[r_idx["电极液配方"]] or ""),
                slurry_vol_mL=_to_float(row[r_idx["电极液量_mL"]]),
                feed_solute=str(row[r_idx["进水配方"]] or ""),
                target_conc_mgN_L=_to_float(row[r_idx["目标初浓_mgN_L"]]),
                v0_mL=_to_float(row[r_idx["进水初体积V0_mL"]]),
                vt_mL=None,
                voltage_V=_to_float(row[r_idx["电压_V"]]),
                feed_flow_mL_min=_to_float(row[r_idx["进水流速_mL_min"]]),
                slurry_flow_mL_min=_to_float(row[r_idx["浆料流速_mL_min"]]),
                temp_C=_to_float(row[r_idx["室温_C"]]),
                plr_file=str(row[r_idx["PLR文件"]] or ""),
                note=str(row[r_idx["状态/备注"]] or ""),
                blank1=b1,
                blank2=b2,
                blank_mean_A0=b_mean,
            )

        # 3. 解析 采样明细_Samples
        ws_smp = wb_f["采样明细_Samples"]
        ws_smp_v = wb_v["采样明细_Samples"]
        smp_rows = list(ws_smp.iter_rows(min_row=3, max_row=1000, values_only=True))
        smp_rows_v = list(ws_smp_v.iter_rows(min_row=3, max_row=1000, values_only=True))
        s_headers = [str(h).strip() if h is not None else "" for h in smp_rows[0]]
        s_idx = {name: idx for idx, name in enumerate(s_headers) if name}

        raw_samples_by_run: dict[str, list[tuple[int, tuple[Any, ...], tuple[Any, ...]]]] = {}
        for offset, (row, row_v) in enumerate(zip(smp_rows[1:], smp_rows_v[1:]), start=4):
            if not row or row[0] is None or str(row[0]).strip() == "":
                continue
            rid = str(row[0]).strip()
            t_val = _to_float(row[s_idx["时间_min"]])
            if t_val is None:
                continue
            raw_samples_by_run.setdefault(rid, []).append((offset, row, row_v))

        for rid, items in raw_samples_by_run.items():
            if rid not in runs:
                continue
            run = runs[rid]
            # 按时间升序排列计算累计取样
            items_sorted = sorted(items, key=lambda x: float(_to_float(x[1][s_idx["时间_min"]]) or 0.0))
            for excel_row, row, row_v in items_sorted:
                t_min = float(_to_float(row[s_idx["时间_min"]]))
                sid = str(row[s_idx["样品ID"]] or "")
                d_uL = _to_float(row[s_idx["实际取样量_uL"]])
                e_uL = _to_float(row[s_idx["显色分取量_uL"]])
                f_mL = _to_float(row[s_idx["定容体积_mL"]])
                abs_A = _to_float(row[s_idx["吸光度_A"]])
                i_mA = _to_float(row[s_idx["手记电流_mA"]])
                cond_uS = _to_float(row[s_idx["进水电导率_uS_cm"]])
                b_ovr = _to_float(row[s_idx["单点空白覆写_A0"]])

                dil_D = (
                    (f_mL * 1000.0 / e_uL)
                    if (e_uL is not None and e_uL > 0 and f_mL is not None and f_mL > 0)
                    else None
                )
                eff_blank = b_ovr if b_ovr is not None else run.blank_mean_A0
                delta_A = (abs_A - eff_blank) if (abs_A is not None and eff_blank is not None) else None

                conc_raw: float | None = None
                conc_clamped: float | None = None
                clamped_flag = False
                if delta_A is not None and dil_D is not None and dil_D > 0 and cal_k > 0:
                    conc_raw = (delta_A - cal_b) / cal_k * dil_D
                    if conc_raw < 0.0:
                        conc_clamped = 0.0
                        clamped_flag = True
                    else:
                        conc_clamped = conc_raw

                # 若工作簿已带公式缓存值，校验一致性
                cached_conc = _to_float(row_v[s_idx["氨氮浓度_mgN_L"]])
                if cached_conc is not None and conc_clamped is not None:
                    if not math.isclose(cached_conc, conc_clamped, rel_tol=1e-6, abs_tol=1e-4):
                        raise ValueError(
                            f"第 {excel_row} 行氨氮浓度公式缓存 ({cached_conc}) 与重算值 ({conc_clamped}) 不一致"
                        )

                # SUMIFS($D$4:$D$1000, $A, rid, $B, "<=" & t_min) / 1000
                cum_mL = (
                    sum(
                        (_to_float(r2[s_idx["实际取样量_uL"]]) or 0.0)
                        for _, r2, _ in items_sorted
                        if float(_to_float(r2[s_idx["时间_min"]])) <= t_min + 1e-9
                    )
                    / 1000.0
                )

                sampled_N = (
                    conc_clamped * d_uL / 1_000_000.0
                    if (conc_clamped is not None and d_uL is not None and d_uL > 0)
                    else None
                )

                run.samples.append(
                    SamplePoint(
                        run_id=rid,
                        time_min=t_min,
                        sample_id=sid,
                        actual_vol_uL=d_uL,
                        aliquot_vol_uL=e_uL,
                        final_vol_mL=f_mL,
                        dilution_D=dil_D,
                        absorbance_A=abs_A,
                        manual_current_mA=i_mA,
                        feed_cond_uS_cm=cond_uS,
                        blank_override_A0=b_ovr,
                        delta_A=delta_A,
                        conc_raw_mgN_L=conc_raw,
                        conc_clamped_mgN_L=conc_clamped,
                        clamped_to_zero=clamped_flag,
                        cum_sampled_mL=cum_mL,
                        sampled_N_mg=sampled_N,
                    )
                )

            if run.duration_min is None:
                continue
            # 汇总批次级取样与质量平衡指标（严格对齐批次台账公式）
            run.total_sampled_mL = (
                sum((s.actual_vol_uL or 0.0) for s in run.samples if s.time_min <= run.duration_min)
                / 1000.0
            )
            if run.v0_mL is not None:
                run.vt_mL = run.v0_mL - run.total_sampled_mL

            s_t0 = next((s for s in run.samples if round(s.time_min, 1) == 0), None)
            s_tend = (
                next(
                    (
                        s
                        for s in run.samples
                        if run.duration_min is not None and round(s.time_min, 1) == run.duration_min
                    ),
                    None,
                )
                if run.duration_min is not None
                else None
            )
            run.c0_mgN_L = s_t0.conc_clamped_mgN_L if s_t0 else None
            run.ct_mgN_L = s_tend.conc_clamped_mgN_L if s_tend else None

            if run.c0_mgN_L is not None and run.ct_mgN_L is not None and run.c0_mgN_L > 0:
                run.rc_pct = (run.c0_mgN_L - run.ct_mgN_L) / run.c0_mgN_L * 100.0

            if (
                run.c0_mgN_L is not None
                and run.ct_mgN_L is not None
                and run.v0_mL is not None
                and run.v0_mL > 0
                and run.vt_mL is not None
                and run.vt_mL >= 0
                and run.duration_min is not None
            ):
                t_lim = round(run.duration_min, 1)
                run.m0_N_mg = run.c0_mgN_L * (run.v0_mL / 1000.0)
                run.m_res_N_mg = run.ct_mgN_L * (run.vt_mL / 1000.0)
                run.m_sampled_N_mg = sum(
                    (s.sampled_N_mg or 0.0) for s in run.samples if s.time_min <= t_lim + 1e-9
                )
                run.m_removed_N_mg = run.m0_N_mg - run.m_res_N_mg - run.m_sampled_N_mg
                if run.m0_N_mg > 0:
                    run.rm_pct = run.m_removed_N_mg / run.m0_N_mg * 100.0

            unmeasured = [
                s
                for s in run.samples
                if s.time_min <= run.duration_min
                and (s.actual_vol_uL or 0.0) > 0
                and s.conc_clamped_mgN_L is None
            ]
            run.unmeasured_color_samples_count = len(unmeasured)
            run.unmeasured_color_samples_mL = sum((s.actual_vol_uL or 0.0) for s in unmeasured) / 1000.0

        return WorkbookDataset(
            xlsx_path=xlsx_path,
            cal_slope_k=cal_k,
            cal_intercept_b=cal_b,
            cal_r2=cal_r2,
            cal_source=cal_source,
            runs=runs,
        )
    finally:
        wb_f.close()
        wb_v.close()


@dataclass
class PlrSeries:
    run_id: str
    seg_id: str
    plr_file: str
    timestamps: list[str]
    time_min: np.ndarray
    current_mA: np.ndarray
    cond_uS_cm: np.ndarray
    charge_C: np.ndarray


def load_plr_csv(csv_path: Path) -> PlrSeries:
    if not csv_path.exists():
        raise FileNotFoundError(f"未找到 PLR CSV 文件: {csv_path}")
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(f"PLR CSV 为空: {csv_path}")
    if any(
        r["RunID"] != csv_path.stem or r["SegID"] != rows[0]["SegID"] or float(r["相对时间_min"]) != i / 2
        for i, r in enumerate(rows)
    ):
        raise ValueError(f"{csv_path.name} 批次不一致或 30 s 记录缺失，停止连线")
    return PlrSeries(
        run_id=rows[0]["RunID"].strip(),
        seg_id=rows[0]["SegID"].strip(),
        plr_file=rows[0]["PLR文件名"].strip(),
        timestamps=[r["时间戳"].strip() for r in rows],
        time_min=np.array([float(r["相对时间_min"]) for r in rows], dtype=float),
        current_mA=np.array([float(r["FCDI电流_mA_待电源校验"]) for r in rows], dtype=float),
        cond_uS_cm=np.array([float(r["FCDI电导率_uS_cm"]) for r in rows], dtype=float),
        charge_C=np.array([float(r["累计电荷量_C"]) for r in rows], dtype=float),
    )


def _thesis_rc_overrides() -> dict[str, Any]:
    """中英文混排与 TrueType 嵌入设置。"""
    return {
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial Unicode MS", "PingFang HK", "Heiti TC", "DejaVu Sans"],
        "mathtext.fontset": "dejavusans",
        "axes.unicode_minus": False,
        "text.color": INK,
        "axes.labelcolor": INK,
        "axes.edgecolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "path.simplify": False,
        "font.size": 8.6,
        "axes.labelsize": 9.2,
        "axes.titlesize": 9.6,
        "axes.titleweight": "bold",
        "xtick.labelsize": 8.2,
        "ytick.labelsize": 8.2,
        "legend.fontsize": 8.0,
        "legend.frameon": False,
        "axes.linewidth": 0.8,
        "xtick.major.width": 0.8,
        "ytick.major.width": 0.8,
        "xtick.major.size": 3.2,
        "ytick.major.size": 3.2,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
    }


def write_nh4_csv(a01, out_dir):
    # 写出图2 氨氮与质量账配套源数据 CSV
    nh4_csv = out_dir / "fig2_nh4_kinetics_and_mass_balance_data.csv"
    nh4_rows: list[dict[str, Any]] = []
    if not a01.c0_mgN_L or a01.ct_mgN_L is None or a01.rm_pct is None:
        raise ValueError("A01 缺少有效的初始或终点数据，无法绘制质量平衡图")
    for s in a01.samples:
        rc_point = (
            (a01.c0_mgN_L - s.conc_clamped_mgN_L) / a01.c0_mgN_L * 100.0
            if s.conc_clamped_mgN_L is not None
            else None
        )
        nh4_rows.append(
            {
                "RunID": a01.run_id,
                "sample_id": s.sample_id,
                "time_min": s.time_min,
                "actual_vol_uL": "" if s.actual_vol_uL is None else f"{s.actual_vol_uL:.0f}",
                "aliquot_vol_uL": "" if s.aliquot_vol_uL is None else f"{s.aliquot_vol_uL:.0f}",
                "dilution_D": "" if s.dilution_D is None else f"{s.dilution_D:.1f}",
                "absorbance_A": "" if s.absorbance_A is None else f"{s.absorbance_A:.4f}",
                "final_vol_mL": s.final_vol_mL,
                "blank_override_A0": s.blank_override_A0,
                "cumulative_sample_mL": s.cum_sampled_mL,
                "blank_mean_A0": "" if a01.blank_mean_A0 is None else f"{a01.blank_mean_A0:.5f}",
                "delta_A": "" if s.delta_A is None else f"{s.delta_A:.5f}",
                "conc_raw_mgN_L": "" if s.conc_raw_mgN_L is None else f"{s.conc_raw_mgN_L:.4f}",
                "conc_clamped_mgN_L": "" if s.conc_clamped_mgN_L is None else f"{s.conc_clamped_mgN_L:.4f}",
                "apparent_removal_Rc_pct": "" if rc_point is None else f"{rc_point:.2f}",
                "sampled_N_mg": "" if s.sampled_N_mg is None else f"{s.sampled_N_mg:.6f}",
                "point_status": (
                    "clamped_below_intercept"
                    if s.clamped_to_zero
                    else (
                        "colorimetric_measured"
                        if s.conc_clamped_mgN_L is not None
                        else "conductivity_only_no_colorimetry"
                    )
                ),
            }
        )
    with nh4_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(nh4_rows[0].keys()))
        writer.writeheader()
        writer.writerows(nh4_rows)

    return nh4_csv


def export(fig, stem, sources, table, **notes):
    """先确认 PNG 完全不透明，再无损去掉冗余 alpha 通道。"""
    base = HERE / stem
    provenance = dict(
        figure_id=stem,
        raw_data_sources=[str(p) for p in sources],
        sha256={
            str(p): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in [*sources, table, Path(__file__).resolve()]
        },
        derived_table=str(table),
        **notes,
    )
    report = export_figure(
        fig,
        base,
        formats=["pdf", "svg"],
        dpi=600,
        bbox_inches=None,
        font_mode="truetype",
        overwrite=True,
        provenance=provenance,
    )
    report["outputs"].insert(0, dict(format="png", kind="raster", path=str(base.with_suffix(".png"))))
    report["settings"]["formats"].insert(0, "png")
    # PNG 的 pHYs 只接受整数像素/米。向上取整并按整像素画布直接渲染，
    # 使写入密度和原定图幅下的有效分辨率均不低于 600 dpi。
    dpi = math.ceil(600 / 0.0254) * 0.0254
    pixels = np.ceil(fig.get_size_inches() * dpi)
    fig.set_size_inches((pixels + 0.001) / dpi)
    with tempfile.TemporaryDirectory(dir=HERE) as folder:
        for item in report["outputs"]:
            path = Path(item["path"])
            if item["format"] == "png":
                rgb = Path(folder) / path.name
                rgba = Path(folder) / "render.png"
                with mpl.rc_context({"savefig.bbox": None}):
                    fig.savefig(rgba, dpi=dpi, facecolor="white", transparent=False)
                with Image.open(rgba) as im:
                    if im.size != tuple(pixels):
                        raise ValueError(im.size)
                    if im.convert("RGBA").getchannel("A").getextrema() != (255, 255):
                        raise ValueError("PNG 含透明像素")
                    im.convert("RGB").save(rgb, dpi=(dpi, dpi))
                os.replace(rgb, path)
            path.chmod(0o644)
            item["size_bytes"] = path.stat().st_size
        plt.close(fig)
        report["settings"].update(png_mode="RGB", png_dpi=dpi)
        manifest = base.with_suffix(".export.json")
        tmp = Path(folder) / manifest.name
        tmp.write_text(
            json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8"
        )
        tmp.chmod(0o644)
        os.replace(tmp, manifest)
    table.chmod(0o644)
    print(manifest)


def legend(fig, runs, y):
    handles = []
    for key, style in RUN_STYLES.items():
        r = runs[key]
        role = " 开路" if r.voltage_V == 0 else (" 重复" if key == "A01R1" else "")
        label = f"{key}  {r.voltage_V:g} V{role}（{r.date_str[5:]}）"
        handles.append(
            Line2D(
                [],
                [],
                **style,
                label=label,
                markersize=5,
                markeredgecolor="white",
                markeredgewidth=0.6,
                linewidth=1.6,
            )
        )
    fig.legend(
        handles=handles,
        loc="center",
        bbox_to_anchor=(0.535, y),
        ncol=3,
        handlelength=2.5,
        columnspacing=1.6,
        handletextpad=0.6,
    )


def setup(ax, title, limit, plr=False):
    ax.set_title(title, loc="left", pad=7)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=GRID_GRAY, lw=0.55)
    ax.set_xlim(-4, limit + 5)
    ax.set_xticks(np.arange(0, limit + 1, 20 if limit <= 120 else 30))
    ax.set_xlabel(("记录段相对时间" if plr else "运行时间") + " $t$ (min)")


def build_figure1(dataset):
    fig, (left, right) = plt.subplots(1, 2, figsize=(176 / 25.4, 86 / 25.4))
    fig.subplots_adjust(left=0.087, right=0.978, top=0.79, bottom=0.24, wspace=0.26)
    runs = dataset.runs
    limit = max(r.duration_min for r in runs.values())
    setup(left, "(a) 进水电导率", limit)
    setup(right, "(b) 归一化进水电导率", limit)
    legend(fig, runs, 0.939)
    left.set_ylabel(r"进水电导率 $\kappa$ ($\mu$S·cm⁻¹)")
    right.set_ylabel(r"相对电导率 $\kappa/\kappa_0$")
    rows, missing = [], []
    for rid, style in RUN_STYLES.items():
        r = runs[rid]
        points = [s for s in r.samples if s.time_min <= r.duration_min]
        ts = np.array([s.time_min for s in points])
        y = np.array([s.feed_cond_uS_cm for s in points], dtype=float)
        if ts[0] != 0 or not y[0] > 0:
            raise ValueError(f"{rid} 缺少初始电导率")
        ratios = y / y[0]
        for p, k, ratio in zip(points, y, ratios):
            absent = np.isnan(k)
            if absent:
                missing.append(f"{rid} 在 {p.time_min:g} min 未记录电导率")
            rows.append(
                [
                    rid,
                    r.date_str,
                    r.voltage_V,
                    p.sample_id,
                    p.time_min,
                    "" if absent else k,
                    "" if absent else ratio,
                    "" if absent else 100 * (1 - ratio),
                    "missing_unrecorded" if absent else "observed",
                ]
            )
        # NaN 保留曲线缺口，重复批以虚线连接实测点。
        for ax, vals in [(left, y), (right, ratios)]:
            ax.plot(
                ts,
                vals,
                **style,
                linewidth=1.6,
                markersize=5.2,
                markeredgecolor="white",
                markeredgewidth=0.6,
            )
        j = np.flatnonzero(np.isfinite(y))[-1]
        color = DARK_GREEN if rid == "A01R1" else style["color"]
        for ax, v, txt in [(left, y[j], f"{y[j]:g}"), (right, ratios[j], f"{ratios[j]:.3f}")]:
            offset = {"A01": (-72, 2), "A01R1": (-25, 16), "A02": (12, 14)}[rid]
            ax.annotate(
                txt,
                (ts[j], v),
                xytext=offset,
                textcoords="offset points",
                ha="center",
                va="center",
                color=color,
                fontsize=8,
                arrowprops=dict(arrowstyle="-", color=color, lw=0.65, shrinkB=3),
            )
    left.set_ylim(0, max(320, left.get_ylim()[1]))
    right.set_ylim(0, max(1.1, right.get_ylim()[1]))
    conditions = {(r.carbon_wt_pct, r.v0_mL, r.slurry_vol_mL) for r in runs.values()}
    if len(conditions) != 1:
        raise ValueError("各批次共同工况已改变")
    carbon, v, slurry = conditions.pop()
    repeat = "、".join(f"{s.time_min:g}" for s in runs["A01R1"].samples if s.feed_cond_uS_cm is not None)
    note = "。".join(missing)
    fig.text(
        0.087,
        0.035,
        f"各批次碳负载均为 {carbon:g} wt%，进水体积 {v:g} mL，电极浆料体积 {slurry:g} mL。电导率按各批次初值归一化。\n"
        + (note + "。" if note else "")
        + f"A01R1 仅在 {repeat} min 测量，虚线连接实测点。",
        fontsize=7.4,
        linespacing=1.45,
    )
    stem = "fig1_desalination_conductivity_comparison"
    table = HERE / (stem + "_data.csv")
    with table.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            "RunID date voltage_V sample_id time_min feed_cond_uS_cm k_over_k0 conductivity_drop_pct status".split()
        )
        writer.writerows(rows)
    export(
        fig,
        stem,
        [dataset.xlsx_path],
        table,
        missing=missing,
        transformations=["Samples!J vs B", "k(t)/k(0) per run", "100*(1-k(t)/k(0))"],
        uncertainty="Individual runs, no averaging or interpolation of missing measurements.",
    )


def build_figure2(ds):
    r = ds.runs["A01"]
    table = write_nh4_csv(r, HERE)
    files = [DEFAULT_PLR_DIR / (rid + ".csv") for rid in RUN_STYLES]
    series = {p.stem: load_plr_csv(p) for p in files}
    end = r.duration_min
    for key, item in series.items():
        if ds.runs[key].duration_min != end or end not in item.time_min:
            raise ValueError(f"{key} 缺失共同评价终点或运行时长已改变")
    fig, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(176 / 25.4, 158 / 25.4))
    fig.subplots_adjust(left=0.09, right=0.978, top=0.94, bottom=0.205, hspace=0.43, wspace=0.32)
    setup(a, f"(a) A01 进水氨氮浓度（{r.voltage_V:g} V）", end)
    a.set_ylabel(r"氨氮浓度 $C_t$ (mg N·L⁻¹)")
    pts = [p for p in r.samples if p.time_min <= end]
    absent = [p for p in pts if p.conc_clamped_mgN_L is None]
    clamped = [p for p in pts if p.clamped_to_zero]
    xs = [p.time_min for p in pts]
    ys = np.array([p.conc_clamped_mgN_L for p in pts], dtype=float)
    a.plot(xs, ys, color=BLUE, lw=1.35)
    for p, y in zip(pts, ys):
        if np.isnan(y):
            continue
        a.plot(
            p.time_min,
            y,
            "o",
            ms=6.2,
            mfc="white" if p.clamped_to_zero else BLUE,
            mec=BLUE if p.clamped_to_zero else "white",
            mew=1.2 if p.clamped_to_zero else 0.6,
        )
        offset = (6, 2) if p.time_min == 0 else ((-6, 10) if p.time_min == end else (0, 10))
        a.annotate(
            f"{y:.2f}",
            (p.time_min, y),
            xytext=offset,
            textcoords="offset points",
            color=BLUE,
            ha="left" if p.time_min == 0 else ("right" if p.time_min == end else "center"),
            fontsize=8,
        )
    a.set_ylim(-0.9, max(20, np.nanmax(ys) * 1.18))
    a.set_yticks(np.arange(0, a.get_ylim()[1] + 0.01, 4))
    sign = "−" if ds.cal_intercept_b < 0 else "+"
    fit_label = "R² 未提供" if ds.cal_r2 is None else f"R² = {ds.cal_r2:g}"
    a.text(
        0.965,
        0.94,
        f"ΔA = {ds.cal_slope_k:g}x {sign} {abs(ds.cal_intercept_b):g}\n"
        f"{fit_label}    空白均值 {r.blank_mean_A0:.5f}\n"
        f"浓度降幅 {r.rc_pct:.2f}%",
        transform=a.transAxes,
        ha="right",
        va="top",
        linespacing=1.55,
        fontsize=7.6,
    )
    if absent:
        times = "、".join(f"{p.time_min:g}" for p in absent)
        a.text(0.965, 0.49, f"{times} min 未显色", transform=a.transAxes, ha="right", fontsize=7.4)
    if clamped:
        a.text(
            0.965, 0.36, "空心点表示计算值小于零，按零计", transform=a.transAxes, ha="right", fontsize=7.4
        )

    b.set_title(f"(b) A01 氨氮质量平衡（{end:g} min）", loc="left", pad=7)
    masses = [r.m0_N_mg, r.m_removed_N_mg, r.m_sampled_N_mg, r.m_res_N_mg]
    b.set_axisbelow(True)
    b.grid(axis="x", color=GRID_GRAY, lw=0.55)
    bars = b.barh(
        [3, 2, 1, 0], masses, height=0.49, color=[INK, BLUE, GREEN, "white"], edgecolor=INK, lw=0.6
    )
    b.set_yticks([3, 2, 1, 0], ["初始氨氮", "质量差额", "已测样品", "终点余液"], fontsize=7.8)
    for bar, m in zip(bars, masses):
        inside = m > r.m0_N_mg * 0.6
        b.text(
            m + (-0.03 if inside else 0.02) * r.m0_N_mg,
            bar.get_y() + bar.get_height() / 2,
            f"{m:.4f}  ({m / r.m0_N_mg:.2%})",
            ha="right" if inside else "left",
            va="center",
            color="white" if inside else INK,
            fontsize=7.6,
        )
    b.set_xlabel("氨氮质量 $m$ (mg N)")
    b.set_xlim(0, max(masses) * 1.12)
    b.set_ylim(-0.6, 3.6)

    setup(c, f"(c) 记录仪电流（前 {end:g} min）", end, True)
    last = max(p.time_min[-1] for p in series.values())
    setup(d, "(d) 各记录段的累计电荷量", last, True)
    c.set_ylabel("电流 $I$ (mA)")
    d.set_ylabel("累计电荷量 $Q$ (C)")
    d.axvspan(end, last, color="#F3F4F6", zorder=0)
    d.axvline(end, color=INK, lw=0.8, ls=":")
    ins = c.inset_axes([0.39, 0.35, 0.56, 0.40])
    ins.set_facecolor("#FAFAF9")
    ins.tick_params(labelsize=6.7, length=2.2)
    ins.set_xticks([20, 60, 100])
    ins.set_xlim(10, end)
    ins.set_title(f"局部放大（10–{end:g} min）", fontsize=7.1, pad=3)
    peaks, charges = [], {}
    for key, p in series.items():
        mask = p.time_min <= end
        style = RUN_STYLES[key]
        t, y = p.time_min[mask], p.current_mA[mask]
        peaks.append(max(y))
        c.plot(
            t,
            y,
            **style,
            lw=1.4,
            markevery=40,
            markersize=4.6,
            markeredgewidth=0.5,
            markeredgecolor="white",
        )
        ins.plot(t[t >= 10], y[t >= 10], **style, lw=1.15, markevery=[len(t[t >= 10]) // 2], markersize=3.5)
        d.plot(
            p.time_min,
            p.charge_C,
            **style,
            lw=1.5,
            markevery=48,
            markersize=4.8,
            markeredgewidth=0.5,
            markeredgecolor="white",
        )
        q = float(p.charge_C[mask][-1])
        charges[key] = dict(
            Q_window_C=q,
            Q_full_C=float(p.charge_C[-1]),
            duration_min=float(p.time_min[-1]),
            n=len(p.time_min),
            start=p.timestamps[0],
            end=p.timestamps[-1],
        )
        offset = {"A01": (-14, 0), "A01R1": (-8, -41), "A02": (-14, 9)}[key]
        color = DARK_GREEN if key == "A01R1" else style["color"]
        d.annotate(
            f"{key}  {q:.2f} C",
            (end, q),
            xytext=offset,
            textcoords="offset points",
            ha="right",
            color=color,
            fontsize=7.4,
            arrowprops=dict(arrowstyle="-", color=color, lw=0.7, shrinkB=3),
        )
    p = series["A01"]
    c.set_ylim(-1.2, max(peaks) * 1.14)
    c.annotate(
        f"A01 初始电流 {p.current_mA[0]:.2f} mA",
        (0, p.current_mA[0]),
        xytext=(20, 0),
        textcoords="offset points",
        va="center",
        color=BLUE,
        fontsize=7.6,
        arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.75),
    )
    d.set_ylim(-1.3, max(max(p.charge_C) for p in series.values()) * 1.13)
    p = series["A01R1"]
    d.text(
        (end + last) / 2,
        d.get_ylim()[1] * 0.82,
        f"A01R1\n延长 {last - end:g} min",
        ha="center",
        va="top",
        fontsize=7.1,
    )
    d.annotate(
        f"{p.charge_C[-1]:.2f} C",
        (p.time_min[-1], p.charge_C[-1]),
        xytext=(0, -17),
        textcoords="offset points",
        ha="right",
        color=DARK_GREEN,
        fontsize=7.2,
    )
    legend(fig, ds.runs, 0.114)
    note = (
        f"标曲中 x 为显色液氨氮浓度（mg N/L）。累计取样 {r.total_sampled_mL:g} mL，终点余液 {r.vt_mL:g} mL。\n"
        f"未显色样品共 {r.unmeasured_color_samples_mL:g} mL，其氨氮质量未扣除，按差额估算的去除率可能偏高。\n"
        f"电流和电荷按 CH1 的 0–100 mA 量程计算，变送器倍率待核。灰色区为 {end:g} min 以后的记录。"
    )
    fig.text(0.09, 0.017, note, fontsize=7.15, linespacing=1.42)
    export(
        fig,
        "fig2_NH4_removal_and_electrical_response",
        [ds.xlsx_path, *files],
        table,
        calibration=dict(
            k=ds.cal_slope_k,
            b=ds.cal_intercept_b,
            r2=ds.cal_r2,
            source=ds.cal_source,
            blank_mean=r.blank_mean_A0,
            blank_readings=[r.blank1, r.blank2],
            clamped_raw_mgN_L={str(p.time_min): p.conc_raw_mgN_L for p in clamped},
        ),
        mass_balance_A01=dict(
            V0_mL=r.v0_mL,
            Vt_mL=r.vt_mL,
            total_sampled_mL=r.total_sampled_mL,
            unmeasured_mL=r.unmeasured_color_samples_mL,
            initial_N_mg=masses[0],
            difference_including_unmeasured_N_mg=masses[1],
            sampled_N_measured_mg=masses[2],
            residual_N_mg=masses[3],
            Rc_pct=r.rc_pct,
            Rm_estimate_pct=r.rm_pct,
        ),
        missing_colorimetry_min=[p.time_min for p in absent],
        window_min=end,
        PLR=charges,
        transformations=[
            "MAX(0, (A - blank - b) / k * D)",
            "CH1 recorder scale, gain unverified",
            "30 s trapezoidal charge from PLR CSV; CH2 excluded",
        ],
    )


def build_pilot_1221():
    """12.21 通电记录与两批手工取样采用各自的时间基准。"""
    path = DEFAULT_PLR_DIR / "P02.csv"
    rec = load_plr_csv(path)
    if rec.seg_id != "20261221_1405" or len(rec.time_min) != 131:
        raise ValueError("12.21 记录段已改变，请复核窗口")
    wb = openpyxl.load_workbook(DEFAULT_XLSX, read_only=True, data_only=True)
    try:
        rows = list(wb["采样明细_Samples"].iter_rows(min_row=38, max_row=49, values_only=True))
    finally:
        wb.close()
    fig, (a,b) = plt.subplots(1, 2, figsize=(176/25.4, 96/25.4))
    fig.subplots_adjust(left=.085, right=.973, top=.83, bottom=.275, wspace=.32)
    fig.text(.085,.935,"补洗前纯水配浆预实验",fontsize=12,weight="bold",color=INK)
    for ax in (a,b):
        ax.set_axisbelow(True)
        ax.grid(axis="y",color=GRID_GRAY,lw=.55)
    a.set_title("(a) 12 月 21 日通电记录",loc="left",pad=8)
    a.plot(rec.time_min,rec.current_mA,color=BLUE,lw=1.5)
    a.axvspan(60,65,color="#EEF1F5")
    a.set(xlim=(-1,66),ylim=(0,6.3),xticks=[0,15,30,45,60],yticks=[0,2,4,6],
          xlabel="自首个通电记录起 (min)",ylabel="CH1 示值 (mA)")
    for i,off in [(0,(6,-3)),(20,(1,9)),(120,(-23,-14))]:
        xy=rec.time_min[i],rec.current_mA[i]
        a.plot(*xy,"o",color=BLUE,ms=4)
        a.annotate(f"{xy[1]:.2f}",xy,xytext=off,textcoords="offset points",color=BLUE,fontsize=8)
    a.text(.89,.87, f"前 60 min   {rec.charge_C[120]:.2f} C\n全段 65 min   {rec.charge_C[-1]:.2f} C",
           transform=a.transAxes,ha="right",va="top",linespacing=1.6,color=INK,fontsize=8)
    b.set_title("(b) 进水氨氮浓度降幅",loc="left",pad=8)
    for rid,label,color,marker in [("P02","P02   1.2 V",BLUE,"o"),("P03","P03   开路",DARK_GREEN,"s")]:
        points=[(r[1],r[12]) for r in rows if r[0]==rid and r[1]>=0]
        if [t for t,c in points]!=[0,15,30,45,60] or not points[0][1]:
            raise ValueError(rid)
        rates=[100*(1-c/points[0][1]) if c is not None else np.nan for t,c in points]
        b.plot([t for t,c in points],rates,marker=marker,color=color,label=label,
               lw=1.25,ms=4.8 if rid=="P02" else 6.5,mfc=color if rid=="P02" else "none")
        for i in (2,4):
            b.annotate(f"{rates[i]:.1f}%",(points[i][0],rates[i]),xytext=(0,8 if rid=="P02" else -14),
                       textcoords="offset points",color=color,ha="center",fontsize=8)
    b.set(xlim=(-3,69),ylim=(-3,65),xticks=[0,15,30,45,60],yticks=[0,15,30,45,60],
          xlabel="自各批采样零时起 (min)",ylabel="相对零时的浓度降幅 (%)")
    b.legend(loc="upper left",fontsize=8)
    fig.text(.085,.05,"左图从 14:05:18 起算，灰区为 60 min 之后。CH1 倍率待核，电荷量为暂估值。\n"
             "该段暂关联 P02，采样零时钟点未知。右图按各批零时浓度计算，P03 在 15、45 min 缺测。",fontsize=7.6,linespacing=1.55)
    export(fig,"PLR_261221_P02_P03",[DEFAULT_XLSX,RAW_ROOT.parent/"PLR"/rec.plr_file],path,
           segment=rec.seg_id, association="provisional", samples="采样明细_Samples!A38:M49",
           transformations=["CH1 recorder scale, trapezoidal charge, 30 s", "100*(1-Ct/C0), no interpolation"])


if __name__ == "__main__":
    warnings.filterwarnings("error", message="Glyph .* missing from font.*")
    if sys.argv[1:] == ["--pilot-1221"]:
        with style_context("default", palette_name="okabe_ito_on_white"), mpl.rc_context(_thesis_rc_overrides()):
            build_pilot_1221()
        sys.exit(0)
    dataset = load_workbook_data(DEFAULT_XLSX)
    print(DEFAULT_XLSX, DEFAULT_PLR_DIR)
    with (
        style_context("default", palette_name="okabe_ito_on_white"),
        mpl.rc_context(_thesis_rc_overrides()),
    ):
        build_figure1(dataset)
        build_figure2(dataset)
