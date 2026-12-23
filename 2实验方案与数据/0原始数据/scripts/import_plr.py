#!/usr/bin/env python3
"""
Idempotent PLR-to-Excel & CSV importer for FCDI experiments.

Safety & zero-clobber guarantees:
  1. Never modifies user-maintained sheets (`标曲与质控_QC`, `批次台账_Runs`, `采样明细_Samples`).
  2. Checks active file locks via `lsof` + lockfiles before writing Excel.
  3. Always creates a timestamped backup in `<xlsx_dir>/backups/` before saving.
  4. Writes atomically via temporary file + `os.replace`.
  5. Idempotent upsert keyed by stable `SegID` (`YYYYMMDD_HHMM`): re-running produces
     zero duplicate rows in `PLR_段汇总_Summary` and `PLR_明细_Raw`.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

# Allow running from any working directory
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from plr_parser import (  # noqa: E402
    PLRRecord,
    PLRSegment,
    detect_active_segments,
    export_segment_csv,
    extract_window_segment,
    load_plr_directory,
    naive_dt_to_ts,
    parse_iso_date_to_ts,
)

WORKSPACE_ROOT = SCRIPT_DIR.parents[2]
DEFAULT_PLR_DIR = WORKSPACE_ROOT / "2实验方案与数据" / "PLR"
DEFAULT_XLSX = WORKSPACE_ROOT / "2实验方案与数据" / "0原始数据" / "原始录入" / "实验记录录入表.xlsx"
DEFAULT_CSV_DIR = WORKSPACE_ROOT / "2实验方案与数据" / "0原始数据" / "PLR_CSV"
DEFAULT_MAP_FILE = SCRIPT_DIR / "plr_run_map.json"

SUMMARY_SHEET = "PLR_段汇总_Summary"
RAW_SHEET = "PLR_明细_Raw"
RUNS_SHEET = "批次台账_Runs"

SUMMARY_TITLE = "【脚本自动导入，请勿手动修改】PLR 连续记录段汇总（由 import_plr.py 按 SegID 幂等更新，供 批次台账_Runs 自动索引）"
SUMMARY_HEADERS = [
    "RunID",
    "PLR文件名",
    "段序号_SegID",
    "开始时间",
    "结束时间",
    "时长_min",
    "采样间隔_s",
    "有效点数",
    "FCDI电导率_起点_uS_cm",
    "FCDI电导率_终点_uS_cm",
    "FCDI电导率_最小_uS_cm",
    "FCDI电导率_最大_uS_cm",
    "FCDI电流_起点_mA",
    "FCDI电流_终点_mA",
    "FCDI电流_均值_mA",
    "FCDI电流_最大_mA",
    "累计电荷量_C",
    "标定状态",
    "导入时间",
    "备注",
]

RAW_TITLE = "【脚本自动导入，请勿手动修改】PLR 原始时间序列明细（30 s 间隔，保留 uint16 原值与工程换算值）"
RAW_HEADERS = [
    "RunID",
    "PLR文件名",
    "段序号_SegID",
    "时间戳",
    "相对时间_min",
    "FCDI电导率_raw",
    "FCDI电流_raw",
    "FCDI电导率_uS_cm",
    "FCDI电流_mA_待校验",
    "备注/页号",
]


@dataclass
class RunMeta:
    run_id: str
    run_date: Optional[dt.date]
    start_dt: Optional[dt.datetime]
    end_dt: Optional[dt.datetime]
    nominal_min: Optional[float]
    voltage_v: Optional[float]
    is_open_circuit: bool
    plr_file_hint: str
    observed_min: Optional[float] = None


def _parse_date(val: Any) -> Optional[dt.date]:
    if val is None or val == "":
        return None
    if isinstance(val, dt.datetime):
        return val.date()
    if isinstance(val, dt.date):
        return val
    s = str(val).strip().replace(".", "-").replace("/", "-")
    m = re.match(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return None


def _parse_dt(val: Any, fallback_date: Optional[dt.date]) -> Optional[dt.datetime]:
    if val is None or val == "":
        return None
    if isinstance(val, dt.datetime):
        # Excel time-only values sometimes come through as 1899-12-30/31
        if val.year <= 1900 and fallback_date is not None:
            return dt.datetime.combine(fallback_date, val.time())
        return val.replace(tzinfo=None)
    if isinstance(val, dt.time):
        if fallback_date is None:
            return None
        return dt.datetime.combine(fallback_date, val)
    if isinstance(val, (int, float)) and 0 <= float(val) < 1.0 and fallback_date is not None:
        secs = int(round(float(val) * 86400))
        return dt.datetime.combine(fallback_date, dt.time(0, 0)) + dt.timedelta(seconds=secs)
    s = str(val).strip()
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y/%m/%d %H:%M:%S", "%Y/%m/%d %H:%M"):
        try:
            return dt.datetime.strptime(s, fmt)
        except ValueError:
            pass
    m = re.match(r"^(\d{1,2}):(\d{2})(?::(\d{2}))?$", s)
    if m and fallback_date is not None:
        return dt.datetime(
            fallback_date.year,
            fallback_date.month,
            fallback_date.day,
            int(m.group(1)),
            int(m.group(2)),
            int(m.group(3) or 0),
        )
    return None


def read_runs_metadata(xlsx_path: Path) -> List[RunMeta]:
    """Read `批次台账_Runs` read-only using header-name lookup."""
    if not xlsx_path.is_file():
        return []
    wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    try:
        if RUNS_SHEET not in wb.sheetnames:
            return []
        # 未登记停机时间时，开路段只截取至最后一个有手测值的采样点。
        observed = {}
        if "采样明细_Samples" in wb.sheetnames:
            for row in wb["采样明细_Samples"].iter_rows(min_row=4, max_col=10, values_only=True):
                key, minute = row[:2]
                if key and isinstance(minute, (int, float)) and any(
                    isinstance(row[k], (float, int)) for k in (7, 9)
                ):
                    observed[key] = max(observed.get(key, 0), minute)
        ws = wb[RUNS_SHEET]
        rows = list(ws.iter_rows(min_row=3, max_row=100, values_only=True))
    finally:
        wb.close()

    if not rows:
        return []
    headers = [str(c).strip() if c is not None else "" for c in rows[0]]
    col_idx = {h: i for i, h in enumerate(headers) if h}

    def get_val(row: Sequence[Any], *names: str) -> Any:
        for n in names:
            if n in col_idx and col_idx[n] < len(row):
                return row[col_idx[n]]
        return None

    out: List[RunMeta] = []
    for row in rows[1:]:
        rid = get_val(row, "RunID")
        if rid is None or str(rid).strip() == "":
            continue
        rid_str = str(rid).strip()
        rdate = _parse_date(get_val(row, "日期"))
        sdt = _parse_dt(get_val(row, "开始时间"), rdate)
        edt = _parse_dt(get_val(row, "结束时间"), rdate)
        if sdt and edt and edt < sdt:
            edt += dt.timedelta(days=1)

        nom_raw = get_val(row, "运行时长_min")
        nom_min: Optional[float] = None
        if isinstance(nom_raw, (int, float)):
            nom_min = float(nom_raw)
        elif sdt and edt:
            nom_min = (edt - sdt).total_seconds() / 60.0

        v_raw = get_val(row, "电压_V")
        v_num: Optional[float] = None
        is_oc = False
        if isinstance(v_raw, (int, float)):
            v_num = float(v_raw)
            if abs(v_num) < 1e-9:
                is_oc = True
        elif isinstance(v_raw, str):
            if "开路" in v_raw or "OC" in v_raw.upper():
                is_oc = True
            else:
                try:
                    v_num = float(v_raw.replace("V", "").strip())
                    if abs(v_num) < 1e-9:
                        is_oc = True
                except ValueError:
                    pass
        remark_raw = str(get_val(row, "状态/备注") or "")
        if "开路" in remark_raw and (v_num is None or abs(v_num) < 1e-9):
            is_oc = True

        plr_hint = str(get_val(row, "PLR文件") or "").strip()
        out.append(
            RunMeta(
                run_id=rid_str,
                run_date=rdate,
                start_dt=sdt,
                end_dt=edt,
                nominal_min=nom_min,
                voltage_v=v_num,
                is_open_circuit=is_oc,
                plr_file_hint=plr_hint,
                observed_min=observed.get(rid_str),
            )
        )
    return out


def load_run_map(map_file: Path) -> Dict[str, str]:
    if not map_file.is_file():
        return {}
    try:
        data = json.loads(map_file.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return {str(k): str(v) for k, v in data.items()}
    except Exception:
        pass
    return {}


def save_run_map(map_file: Path, mapping: Dict[str, str]) -> None:
    map_file.parent.mkdir(parents=True, exist_ok=True)
    map_file.write_text(
        json.dumps(dict(sorted(mapping.items())), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def match_and_enrich_segments(
    active_segments: List[PLRSegment],
    all_records: Sequence[PLRRecord],
    runs: Sequence[RunMeta],
    manual_map: Dict[str, str],
    ch1_gain: float = 1.0,
    gain_verified: bool = False,
    tolerance_min: float = 30.0,
) -> List[PLRSegment]:
    """
    Assign RunIDs to active segments and extract open-circuit windows for 0V runs.
    """
    matched_run_ids: set[str] = set()
    tol_s = int(tolerance_min * 60)
    run_by_id = {r.run_id: r for r in runs}

    # 1. Assign RunID to active segments (manual override first, then timestamp overlap)
    for seg in active_segments:
        if seg.seg_id in manual_map:
            seg.run_id = manual_map[seg.seg_id]
            run = run_by_id.get(seg.run_id)
            if run and not run.start_dt:
                seg.extra_notes.append("暂关联，台账缺零时钟点。全段统计，勿等同名义实验窗口")
            matched_run_ids.add(seg.run_id)
            continue

        best_run: Optional[RunMeta] = None
        best_score = -1
        for run in runs:
            if run.is_open_circuit or not run.start_dt or not run.end_dt:
                continue
            r0 = naive_dt_to_ts(run.start_dt)
            r1 = naive_dt_to_ts(run.end_dt)
            overlap = min(seg.end_ts, r1 + tol_s) - max(seg.start_ts, r0 - tol_s)
            start_diff = abs(seg.start_ts - r0)
            if overlap > 0 and start_diff <= tol_s:
                score = overlap - start_diff
                if score > best_score:
                    best_score = score
                    best_run = run

        if best_run is not None:
            seg.run_id = best_run.run_id
            matched_run_ids.add(best_run.run_id)
        else:
            seg.run_id = f"待关联_{seg.seg_id}"

    # Annotate segments whose active duration extends >5 min beyond nominal run duration
    for seg in active_segments:
        rm = run_by_id.get(seg.run_id)
        if rm and rm.nominal_min and seg.duration_min > rm.nominal_min + 5.0:
            w = seg.window_stats(max_rel_min=rm.nominal_min)
            if w:
                seg.extra_notes.append(
                    f"前{rm.nominal_min:g}min均值{w['ch1_mean']:.2f}mA/Q={w['charge_c']:.2f}C；"
                    f"超期继续通电至{seg.end_dt.strftime('%H:%M')}"
                )

    # 2. Extract open-circuit (0 V) runs by their recorded start..end window
    final_segments: List[PLRSegment] = list(active_segments)
    if all_records:
        rec_min_ts = all_records[0].timestamp_s
        rec_max_ts = all_records[-1].timestamp_s
        for run in runs:
            if not run.is_open_circuit or run.run_id in matched_run_ids:
                continue
            if not run.start_dt or not (run.end_dt or run.observed_min):
                continue
            end = run.end_dt or run.start_dt + dt.timedelta(minutes=run.observed_min)
            r0 = naive_dt_to_ts(run.start_dt)
            r1 = naive_dt_to_ts(end)
            if r0 < rec_min_ts or r1 > rec_max_ts:
                continue
            oc_seg = extract_window_segment(
                records=all_records,
                start_dt=run.start_dt,
                end_dt=end,
                run_id=run.run_id,
                mode="WINDOW_OC",
                ch1_gain=ch1_gain,
                gain_verified=gain_verified,
            )
            if oc_seg is not None:
                if not run.end_dt:
                    oc_seg.extra_notes.append("仅截至末次有效采样，实际停机时间未知")
                final_segments.append(oc_seg)

    final_segments.sort(key=lambda s: s.start_ts)
    return final_segments


def check_workbook_locks(xlsx_path: Path, ignore_lock: bool = False) -> Optional[str]:
    """
    Check if `xlsx_path` is actively held open by another process.
    Returns an error message if unsafe to write, or None if safe.
    Office may close its descriptor while the document remains open.
    """
    if not xlsx_path.exists():
        return None

    # 1. Check live open file descriptors via lsof
    try:
        proc = subprocess.run(
            ["lsof", "-F", "pcn", "--", str(xlsx_path)],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return (
                f"检测到 {xlsx_path.name} 正被其他程序打开（lsof 命中），请先保存并关闭 Excel/WPS/LibreOffice 后重试。\n"
                f"lsof details: {proc.stdout.strip().replace(chr(10), ' | ')}"
            )
    except (FileNotFoundError, subprocess.SubprocessError):
        pass

    # 2. Check companion lockfiles
    lock_candidates = [
        xlsx_path.parent / f".~{xlsx_path.name}",
        xlsx_path.parent / f".~lock.{xlsx_path.name}#",
        xlsx_path.parent / f"~${xlsx_path.name}",
    ]
    for lf in lock_candidates:
        if lf.exists() and not ignore_lock:
            return f"检测到锁文件 {lf.name}，请保存并关闭表格。确认锁文件已失效后可用 --ignore-lock。"
    return None


def backup_workbook(xlsx_path: Path) -> Path:
    backup_dir = xlsx_path.parent / "backups"
    backup_dir.mkdir(parents=True, exist_ok=True)
    ts_tag = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    dst = backup_dir / f"{xlsx_path.stem}_{ts_tag}{xlsx_path.suffix}"
    # Avoid collision if called twice within the same second
    seq = 1
    while dst.exists():
        dst = backup_dir / f"{xlsx_path.stem}_{ts_tag}_{seq}{xlsx_path.suffix}"
        seq += 1
    shutil.copy2(xlsx_path, dst)
    return dst


def _ensure_sheet_headers(ws, title: str, headers: Sequence[str]) -> List[str]:
    """Preserve existing row 3 headers if already created by excel-auditor; otherwise initialize."""
    existing_h = [ws.cell(3, c).value for c in range(1, len(headers) + 1)]
    if any(v is not None and str(v).strip() != "" for v in existing_h):
        return [str(v).strip() if v is not None else headers[i] for i, v in enumerate(existing_h)]

    title_font = Font(name="Microsoft YaHei", size=12, bold=True, color="1F4E79")
    hdr_font = Font(name="Microsoft YaHei", size=10, bold=True, color="FFFFFF")
    hdr_fill = PatternFill("solid", fgColor="2F5597")
    ws.cell(1, 1, title).font = title_font
    for col_i, h in enumerate(headers, 1):
        cell = ws.cell(3, col_i, h)
        cell.font = hdr_font
        cell.fill = hdr_fill
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.freeze_panes = "D4"
    return list(headers)


def _summary_row_tuple(seg: PLRSegment, import_dt: dt.datetime) -> Tuple[Any, ...]:
    st = seg.window_stats()
    return (
        seg.run_id,
        seg.source_file,
        seg.seg_id,
        seg.start_dt,
        seg.end_dt,
        round(seg.duration_min, 2),
        round(seg.interval_s, 1),
        seg.sample_count,
        round(st["ch2_start"], 2),
        round(st["ch2_end"], 2),
        round(st["ch2_min"], 2),
        round(st["ch2_max"], 2),
        round(st["ch1_start"], 2),
        round(st["ch1_end"], 2),
        round(st["ch1_mean"], 2),
        round(st["ch1_max"], 2),
        round(st["charge_c"], 2),
        seg.calibration_status,
        import_dt,
        seg.build_remark(),
    )


def _summary_compare_key(row: Sequence[Any]) -> Tuple[Any, ...]:
    """Compare summary row ignoring column S (index 18: 导入时间) for deterministic idempotency."""
    vals = list(row[:20])
    if len(vals) >= 19:
        vals[18] = None
    return tuple(vals)


def _raw_rows_for_segment(seg: PLRSegment) -> List[Tuple[Any, ...]]:
    currents = seg.scaled_currents_mA()
    t0 = seg.start_ts
    rows: List[Tuple[Any, ...]] = []
    for rec, i_mA in zip(seg.records, currents):
        rel_min = round((rec.timestamp_s - t0) / 60.0, 2)
        state = f"pg={rec.page_id},rec={rec.rec_idx},{'LIVE' if rec.is_live else 'RING'},mode={seg.mode}"
        rows.append(
            (
                seg.run_id,
                rec.source_file,
                seg.seg_id,
                rec.dt,
                rel_min,
                rec.ch2_raw,
                rec.ch1_raw,
                round(rec.ch2_uS_cm, 2),
                round(i_mA, 4),
                state,
            )
        )
    return rows


def save_plr_tables(original, dest, wb, summary, raw):
    """仅写现有 PLR 表数据行和 Runs 索引缓存，保留 WPS 原生图表及其他缓存。"""
    from zipfile import ZipFile
    from lxml import etree as et
    from openpyxl.utils.datetime import to_excel

    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with ZipFile(original) as src:
        # 通过关系表定位工作表，不依赖 WPS 的页签排列。
        import posixpath
        rels = {r.get("Id"): posixpath.normpath(posixpath.join("xl", r.get("Target"))).lstrip("/")
                for r in et.fromstring(src.read("xl/_rels/workbook.xml.rels"))}
        rid = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
        paths = {s.get("name"): rels[s.get(rid)] for s in
                 et.fromstring(src.read("xl/workbook.xml")).find(ns+"sheets")}
        if SUMMARY_SHEET not in paths or RAW_SHEET not in paths:
            if any(name.startswith("xl/charts/") for name in src.namelist()):
                raise ValueError("原表含图且缺少 PLR 模板，不能整簿另存")
            wb.save(dest)
            return
        updates = {}
        for name, rows in [(SUMMARY_SHEET, summary), (RAW_SHEET, raw)]:
            path = paths[name]
            tree = et.fromstring(src.read(path))
            data = tree.find(ns+"sheetData")
            template = data.find(f"{ns}row[@r='4']")
            if template is None:
                raise ValueError(f"{name} 缺少第 4 行格式模板")
            styles = {c.get("r")[:-1]: c.get("s", "0") for c in template.findall(ns+"c")}
            for row in list(data):
                if int(row.get("r")) >= 4:
                    data.remove(row)
            for i, vals in enumerate(rows, 4):
                row = et.SubElement(data, ns+"row", r=str(i))
                for j, val in enumerate(vals, 1):
                    col = openpyxl.utils.get_column_letter(j)
                    cell = et.SubElement(row, ns+"c", r=f"{col}{i}", s=styles[col])
                    if isinstance(val, str):
                        cell.set("t", "inlineStr")
                        et.SubElement(et.SubElement(cell, ns+"is"), ns+"t").text = val
                    elif val is not None:
                        et.SubElement(cell, ns+"v").text = str(to_excel(val) if isinstance(val, dt.datetime) else val)
            dimension = tree.find(ns+"dimension")
            if dimension is not None:
                dimension.set("ref", f"A1:{openpyxl.utils.get_column_letter(len(rows[0]))}{len(rows)+3}")
            updates[path] = tree
        if RUNS_SHEET in paths:
            path = paths[RUNS_SHEET]
            tree = et.fromstring(src.read(path))
            by_id = {}
            for record in summary:
                by_id.setdefault(record[0], record)
            for row in tree.find(ns+"sheetData"):
                i = int(row.get("r"))
                if i < 4:
                    continue
                key = wb[RUNS_SHEET][f"A{i}"].value
                if not key:
                    continue
                rec = by_id.get(key)
                for col, idx in zip("AL AM AN AO AP AQ AR".split(), (3,5,8,9,14,16,17)):
                    ref = f"{col}{i}"
                    cell = row.find(f"{ns}c[@r='{ref}']")
                    if cell is None or cell.find(ns+"f") is None:
                        continue
                    if SUMMARY_SHEET not in wb[RUNS_SHEET][ref].value:
                        raise ValueError(f"非标准 PLR 索引 {ref}")
                    val = rec[idx] if rec else ""
                    cache = cell.find(ns+"v")
                    if cache is None:
                        cache = et.SubElement(cell, ns+"v")
                    cell.set("t", "str" if isinstance(val, str) else "n")
                    cache.text = str(to_excel(val) if isinstance(val, dt.datetime) else val)
            updates[path] = tree
        with ZipFile(dest, "w") as out:
            for item in src.infolist():
                tree = updates.get(item.filename)
                body = src.read(item) if tree is None else et.tostring(tree, encoding="UTF-8", xml_declaration=True)
                out.writestr(item, body)


def upsert_into_workbook(
    xlsx_path: Path,
    segments: Sequence[PLRSegment],
    ignore_lock: bool = False,
) -> Tuple[Path, Dict[str, int]]:
    """
    Idempotently upsert `segments` into `PLR_段汇总_Summary` and `PLR_明细_Raw`.
    Returns (backup_path, stats_dict).
    """
    lock_err = check_workbook_locks(xlsx_path, ignore_lock=ignore_lock)
    if lock_err:
        raise RuntimeError(lock_err)

    backup_path = backup_workbook(xlsx_path)
    wb = openpyxl.load_workbook(backup_path)
    try:
        # Ensure sheets exist without touching any user sheet
        if SUMMARY_SHEET not in wb.sheetnames:
            ws_sum = wb.create_sheet(SUMMARY_SHEET)
        else:
            ws_sum = wb[SUMMARY_SHEET]

        if RAW_SHEET not in wb.sheetnames:
            ws_raw = wb.create_sheet(RAW_SHEET)
        else:
            ws_raw = wb[RAW_SHEET]

        _ensure_sheet_headers(ws_sum, SUMMARY_TITLE, SUMMARY_HEADERS)
        _ensure_sheet_headers(ws_raw, RAW_TITLE, RAW_HEADERS)

        # 1. Read existing summary rows keyed by SegID (col C = index 2)
        existing_summary: Dict[str, Tuple[Any, ...]] = {}
        for r_idx in range(4, ws_sum.max_row + 1):
            vals = tuple(ws_sum.cell(r_idx, c).value for c in range(1, 21))
            if all(v is None for v in vals):
                continue
            seg_id = str(vals[2]).strip() if vals[2] is not None else ""
            if seg_id:
                existing_summary[seg_id] = vals

        now_dt = dt.datetime.now().replace(microsecond=0)
        new_seg_ids: set[str] = set()
        inserted = 0
        updated = 0
        unchanged = 0

        for seg in segments:
            new_seg_ids.add(seg.seg_id)
            candidate = _summary_row_tuple(seg, now_dt)
            prev = existing_summary.get(seg.seg_id)
            if prev is None:
                existing_summary[seg.seg_id] = candidate
                inserted += 1
            elif _summary_compare_key(prev) == _summary_compare_key(candidate):
                # Preserve existing 导入时间 for strict idempotency
                unchanged += 1
            else:
                existing_summary[seg.seg_id] = candidate
                updated += 1

        # Sort summary chronologically by 开始时间 (col D = index 3), then SegID
        def _sort_key_sum(item: Tuple[str, Tuple[Any, ...]]) -> Tuple[str, str]:
            st = item[1][3]
            st_s = st.strftime("%Y-%m-%d %H:%M:%S") if isinstance(st, dt.datetime) else str(st or "")
            return (st_s, item[0])

        sorted_summary = [vals for _, vals in sorted(existing_summary.items(), key=_sort_key_sum)]

        # Clear old summary data rows (4..max_row) and rewrite cleanly
        old_sum_max = ws_sum.max_row
        if old_sum_max >= 4:
            ws_sum.delete_rows(4, old_sum_max - 3)

        body_font = Font(name="Microsoft YaHei", size=10)
        for offset, row_vals in enumerate(sorted_summary):
            r_idx = 4 + offset
            for c_idx, v in enumerate(row_vals, 1):
                cell = ws_sum.cell(r_idx, c_idx, v)
                cell.font = body_font
                if c_idx in (4, 5, 19) and isinstance(v, dt.datetime):
                    cell.number_format = "yyyy-mm-dd hh:mm:ss"
                elif c_idx in (6, 7):
                    cell.number_format = "0.0"
                elif c_idx == 8:
                    cell.number_format = "0"
                elif c_idx in range(9, 18):
                    cell.number_format = "0.00"

        # Set readable column widths on Summary
        sum_widths = [12, 16, 16, 20, 20, 10, 11, 10, 15, 15, 15, 15, 13, 13, 13, 13, 14, 22, 20, 44]
        for c_idx, w in enumerate(sum_widths, 1):
            col_letter = openpyxl.utils.get_column_letter(c_idx)
            ws_sum.column_dimensions[col_letter].width = max(ws_sum.column_dimensions[col_letter].width or 0, w)

        # 2. Read existing raw rows for SegIDs NOT in new_seg_ids (preserve older segments)
        kept_raw: List[Tuple[Any, ...]] = []
        for r_idx in range(4, ws_raw.max_row + 1):
            vals = tuple(ws_raw.cell(r_idx, c).value for c in range(1, 11))
            if all(v is None for v in vals):
                continue
            seg_id = str(vals[2]).strip() if vals[2] is not None else ""
            if seg_id and seg_id not in new_seg_ids:
                kept_raw.append(vals)

        new_raw: List[Tuple[Any, ...]] = []
        for seg in segments:
            new_raw.extend(_raw_rows_for_segment(seg))

        combined_raw = kept_raw + new_raw
        combined_raw.sort(
            key=lambda r: (
                r[3].strftime("%Y-%m-%d %H:%M:%S") if isinstance(r[3], dt.datetime) else str(r[3] or ""),
                str(r[2] or ""),
            )
        )

        # A true no-op keeps Excel's formula caches and the original workbook bytes.
        if (not inserted and not updated and len(sorted_summary) == old_sum_max - 3
                and len(combined_raw) == ws_raw.max_row - 3
                and all(tuple(row) == vals for row, vals in zip(
                    ws_raw.iter_rows(min_row=4, max_col=10, values_only=True), combined_raw))):
            return backup_path, dict(summary_total=len(sorted_summary), raw_total=len(combined_raw),
                                     inserted=0, updated=0, unchanged=unchanged)

        old_raw_max = ws_raw.max_row
        if old_raw_max >= 4:
            ws_raw.delete_rows(4, old_raw_max - 3)

        for offset, row_vals in enumerate(combined_raw):
            r_idx = 4 + offset
            for c_idx, v in enumerate(row_vals, 1):
                cell = ws_raw.cell(r_idx, c_idx, v)
                cell.font = body_font
                if c_idx == 4 and isinstance(v, dt.datetime):
                    cell.number_format = "yyyy-mm-dd hh:mm:ss"
                elif c_idx == 5:
                    cell.number_format = "0.0"
                elif c_idx in (6, 7):
                    cell.number_format = "0"
                elif c_idx == 8:
                    cell.number_format = "0.00"
                elif c_idx == 9:
                    cell.number_format = "0.0000"

        raw_widths = [12, 16, 16, 20, 12, 14, 14, 15, 15, 32]
        for c_idx, w in enumerate(raw_widths, 1):
            col_letter = openpyxl.utils.get_column_letter(c_idx)
            ws_raw.column_dimensions[col_letter].width = max(ws_raw.column_dimensions[col_letter].width or 0, w)

        # Atomic save via temp file in same directory
        fd, tmp_name = tempfile.mkstemp(prefix=".plr_tmp_", suffix=".xlsx", dir=str(xlsx_path.parent))
        os.close(fd)
        tmp_path = Path(tmp_name)
        try:
            save_plr_tables(backup_path, tmp_path, wb, sorted_summary, combined_raw)
            try:
                os.chmod(tmp_path, xlsx_path.stat().st_mode & 0o777)
            except OSError:
                os.chmod(tmp_path, 0o644)
            lock_err = check_workbook_locks(xlsx_path, ignore_lock)
            if lock_err or xlsx_path.read_bytes() != backup_path.read_bytes():
                raise RuntimeError(lock_err or "导入期间工作簿发生变化，请重新导入")
            os.replace(tmp_path, xlsx_path)
        except Exception:
            if tmp_path.exists():
                tmp_path.unlink()
            raise
    finally:
        wb.close()

    return backup_path, {
        "summary_total": len(sorted_summary),
        "raw_total": len(combined_raw),
        "inserted": inserted,
        "updated": updated,
        "unchanged": unchanged,
    }


def export_all_csvs(segments: Sequence[PLRSegment], csv_dir: Path) -> List[Path]:
    """Export per-segment CSVs and a consolidated `segments_index.csv`."""
    csv_dir.mkdir(parents=True, exist_ok=True)
    written: List[Path] = []
    index_rows: List[List[Any]] = []
    used_names: Dict[str, int] = {}

    for seg in segments:
        base_name = re.sub(r"[^\w\-.]+", "_", seg.run_id or f"待关联_{seg.seg_id}")
        cnt = used_names.get(base_name, 0) + 1
        used_names[base_name] = cnt
        fname = f"{base_name}.csv" if cnt == 1 else f"{base_name}_{seg.seg_id}.csv"
        out_p = export_segment_csv(seg, csv_dir / fname)
        written.append(out_p)

        st = seg.window_stats()
        index_rows.append(
            [
                seg.run_id,
                seg.seg_id,
                seg.source_file,
                seg.mode,
                seg.start_dt.strftime("%Y-%m-%d %H:%M:%S"),
                seg.end_dt.strftime("%Y-%m-%d %H:%M:%S"),
                f"{seg.duration_min:.2f}",
                f"{seg.interval_s:.1f}",
                seg.sample_count,
                f"{st['ch2_start']:.2f}",
                f"{st['ch2_end']:.2f}",
                f"{st['ch1_start']:.2f}",
                f"{st['ch1_end']:.2f}",
                f"{st['ch1_mean']:.2f}",
                f"{st['ch1_max']:.2f}",
                f"{st['charge_c']:.2f}",
                seg.calibration_status,
                out_p.name,
                seg.build_remark(),
            ]
        )

    idx_path = csv_dir / "segments_index.csv"
    with idx_path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "RunID",
                "SegID",
                "PLR文件名",
                "提取模式",
                "开始时间",
                "结束时间",
                "时长_min",
                "采样间隔_s",
                "有效点数",
                "FCDI电导率_起点_uS_cm",
                "FCDI电导率_终点_uS_cm",
                "FCDI电流_起点_mA",
                "FCDI电流_终点_mA",
                "FCDI电流_均值_mA",
                "FCDI电流_最大_mA",
                "累计电荷量_C",
                "标定状态",
                "CSV文件",
                "备注",
            ]
        )
        w.writerows(index_rows)
    written.append(idx_path)
    return written


def build_arg_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="Parse MEACON .PLR files, export clean CSVs, and idempotently import into 实验记录录入表.xlsx."
    )
    ap.add_argument("--plr-dir", type=Path, default=DEFAULT_PLR_DIR, help="Directory containing .PLR files")
    ap.add_argument("--xlsx", type=Path, default=DEFAULT_XLSX, help="Target 实验记录录入表.xlsx path")
    ap.add_argument("--csv-dir", type=Path, default=DEFAULT_CSV_DIR, help="Output directory for per-segment CSVs")
    ap.add_argument("--map-file", type=Path, default=DEFAULT_MAP_FILE, help="JSON sidecar persisting manual SegID->RunID overrides")
    ap.add_argument("--since", default="2026-12-12", help="Only process records >= YYYY-MM-DD (default: 2026-12-12)")
    ap.add_argument("--min-minutes", type=float, default=5.0, help="Min active segment duration in minutes (default: 5.0)")
    ap.add_argument("--current-gain", type=float, default=1.0, help="External current transmitter gain multiplier (default: 1.0)")
    ap.add_argument("--gain-verified", action="store_true", help="Mark CH1 current gain as verified against PSU/multimeter")
    ap.add_argument(
        "--map",
        action="append",
        default=[],
        metavar="SegID=RunID",
        help="Manually map a segment ID to a RunID (repeatable, persisted to plr_run_map.json)",
    )
    ap.add_argument("--dry-run", action="store_true", help="Parse and preview only; do not write Excel or CSV")
    ap.add_argument("--csv-only", action="store_true", help="Export CSVs only; do not modify Excel workbook")
    ap.add_argument("--ignore-lock", action="store_true", help="Bypass recent lockfile warning (use with caution)")
    return ap


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_arg_parser().parse_args(argv)
    since_ts = parse_iso_date_to_ts(args.since) if args.since else None

    print(f"[1/4] 扫描 PLR 目录: {args.plr_dir} (起始时间 >= {args.since})")
    records, file_meta = load_plr_directory(args.plr_dir, since_ts=since_ts)
    for m in file_meta:
        print(
            f"  - {m['filename']}: {m['earliest']} .. {m['latest']} "
            f"| 总记录 {m['total_records']} | 过滤后 {m['filtered_records']} "
            f"| CH1={m['ch1_range']} | CH2={m['ch2_range']}"
        )
    print(f"  去重合并后记录数: {len(records)}")

    manual_map = load_run_map(args.map_file)
    map_changed = False
    for pair in args.map:
        if "=" not in pair:
            raise SystemExit(f"Invalid --map format {pair!r}; expected SegID=RunID")
        k, v = pair.split("=", 1)
        manual_map[k.strip()] = v.strip()
        map_changed = True

    runs = read_runs_metadata(args.xlsx)
    print(f"[2/4] 从 `{RUNS_SHEET}` 读取到 {len(runs)} 个实验批次: {[r.run_id for r in runs]}")

    active_segs = detect_active_segments(
        records,
        min_minutes=args.min_minutes,
        ch1_gain=args.current_gain,
        gain_verified=args.gain_verified,
    )
    segments = match_and_enrich_segments(
        active_segments=active_segs,
        all_records=records,
        runs=runs,
        manual_map=manual_map,
        ch1_gain=args.current_gain,
        gain_verified=args.gain_verified,
    )

    print(f"[3/4] 识别/匹配到 {len(segments)} 个连续实验段:")
    for seg in segments:
        st = seg.window_stats()
        print(
            f"  * {seg.run_id:14s} | SegID={seg.seg_id} | {seg.mode:9s} | {seg.source_file} "
            f"| {seg.start_dt.strftime('%Y-%m-%d %H:%M:%S')}..{seg.end_dt.strftime('%H:%M:%S')} "
            f"| n={seg.sample_count:3d} ({seg.duration_min:5.1f} min) "
            f"| I={st['ch1_start']:.2f}->{st['ch1_end']:.2f} mA (mean={st['ch1_mean']:.2f}, max={st['ch1_max']:.2f}, Q={st['charge_c']:.2f} C) "
            f"| EC={st['ch2_min']:.2f}..{st['ch2_max']:.2f} uS/cm"
        )
        if seg.build_remark():
            print(f"      备注: {seg.build_remark()}")

    if args.dry_run:
        print("[4/4] --dry-run 模式：未写入任何 CSV 或 Excel 文件。")
        return 0

    if not segments:
        raise SystemExit("未识别到记录段，保留现有数据。")
    if not args.csv_only:
        backup_path, stats = upsert_into_workbook(args.xlsx, segments, ignore_lock=args.ignore_lock)
        print(f"      已自动备份工作簿 -> {backup_path}")
    if map_changed:
        save_run_map(args.map_file, manual_map)
    written_csvs = export_all_csvs(segments, args.csv_dir)
    print(f"[4/4] 已导出 {len(written_csvs)} 个 CSV 文件到: {args.csv_dir}")

    if args.csv_only:
        print("      --csv-only 模式：跳过写入 Excel 工作簿。")
        return 0

    print(
        f"      已幂等写入 `{args.xlsx.name}`: "
        f"`{SUMMARY_SHEET}` 共 {stats['summary_total']} 行 "
        f"(新增 {stats['inserted']}, 更新 {stats['updated']}, 未变 {stats['unchanged']}); "
        f"`{RAW_SHEET}` 共 {stats['raw_total']} 行。"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
