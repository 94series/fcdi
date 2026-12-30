#!/usr/bin/env python3
"""
Automated verification tests for plr_parser.py and import_plr.py.

Validates:
  1. All real .PLR files in 2实验方案与数据/PLR/ pass header, superblock, and 4001-page checksums.
  2. Body-before-footer alignment: 261212B LIVE[0:92] == 261214A RING[556][0:92] bit-for-bit.
  3. Exact quantization/scaling match on CH2 (0..9000 uS/cm) and CH1 (0..100 mA).
  4. Accurate extraction of Dec 12 commissioning, Dec 13 A01, Dec 14 A02 (OC), Dec 16 A01R1, Dec 17 A03/A04.
  5. Idempotency + zero-clobber of Excel upsert on a temporary copy (never touches live workbook).
"""

from __future__ import annotations

import datetime as dt
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import openpyxl

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from import_plr import (  # noqa: E402
    RAW_SHEET,
    RUNS_SHEET,
    read_runs_metadata,
    load_run_map,
    SUMMARY_SHEET,
    RunMeta,
    export_all_csvs,
    match_and_enrich_segments,
    upsert_into_workbook,
)
from plr_parser import (  # noqa: E402
    extract_window_segment,
    detect_active_segments,
    discover_plr_files,
    load_plr_directory,
    parse_header,
    parse_iso_date_to_ts,
    parse_plr_file,
)

WORKSPACE = SCRIPT_DIR.parents[2]
PLR_DIR = WORKSPACE / "2实验方案与数据" / "PLR"
CFG_PATH = PLR_DIR / "CFG.PLR"
LIVE_XLSX = WORKSPACE / "2实验方案与数据" / "0原始数据" / "原始录入" / "实验记录录入表.xlsx"


class TestPLRParser(unittest.TestCase):
    def test_cfg_and_all_plr_files_valid(self) -> None:
        cfg_hdr = parse_header(CFG_PATH.read_bytes())
        self.assertEqual(cfg_hdr.magic, "TPCON")
        self.assertEqual(cfg_hdr.version, "PLRV01")
        self.assertEqual(cfg_hdr.model, "K7MV100")
        self.assertEqual(cfg_hdr.channels[0].unit, "mA")
        self.assertAlmostEqual(cfg_hdr.channels[0].range_high, 100.0)
        self.assertEqual(cfg_hdr.channels[1].unit, "uS/cm")
        self.assertAlmostEqual(cfg_hdr.channels[1].range_high, 9000.0)

        files = discover_plr_files(PLR_DIR)
        names = [p.name for p in files]
        self.assertIn("261212A.PLR", names)
        self.assertIn("261212B.PLR", names)
        self.assertIn("261214A.PLR", names)
        self.assertIn("261216A.PLR", names)

        since_ts = parse_iso_date_to_ts("2026-12-12")
        for p in files:
            hdr, sb, recs = parse_plr_file(p, since_ts=since_ts, verify_checksums=True)
            self.assertEqual(hdr, cfg_hdr)
            self.assertTrue(sb.checksum_ok)
            self.assertGreater(len(recs), 0)

    def test_live_to_ring_alignment_exact(self) -> None:
        """261212B LIVE page 556 (92 recs) must match 261214A committed RING page 556."""
        since_ts = parse_iso_date_to_ts("2026-12-12 16:30:00")
        _, _, r12b = parse_plr_file(PLR_DIR / "261212B.PLR", since_ts=since_ts)
        _, _, r14a = parse_plr_file(PLR_DIR / "261214A.PLR", since_ts=since_ts)

        live_556 = [r for r in r12b if r.is_live and r.page_id == 556]
        ring_556 = [r for r in r14a if (not r.is_live) and r.page_id == 556][: len(live_556)]
        self.assertEqual(len(live_556), 92)
        self.assertEqual(
            [(r.timestamp_s, r.ch1_raw, r.ch2_raw) for r in live_556],
            [(r.timestamp_s, r.ch1_raw, r.ch2_raw) for r in ring_556],
        )

    def test_dec12_to_dec16_segments_and_oc_window(self) -> None:
        since_ts = parse_iso_date_to_ts("2026-12-12")
        _, _, recs = parse_plr_file(PLR_DIR / "261221A.PLR", since_ts=since_ts)
        recs.sort(key=lambda x: x.timestamp_s)
        active = detect_active_segments(recs, min_minutes=5.0)
        seg_ids = [s.seg_id for s in active]
        self.assertEqual(seg_ids, ["20261212_1706", "20261213_1917", "20261216_1449", "20261217_1614", "20261217_1942", "20261221_1405"])

        runs = [
            RunMeta("A01", dt.date(2026, 12, 13), dt.datetime(2026, 12, 13, 19, 17), dt.datetime(2026, 12, 13, 21, 17), 120.0, 1.2, False, "261216A.PLR"),
            RunMeta("A02", dt.date(2026, 12, 14), dt.datetime(2026, 12, 14, 13, 35), dt.datetime(2026, 12, 14, 15, 35), 120.0, 0.0, True, "261216A.PLR"),
            RunMeta("A01R1", dt.date(2026, 12, 16), dt.datetime(2026, 12, 16, 14, 50), dt.datetime(2026, 12, 16, 16, 50), 120.0, 1.2, False, "261216A.PLR"),
            RunMeta("A03", dt.date(2026, 12, 17), dt.datetime(2026, 12, 17, 16, 15), dt.datetime(2026, 12, 17, 18, 15), 120.0, 1.2, False, "261218A.PLR"),
            RunMeta("A04", dt.date(2026, 12, 17), dt.datetime(2026, 12, 17, 19, 40), dt.datetime(2026, 12, 17, 21, 40), 120.0, 1.2, False, "261218A.PLR"),
        ]
        matched = match_and_enrich_segments(active, recs, runs, manual_map={})
        by_run = {s.run_id: s for s in matched}
        self.assertIn("A01", by_run)
        self.assertIn("A02", by_run)
        self.assertIn("A01R1", by_run)
        self.assertIn("待关联_20261212_1706", by_run)

        for rid, seg, count in [("A03", "20261217_1614", 244), ("A04", "20261217_1942", 289)]:
            self.assertEqual((by_run[rid].seg_id, by_run[rid].sample_count), (seg, count))

        # A01 metrics check
        a01 = by_run["A01"]
        self.assertEqual(a01.sample_count, 243)
        st_a01 = a01.window_stats()
        self.assertAlmostEqual(st_a01["ch1_max"], 27.28, places=2)
        self.assertAlmostEqual(st_a01["charge_c"], 30.25, places=1)
        self.assertTrue(a01.is_ch2_flat_baseline)

        # A02 open-circuit check
        a02 = by_run["A02"]
        self.assertEqual(a02.mode, "WINDOW_OC")
        self.assertEqual(a02.sample_count, 241)
        self.assertEqual(a02.duration_min, 120)
        self.assertEqual(a02.end_dt, dt.datetime(2026,12,14,15,35,18))
        self.assertTrue(all(b.timestamp_s-a.timestamp_s == 30 for a,b in zip(a02.records,a02.records[1:])))
        aligned = extract_window_segment(recs, a02.start_dt, a02.end_dt, "aligned")
        self.assertEqual(aligned.records, a02.records)
        late = extract_window_segment(a02.records[1:], a02.start_dt, a02.end_dt, "late")
        self.assertEqual(late.records, a02.records[1:])
        self.assertAlmostEqual(a02.window_stats()["ch1_max"], 0.0, places=6)

        # A01R1 check (full 157 min & 0-120 min note)
        a01r1 = by_run["A01R1"]
        self.assertEqual(a01r1.sample_count, 315)
        self.assertAlmostEqual(a01r1.window_stats(120.0)["charge_c"], 17.81, places=1)
        self.assertIn("前120min", a01r1.build_remark())

    def test_idempotent_excel_upsert_on_temp_copy(self) -> None:
        since_ts = parse_iso_date_to_ts("2026-12-12")
        recs, _ = load_plr_directory(PLR_DIR, since_ts=since_ts)
        old = [rec for rec in recs if rec.dt.date() <= dt.date(2026,12,21)]
        active = detect_active_segments(old, min_minutes=5.0)
        runs = read_runs_metadata(LIVE_XLSX)
        segs = match_and_enrich_segments(active, old, runs, manual_map={"20261221_1405": "P02"})
        by_id = {s.run_id: s for s in segs}
        for name in ["A05","A06"]:
            self.assertEqual(by_id[name].sample_count, 121)
            self.assertTrue(all(rec.ch1_raw == 0 for rec in by_id[name].records))
        self.assertNotIn("P03", by_id.keys())
        # 本次仅核实以下四段，不将 12.22 凌晨近零波动当作新批次。
        new_records = [rec for rec in recs if rec.dt.date() in
                       (dt.date(2026,12,22), dt.date(2026,12,23), dt.date(2026,12,24), dt.date(2026,12,25))]
        new_active = detect_active_segments(new_records, min_minutes=5.0)
        matched = match_and_enrich_segments(new_active, new_records, runs,
                    manual_map=load_run_map(SCRIPT_DIR / "plr_run_map.json"))
        new = {seg.run_id: seg for seg in matched}
        for name, count in [("P03",121), ("T1223-M2",138), ("T1223-M3",119), ("T1224-M4",70), ("T1225-M4",180)]:
            self.assertEqual(new[name].sample_count, count)
        self.assertTrue(all(rec.ch1_raw == 0 for rec in new["P03"].records))
        segs.extend(new[name] for name in ("P03", "T1223-M2", "T1223-M3", "T1224-M4", "T1225-M4"))
        # 新快照保留了历史采集，按日期隔离新增批次，避免重复计入旧段。
        recent = [rec for rec in recs if dt.date(2026,12,28) <= rec.dt.date() <= dt.date(2026,12,30)]
        updates = match_and_enrich_segments(detect_active_segments(recent), recent, runs, {}, gain_verified=True)
        self.assertEqual([(seg.run_id, seg.sample_count) for seg in updates],
                         [("T1228-M1",121), ("T1228-M5",120), ("G01",120), ("G02",118),
                          ("G03",117), ("G06",118), ("G04",127)])
        self.assertTrue(all(rec.ch1_raw == 0 for rec in updates[0].records))
        segs.extend(updates)
        self.assertEqual(by_id["P02"].sample_count, 131)
        self.assertAlmostEqual(by_id["P02"].window_stats()["charge_c"], 6.06, places=2)

        with tempfile.TemporaryDirectory() as td:
            tmp_dir = Path(td)
            tmp_xlsx = tmp_dir / "test_book.xlsx"
            if LIVE_XLSX.exists():
                shutil.copy2(LIVE_XLSX, tmp_xlsx)
            else:
                wb = openpyxl.Workbook()
                wb.active.title = RUNS_SHEET
                wb.save(tmp_xlsx)

            # Snapshot user sheets before upsert (normalize openpyxl '' <-> None empty-string roundtrip)
            def _norm(v: object) -> object:
                return None if v == "" else v

            wb_before = openpyxl.load_workbook(tmp_xlsx, data_only=False)
            user_sheets = [s for s in wb_before.sheetnames if s not in (SUMMARY_SHEET, RAW_SHEET)]
            before_dump = {
                s: [list(map(_norm, row)) for row in wb_before[s].values]
                for s in user_sheets
            }
            wb_before.close()

            # Simulate the previous incomplete import even on an already repaired book.
            wb = openpyxl.load_workbook(tmp_xlsx)
            if RAW_SHEET in wb:
                sheet = wb[RAW_SHEET]
                for row in sheet.iter_rows(min_row=4):
                    if row[0].value == "A02" and row[4].value == 120:
                        sheet.delete_rows(row[0].row)
                        break
                wb.save(tmp_xlsx)
            wb.close()
            lock = tmp_dir / ("~$" + tmp_xlsx.name)
            lock.touch()
            with self.assertRaisesRegex(RuntimeError, "锁文件"):
                upsert_into_workbook(tmp_xlsx, segs)
            lock.unlink()
            original = tmp_xlsx.read_bytes()
            # First upsert
            bak1, st1 = upsert_into_workbook(tmp_xlsx, segs, ignore_lock=True)
            self.assertTrue(bak1.is_file())
            self.assertEqual(st1["summary_total"], 21)
            expected_raw = sum(s.sample_count for s in segs)
            self.assertEqual(st1["raw_total"], expected_raw)

            self.assertEqual(bak1.read_bytes(), original)
            restored = tmp_xlsx.read_bytes()
            # Second upsert: must be strictly idempotent (0 inserted, 0 updated, 21 unchanged)
            bak2, st2 = upsert_into_workbook(tmp_xlsx, segs, ignore_lock=True)
            self.assertTrue(bak2.is_file())
            self.assertEqual(tmp_xlsx.read_bytes(), restored)
            self.assertNotEqual(bak1, bak2)
            self.assertEqual(st2["summary_total"], 21)
            self.assertEqual(st2["raw_total"], expected_raw)
            self.assertEqual(st2["inserted"], 0)
            self.assertEqual(st2["updated"], 0)
            self.assertEqual(st2["unchanged"], 21)

            # Zero-clobber check on all user sheets
            wb_after = openpyxl.load_workbook(tmp_xlsx, data_only=False)
            for s in user_sheets:
                after_dump = [list(map(_norm, row)) for row in wb_after[s].values]
                self.assertEqual(before_dump[s], after_dump, f"User sheet {s} was altered!")
            wb_after.close()

            # CSV export check
            csv_files = export_all_csvs(segs, tmp_dir / "csv_out")
            csv_names = {p.name for p in csv_files}
            self.assertTrue({"A01.csv", "A02.csv", "A01R1.csv", "A03.csv", "A04.csv", "segments_index.csv"}.issubset(csv_names))


if __name__ == "__main__":
    unittest.main(verbosity=2)
