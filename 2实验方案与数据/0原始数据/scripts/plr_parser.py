#!/usr/bin/env python3
"""
MEACON / TPCON (PLRV01 / K7MV100) Paperless Recorder Binary `.PLR` Parser.

Verified binary layout (16,402,312 bytes = 0xfa4788; CFG.PLR = 824 bytes = 0x338):
  - 0x000000 .. 0x000338 (824 B):   Configuration header (identical to CFG.PLR)
      * 0x00: "TPCON\\0", 0x06: "PLRV01\\0\\0", 0x0e: "K7MV100\\0..."
      * 0x1a: 0x55 0xaa, 0x1c: u32 file_size, 0x23: u8 interval_code (5 = 30 s)
      * 0x30 .. 0x1f0: 8 x 56 B channel descriptors (stride 0x38):
          +0x00 i32 range_low_x100, +0x04 i32 range_high_x100,
          +0x0a u16 active_span (20000 active, 10000 unused),
          +0x12 16B GB2312 channel name, +0x22 u16 unit_code (37=mA, 55=uS/cm)
  - 0x000338 .. 0x000420 (232 B):   Residual scratch/event buffer
  - 0x000420 .. 0x000440 (32 B):    Filesystem superblock ("FSV100\\0", ~sum checksum)
  - 0x000440 .. 0x001440 (4096 B):  Active LIVE page (cur_page_id, unwritten slots = 0xFF)
  - 0x001440 .. 0xfa1440 (4000 x 4096 B): Circular RING buffer (page k at 0x1440 + k*0x1000)
      Each 4096 B page is BODY-BEFORE-FOOTER:
      * +0x000 .. +0xF00 (3840 B):  240 x 16 B sample records (<8H unsigned uint16 LE)
      * +0xF00 .. +0xFB4 (180 B):   15 x 12 B subblock index (<III: start_ts, end_ts, count<=16)
      * +0xFB4 .. +0xFC4 (16 B):    Page summary (<IIHBBBBBB, ~sum checksum), mirrored at +0xFF0
  - 0xfa1440 .. 0xfa4788 (13128 B): Three 4376 B (0x1118) event ring logs

Recorder-level engineering conversion (verified 2197/2197 on CH2 vs PLR.EXE exports):
  eng_val = range_low + (raw_u16 / 65535.0) * (range_high - range_low)

Note on sensor calibration:
  - CH2 (uS/cm): recorder range 0..9000.00 uS/cm verified exact.
  - CH1 (mA): recorder display range 0..100.00 mA verified; external DC current
    transmitter physical full-scale multiplier (current_gain) must be confirmed
    against a live DC power-supply / multimeter reading before formal SEC/CE use.
"""

from __future__ import annotations

import csv
import datetime as dt
import os
import struct
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

HEADER_SIZE = 0x338          # 824 bytes
SUPERBLOCK_OFFSET = 0x420    # 32 bytes
LIVE_PAGE_OFFSET = 0x440     # 4096 bytes
RING_BASE_OFFSET = 0x1440    # 4000 * 4096 bytes
PAGE_SIZE = 0x1000           # 4096 bytes
PAGE_BODY_SIZE = 0xF00       # 3840 bytes = 240 * 16 B
PAGE_FOOTER_OFFSET = 0xF00   # 256 bytes
RECORDS_PER_PAGE = 240
RECORD_SIZE = 16
RING_CAPACITY_DEFAULT = 4000
EXPECTED_FILE_SIZE = 16402312

UNIT_CODE_MAP: Dict[int, str] = {
    0: "",
    37: "mA",
    55: "uS/cm",
}

INTERVAL_CODE_MAP: Dict[int, int] = {
    5: 30,
}


class PLRFormatError(ValueError):
    """Raised when a .PLR file fails magic, size, or checksum validation."""


@dataclass(frozen=True)
class ChannelConfig:
    index: int            # 1-based channel number (1..8)
    name: str
    range_low: float      # range_low_x100 / 100.0
    range_high: float     # range_high_x100 / 100.0
    unit_code: int
    unit: str
    active: bool

    def decode_raw(self, raw_u16: int) -> float:
        return self.range_low + (raw_u16 / 65535.0) * (self.range_high - self.range_low)


@dataclass(frozen=True)
class PLRHeader:
    magic: str
    version: str
    model: str
    declared_file_size: int
    interval_code: int
    channels: Tuple[ChannelConfig, ...]


@dataclass(frozen=True)
class Superblock:
    earliest_ts: int
    latest_ts: int
    total_records: int
    ring_records: int
    cur_page_id: int
    ring_capacity: int
    live_record_count: int
    magic: str
    checksum_ok: bool


@dataclass(frozen=True)
class PLRRecord:
    timestamp_s: int
    ch1_raw: int
    ch2_raw: int
    ch1_mA: float
    ch2_uS_cm: float
    page_id: int
    rec_idx: int
    is_live: bool
    source_file: str

    @property
    def dt(self) -> dt.datetime:
        """Instrument wall-clock naive datetime (epoch seconds encode local time)."""
        return ts_to_naive_dt(self.timestamp_s)

    @property
    def dt_str(self) -> str:
        return self.dt.strftime("%Y-%m-%d %H:%M:%S")


@dataclass
class PLRSegment:
    seg_id: str
    source_file: str
    mode: str  # "ACTIVE" or "WINDOW_OC"
    records: List[PLRRecord]
    run_id: str = ""
    ch1_gain: float = 1.0
    gain_verified: bool = True
    extra_notes: List[str] = field(default_factory=list)

    @property
    def start_ts(self) -> int:
        return self.records[0].timestamp_s

    @property
    def end_ts(self) -> int:
        return self.records[-1].timestamp_s

    @property
    def start_dt(self) -> dt.datetime:
        return ts_to_naive_dt(self.start_ts)

    @property
    def end_dt(self) -> dt.datetime:
        return ts_to_naive_dt(self.end_ts)

    @property
    def sample_count(self) -> int:
        return len(self.records)

    @property
    def duration_min(self) -> float:
        if len(self.records) < 2:
            return 0.0
        return (self.end_ts - self.start_ts) / 60.0

    @property
    def interval_s(self) -> float:
        if len(self.records) < 2:
            return 30.0
        deltas = [
            self.records[i + 1].timestamp_s - self.records[i].timestamp_s
            for i in range(len(self.records) - 1)
            if self.records[i + 1].timestamp_s > self.records[i].timestamp_s
        ]
        if not deltas:
            return 30.0
        deltas.sort()
        return float(deltas[len(deltas) // 2])

    def scaled_currents_mA(self) -> List[float]:
        return [r.ch1_mA * self.ch1_gain for r in self.records]

    def conductivities_uS(self) -> List[float]:
        return [r.ch2_uS_cm for r in self.records]

    def cumulative_charge_series_c(self) -> List[float]:
        """Cumulative trapezoidal charge Q(t) in Coulombs (mA * s / 1000)."""
        currents = self.scaled_currents_mA()
        q = [0.0]
        for i in range(1, len(self.records)):
            dt_s = max(0, self.records[i].timestamp_s - self.records[i - 1].timestamp_s)
            dq = 0.5 * (currents[i - 1] + currents[i]) * dt_s / 1000.0
            q.append(q[-1] + dq)
        return q

    def window_stats(self, max_rel_min: Optional[float] = None) -> Dict[str, float]:
        """Compute summary stats over full segment or [0, max_rel_min]."""
        if max_rel_min is None:
            sub = self.records
        else:
            cutoff = self.start_ts + int(round(max_rel_min * 60))
            sub = [r for r in self.records if r.timestamp_s <= cutoff]
        if not sub:
            return {}
        c1 = [r.ch1_mA * self.ch1_gain for r in sub]
        c2 = [r.ch2_uS_cm for r in sub]
        q_c = 0.0
        for i in range(1, len(sub)):
            dt_s = max(0, sub[i].timestamp_s - sub[i - 1].timestamp_s)
            q_c += 0.5 * (c1[i - 1] + c1[i]) * dt_s / 1000.0
        return {
            "n": float(len(sub)),
            "duration_min": (sub[-1].timestamp_s - sub[0].timestamp_s) / 60.0,
            "ch2_start": c2[0],
            "ch2_end": c2[-1],
            "ch2_min": min(c2),
            "ch2_max": max(c2),
            "ch1_start": c1[0],
            "ch1_end": c1[-1],
            "ch1_mean": sum(c1) / len(c1),
            "ch1_max": max(c1),
            "charge_c": q_c,
        }

    @property
    def is_ch2_flat_baseline(self) -> bool:
        c2 = self.conductivities_uS()
        return bool(c2) and max(c2) < 10.0 and (max(c2) - min(c2)) < 2.0

    @property
    def calibration_status(self) -> str:
        if self.gain_verified:
            return "CH1已确认1:1/CH2测点未知"
        return "CH2测点未知/CH1待电源校验"

    def build_remark(self) -> str:
        parts: List[str] = []
        if self.mode == "WINDOW_OC":
            parts.append("开路按台账时间窗提取")
        if self.is_ch2_flat_baseline:
            c2 = self.conductivities_uS()
            parts.append(f"CH2平直基线({min(c2):.2f}-{max(c2):.2f} uS/cm，不作进水电导)")
        if not self.gain_verified:
            parts.append(f"CH1按0-100mA×{self.ch1_gain:g}(待电源核对)")
        parts.extend(self.extra_notes)
        return "；".join(parts)


def ts_to_naive_dt(ts: int) -> dt.datetime:
    """Convert instrument local-clock epoch seconds to naive datetime."""
    return dt.datetime.fromtimestamp(ts, tz=dt.timezone.utc).replace(tzinfo=None)


def naive_dt_to_ts(d: dt.datetime) -> int:
    """Convert naive instrument wall-clock datetime to epoch seconds."""
    return int(d.replace(tzinfo=dt.timezone.utc).timestamp())


def parse_iso_date_to_ts(date_str: str) -> int:
    """Parse YYYY-MM-DD or YYYY-MM-DD HH:MM:SS into instrument epoch seconds."""
    s = date_str.strip()
    fmt = "%Y-%m-%d %H:%M:%S" if " " in s else "%Y-%m-%d"
    return naive_dt_to_ts(dt.datetime.strptime(s, fmt))


def _inv_sum_checksum(buf: bytes) -> int:
    return (~sum(buf)) & 0xFF


def parse_header(data: bytes) -> PLRHeader:
    if len(data) < HEADER_SIZE:
        raise PLRFormatError(f"Header too short: {len(data)} < {HEADER_SIZE}")
    magic = data[0:6].split(b"\x00", 1)[0].decode("ascii", errors="replace")
    version = data[6:14].split(b"\x00", 1)[0].decode("ascii", errors="replace")
    model = data[14:26].split(b"\x00", 1)[0].decode("ascii", errors="replace")
    if magic != "TPCON" or version != "PLRV01":
        raise PLRFormatError(f"Unexpected header magic/version: {magic!r} / {version!r}")
    if data[0x1A:0x1C] != b"\x55\xaa":
        raise PLRFormatError(f"Missing 0x55AA sync marker at 0x1A: {data[0x1A:0x1C].hex()}")
    declared_size = struct.unpack_from("<I", data, 0x1C)[0]
    interval_code = data[0x23]

    channels: List[ChannelConfig] = []
    for ch_idx in range(8):
        off = 0x30 + ch_idx * 0x38
        low_x100, high_x100 = struct.unpack_from("<ii", data, off)
        span_marker = struct.unpack_from("<H", data, off + 0x0A)[0]
        raw_name = data[off + 0x12 : off + 0x22].split(b"\x00", 1)[0]
        name = raw_name.decode("gb18030", errors="replace")
        unit_code = struct.unpack_from("<H", data, off + 0x22)[0]
        unit = UNIT_CODE_MAP.get(unit_code, f"unit_0x{unit_code:02x}")
        active = (unit_code != 0) or (span_marker == 20000)
        channels.append(
            ChannelConfig(
                index=ch_idx + 1,
                name=name,
                range_low=low_x100 / 100.0,
                range_high=high_x100 / 100.0,
                unit_code=unit_code,
                unit=unit,
                active=active,
            )
        )
    return PLRHeader(
        magic=magic,
        version=version,
        model=model,
        declared_file_size=declared_size,
        interval_code=interval_code,
        channels=tuple(channels),
    )


def parse_superblock(data: bytes) -> Superblock:
    sb = data[SUPERBLOCK_OFFSET : SUPERBLOCK_OFFSET + 32]
    if len(sb) != 32:
        raise PLRFormatError("File truncated before superblock")
    earliest_ts, latest_ts, total_rec, ring_rec, cur_pg, cur_pg2, max_pg, live_cnt = (
        struct.unpack_from("<IIIIHHHH", sb, 0)
    )
    magic = sb[24:31].split(b"\x00", 1)[0].decode("ascii", errors="replace")
    if magic != "FSV100":
        raise PLRFormatError(f"Unexpected superblock magic: {magic!r}")
    checksum_ok = (_inv_sum_checksum(sb[:31]) == sb[31])
    if not checksum_ok:
        raise PLRFormatError(
            f"Superblock checksum mismatch: stored=0x{sb[31]:02x}, calc=0x{_inv_sum_checksum(sb[:31]):02x}"
        )
    return Superblock(
        earliest_ts=earliest_ts,
        latest_ts=latest_ts,
        total_records=total_rec,
        ring_records=ring_rec,
        cur_page_id=cur_pg,
        ring_capacity=max_pg,
        live_record_count=live_cnt,
        magic=magic,
        checksum_ok=checksum_ok,
    )


def _decode_page(
    data: bytes,
    page_offset: int,
    expected_page_id: Optional[int],
    is_live: bool,
    ch1_cfg: ChannelConfig,
    ch2_cfg: ChannelConfig,
    source_file: str,
    since_ts: Optional[int] = None,
    verify_checksums: bool = True,
) -> List[PLRRecord]:
    footer = page_offset + PAGE_FOOTER_OFFSET
    summary = data[footer + 0xB4 : footer + 0xC4]
    mirror = data[footer + 0xF0 : footer + 0x100]
    if summary == b"\x00" * 16 or summary == b"\xff" * 16:
        return []
    if summary != mirror:
        raise PLRFormatError(
            f"{source_file} page @0x{page_offset:06x}: summary/mirror mismatch"
        )
    if verify_checksums and _inv_sum_checksum(summary[:15]) != summary[15]:
        raise PLRFormatError(
            f"{source_file} page @0x{page_offset:06x}: footer checksum mismatch"
        )
    page_start_ts, page_end_ts, page_id, _sb_i, _rec_i, _iv, _rsv, total_recs, _cs = (
        struct.unpack("<IIHBBBBBB", summary)
    )
    if page_start_ts in (0, 0xFFFFFFFF) or total_recs == 0:
        return []
    if expected_page_id is not None and page_id != expected_page_id:
        raise PLRFormatError(
            f"{source_file} page @0x{page_offset:06x}: page_id {page_id} != expected {expected_page_id}"
        )
    # Fast skip if entire page is older than since_ts
    if since_ts is not None and page_end_ts < since_ts:
        return []

    records: List[PLRRecord] = []
    rec_cursor = 0
    for sb_idx in range(15):
        st0, st1, scnt = struct.unpack_from("<III", data, footer + sb_idx * 12)
        if st0 in (0, 0xFFFFFFFF) or scnt == 0:
            continue
        step = (st1 - st0) / (scnt - 1) if scnt > 1 else 0.0
        for j in range(scnt):
            if rec_cursor >= total_recs or rec_cursor >= RECORDS_PER_PAGE:
                break
            r_ts = int(round(st0 + j * step))
            if since_ts is None or r_ts >= since_ts:
                ch1_raw, ch2_raw = struct.unpack_from("<HH", data, page_offset + rec_cursor * RECORD_SIZE)
                records.append(
                    PLRRecord(
                        timestamp_s=r_ts,
                        ch1_raw=ch1_raw,
                        ch2_raw=ch2_raw,
                        ch1_mA=ch1_cfg.decode_raw(ch1_raw),
                        ch2_uS_cm=ch2_cfg.decode_raw(ch2_raw),
                        page_id=page_id,
                        rec_idx=rec_cursor,
                        is_live=is_live,
                        source_file=source_file,
                    )
                )
            rec_cursor += 1
    return records


def parse_plr_file(
    path: os.PathLike[str] | str,
    since_ts: Optional[int] = None,
    verify_checksums: bool = True,
) -> Tuple[PLRHeader, Superblock, List[PLRRecord]]:
    p = Path(path)
    data = p.read_bytes()
    header = parse_header(data)
    if len(data) != header.declared_file_size:
        raise PLRFormatError(
            f"{p.name}: file size {len(data)} != declared {header.declared_file_size}"
        )
    sb = parse_superblock(data)
    ch1_cfg, ch2_cfg = header.channels[0], header.channels[1]

    records: List[PLRRecord] = []
    # 1. Committed 4000-page circular ring buffer
    for k in range(sb.ring_capacity):
        p_off = RING_BASE_OFFSET + k * PAGE_SIZE
        records.extend(
            _decode_page(
                data=data,
                page_offset=p_off,
                expected_page_id=k,
                is_live=False,
                ch1_cfg=ch1_cfg,
                ch2_cfg=ch2_cfg,
                source_file=p.name,
                since_ts=since_ts,
                verify_checksums=verify_checksums,
            )
        )
    # 2. Active live page
    records.extend(
        _decode_page(
            data=data,
            page_offset=LIVE_PAGE_OFFSET,
            expected_page_id=sb.cur_page_id,
            is_live=True,
            ch1_cfg=ch1_cfg,
            ch2_cfg=ch2_cfg,
            source_file=p.name,
            since_ts=since_ts,
            verify_checksums=verify_checksums,
        )
    )
    records.sort(key=lambda r: r.timestamp_s)
    return header, sb, records


def discover_plr_files(plr_dir: os.PathLike[str] | str) -> List[Path]:
    """Find valid data .PLR files (skipping CFG.PLR and macOS ._* AppleDouble files)."""
    root = Path(plr_dir)
    if not root.is_dir():
        raise FileNotFoundError(f"PLR directory not found: {root}")
    out: List[Path] = []
    for p in sorted(root.iterdir()):
        if not p.is_file():
            continue
        if p.name.startswith("._") or p.name.startswith("."):
            continue
        if p.suffix.upper() != ".PLR":
            continue
        if p.name.upper() == "CFG.PLR":
            continue
        out.append(p)
    # Sort oldest-to-newest by filename/mtime so newer snapshots cleanly supersede LIVE pages
    out.sort(key=lambda x: (x.stat().st_mtime, x.name))
    return out


def load_plr_directory(
    plr_dir: os.PathLike[str] | str,
    since_ts: Optional[int] = None,
    verify_checksums: bool = True,
) -> Tuple[List[PLRRecord], List[Dict[str, object]]]:
    """
    Parse and deduplicate all .PLR files in a directory.
    Deduplication key: timestamp_s. Prefers committed RING over LIVE, and newer snapshot file.
    """
    files = discover_plr_files(plr_dir)
    by_ts: Dict[int, PLRRecord] = {}
    file_meta: List[Dict[str, object]] = []

    for p in files:
        header, sb, recs = parse_plr_file(p, since_ts=since_ts, verify_checksums=verify_checksums)
        file_meta.append(
            {
                "filename": p.name,
                "size": p.stat().st_size,
                "earliest": ts_to_naive_dt(sb.earliest_ts).strftime("%Y-%m-%d %H:%M:%S"),
                "latest": ts_to_naive_dt(sb.latest_ts).strftime("%Y-%m-%d %H:%M:%S"),
                "total_records": sb.total_records,
                "live_records": sb.live_record_count,
                "filtered_records": len(recs),
                "ch1_range": f"{header.channels[0].range_low:.0f}-{header.channels[0].range_high:.0f} {header.channels[0].unit}",
                "ch2_range": f"{header.channels[1].range_low:.0f}-{header.channels[1].range_high:.0f} {header.channels[1].unit}",
            }
        )
        for r in recs:
            prev = by_ts.get(r.timestamp_s)
            if prev is None:
                by_ts[r.timestamp_s] = r
            else:
                # Prefer committed RING record over LIVE, or newer snapshot file
                if prev.is_live and not r.is_live:
                    by_ts[r.timestamp_s] = r
                elif prev.is_live == r.is_live:
                    by_ts[r.timestamp_s] = r

    merged = sorted(by_ts.values(), key=lambda r: r.timestamp_s)
    return merged, file_meta


def make_seg_id(start_ts: int) -> str:
    """Stable segment ID derived from local start timestamp: YYYYMMDD_HHMM."""
    return ts_to_naive_dt(start_ts).strftime("%Y%m%d_%H%M")


def detect_active_segments(
    records: Sequence[PLRRecord],
    ch1_raw_threshold: int = 0,
    ch2_raw_threshold: int = 100,
    min_minutes: float = 5.0,
    max_gap_s: int = 60,
    ch1_gain: float = 1.0,
    gain_verified: bool = True,
) -> List[PLRSegment]:
    """
    Detect continuous active recording segments (CH1 > ch1_raw_threshold OR CH2 > ch2_raw_threshold).
    Bridges transient <= max_gap_s dropouts inside an active run.
    """
    active_idxs = [
        i
        for i, r in enumerate(records)
        if (r.ch1_raw > ch1_raw_threshold) or (r.ch2_raw > ch2_raw_threshold)
    ]
    if not active_idxs:
        return []

    groups: List[Tuple[int, int]] = []
    g_start = active_idxs[0]
    g_end = active_idxs[0]
    for idx in active_idxs[1:]:
        dt_gap = records[idx].timestamp_s - records[g_end].timestamp_s
        if dt_gap <= max_gap_s:
            g_end = idx
        else:
            groups.append((g_start, g_end))
            g_start = idx
            g_end = idx
    groups.append((g_start, g_end))

    segments: List[PLRSegment] = []
    for s_i, e_i in groups:
        sub = list(records[s_i : e_i + 1])
        dur_min = (sub[-1].timestamp_s - sub[0].timestamp_s) / 60.0 if len(sub) > 1 else 0.0
        if dur_min < min_minutes:
            continue
        # Canonical source file: most frequent source file in segment (newest committed snapshot)
        src_counts: Dict[str, int] = {}
        for r in sub:
            src_counts[r.source_file] = src_counts.get(r.source_file, 0) + 1
        primary_src = max(src_counts.items(), key=lambda kv: (kv[1], kv[0]))[0]
        segments.append(
            PLRSegment(
                seg_id=make_seg_id(sub[0].timestamp_s),
                source_file=primary_src,
                mode="ACTIVE",
                records=sub,
                ch1_gain=ch1_gain,
                gain_verified=gain_verified,
            )
        )
    return segments


def extract_window_segment(
    records: Sequence[PLRRecord],
    start_dt: dt.datetime,
    end_dt: dt.datetime,
    run_id: str,
    mode: str = "WINDOW_OC",
    ch1_gain: float = 1.0,
    gain_verified: bool = True,
) -> Optional[PLRSegment]:
    """Align both bounds to the same phase of the 30 s recorder.
    Never extend by a whole interval or compensate for missing leading records.
    """
    t0 = naive_dt_to_ts(start_dt)
    t1 = naive_dt_to_ts(end_dt)
    first = next((r.timestamp_s for r in records if r.timestamp_s >= t0), None)
    if first is None or first > t1:
        return None
    phase = first - t0
    cutoff = t1 + phase if phase < 30 else t1
    sub = [r for r in records if t0 <= r.timestamp_s <= cutoff]
    if not sub:
        return None
    src_counts: Dict[str, int] = {}
    for r in sub:
        src_counts[r.source_file] = src_counts.get(r.source_file, 0) + 1
    primary_src = max(src_counts.items(), key=lambda kv: (kv[1], kv[0]))[0]
    return PLRSegment(
        seg_id=make_seg_id(sub[0].timestamp_s),
        source_file=primary_src,
        mode=mode,
        records=sub,
        run_id=run_id,
        ch1_gain=ch1_gain,
        gain_verified=gain_verified,
    )


def export_segment_csv(segment: PLRSegment, out_path: os.PathLike[str] | str) -> Path:
    """Export one segment to a clean UTF-8-BOM CSV for plotting / Origin / audit."""
    p = Path(out_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    currents = segment.scaled_currents_mA()
    q_series = segment.cumulative_charge_series_c()
    t0 = segment.start_ts

    ch1_col = "FCDI电流_mA" if segment.gain_verified else "FCDI电流_mA_待电源校验"
    with p.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "RunID",
                "SegID",
                "PLR文件名",
                "时间戳",
                "相对时间_min",
                "CH1_raw_u16",
                "CH2_raw_u16",
                ch1_col,
                "FCDI电导率_uS_cm",
                "累计电荷量_C",
                "页号",
                "页内序号",
            ]
        )
        for rec, i_mA, q_c in zip(segment.records, currents, q_series):
            rel_min = (rec.timestamp_s - t0) / 60.0
            w.writerow(
                [
                    segment.run_id or f"待关联_{segment.seg_id}",
                    segment.seg_id,
                    rec.source_file,
                    rec.dt_str,
                    f"{rel_min:.2f}",
                    rec.ch1_raw,
                    rec.ch2_raw,
                    f"{i_mA:.4f}",
                    f"{rec.ch2_uS_cm:.2f}",
                    f"{q_c:.4f}",
                    rec.page_id,
                    rec.rec_idx,
                ]
            )
    return p


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description="Inspect MEACON/TPCON .PLR files.")
    ap.add_argument("path", help="Path to a .PLR file or directory of .PLR files")
    ap.add_argument("--since", default="2026-12-12", help="Filter records >= YYYY-MM-DD (default: 2026-12-12)")
    ap.add_argument("--min-minutes", type=float, default=5.0, help="Min active segment duration in minutes")
    args = ap.parse_args()

    since_ts = parse_iso_date_to_ts(args.since) if args.since else None
    target = Path(args.path)
    if target.is_dir():
        recs, metas = load_plr_directory(target, since_ts=since_ts)
        for m in metas:
            print(f"FILE {m['filename']}: {m['earliest']} .. {m['latest']} | tot={m['total_records']} | filtered={m['filtered_records']} | CH1={m['ch1_range']} | CH2={m['ch2_range']}")
    else:
        hdr, sb, recs = parse_plr_file(target, since_ts=since_ts)
        print(f"FILE {target.name}: {ts_to_naive_dt(sb.earliest_ts)} .. {ts_to_naive_dt(sb.latest_ts)} | tot={sb.total_records} | filtered={len(recs)}")

    segs = detect_active_segments(recs, min_minutes=args.min_minutes)
    print(f"\nDetected {len(segs)} active segment(s) since {args.since} (min {args.min_minutes} min):")
    for seg in segs:
        st = seg.window_stats()
        print(
            f"  {seg.seg_id} ({seg.source_file}): {seg.start_dt} .. {seg.end_dt} "
            f"| n={seg.sample_count} ({seg.duration_min:.1f} min) "
            f"| CH1={st['ch1_start']:.2f}->{st['ch1_end']:.2f} mA (mean={st['ch1_mean']:.2f}, max={st['ch1_max']:.2f}, Q={st['charge_c']:.2f} C) "
            f"| CH2={st['ch2_min']:.2f}..{st['ch2_max']:.2f} uS/cm | {seg.build_remark()}"
        )
