#!/usr/bin/env python3
"""独立复核第二阶段原始记录、Excel 公式与缓存。默认只读，--refresh 需 LibreOffice 和 lxml。"""

import argparse
import csv
import datetime as dt
import math
import os
import shutil
import struct
import subprocess
import tempfile
from pathlib import Path
from statistics import correlation, linear_regression, mean
from zipfile import ZipFile

import openpyxl
from openpyxl.formula.translate import Translator
from openpyxl.utils import get_column_letter
from openpyxl.utils.datetime import to_excel

ROOT = Path(__file__).resolve().parents[1]
CSV_ROOT = ROOT / "PLR_CSV"
BOOK = ROOT / "原始录入/实验记录录入表.xlsx"
TIMES = [0, 10, 20, 30, 45, 60, 90, 120]
# 用户确认的原始记录，仅用于回归测试。计算从表格和二进制记录独立取数。
RUNS = {
    "A01": (13, "19:17", 1.2, TIMES, [257, 197, 166, 126, 70, 46, 21, 9]),
    "A02": (14, "13:35", 0, TIMES, [295, 268, 241, 249, 243, 233, 250, None]),
    "A01R1": (16, "14:50", 1.2, [0, 60, 120], [228, 75, 22]),
    "A03": (17, "16:15", 1.2, [0, 30, 60, 90, 120], [253, 110, 61, 21, 15]),
    "A04": (17, "19:40", 1.2, [0, 60, 120], [241, 150, 96]),
}


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def equal(a, b):
    if isinstance(b, (float, int)) and isinstance(a, (float, int)):
        return math.isclose(a, b, abs_tol=1e-10, rel_tol=1e-10)
    return a == b


# 12.28–30 按手记时段关联，G06 在 G04 之前。12.27 的短基线没有实验编号。
DEC30_PLR = {
    "T1228-M1": ("20261228_1217", 121),
    "T1228-M5": ("20261228_1555", 120),
    "G01": ("20261229_1349", 120),
    "G02": ("20261229_1511", 118),
    "G03": ("20261229_1636", 117),
    "G06": ("20261230_1525", 118),
    "G04": ("20261230_1655", 127),
}


def verify_sampling_windows(runs, plr, values):
    """以手记时钟为准，从原 PLR 取出含前后零值的积分窗口。整段电荷另存于 AQ。"""
    from bisect import bisect_left, bisect_right
    from plr_parser import parse_plr_file, naive_dt_to_ts

    source = ROOT.parent / "PLR" / "261230A.PLR"
    _, _, observations = parse_plr_file(source, since_ts=naive_dt_to_ts(dt.datetime(2026, 12, 28)))
    times = [obs.timestamp_s for obs in observations]
    current = [obs.ch1_raw * 100 / 65535 for obs in observations]

    def integrate(start, end):
        # 覆盖两侧端点，逐段裁切并线性插值，不跨缺点积分。
        first, last = bisect_right(times, start)-1, bisect_left(times, end)
        check(0 <= first < last < len(times), ("窗口越界", start, end))
        total = 0.0
        for j in range(first, last):
            t, t_next = times[j:j+2]
            check(t_next - t == 30, ("时间断点", t))
            a, b = max(start, t)-t, min(end, t_next)-t
            slope = (current[j+1]-current[j])/30
            total += (b-a) * (current[j]+(a+b)*slope/2) / 1000
        return total

    for i in range(17, 24):
        rid = runs[f"A{i}"].value
        seg = plr[rid]
        check(runs[f"U{i}"].value == seg[1] == source.name, rid+" PLR 文件")
        check((seg[2], seg[7]) == DEC30_PLR[rid] and seg[17] == "CH1已确认1:1/CH2测点未知", rid)
        start, end = [naive_dt_to_ts(runs[f"{col}{i}"].value) for col in "DE"]
        check(end-start == 3600, rid+" 手记窗口")
        charge = integrate(start, end)
        if rid == "T1228-M1":
            check(charge == 0, "开路电流")
        elif rid == "T1228-M5":
            check(values[runs.title, f"AJ{i}"] is None, "M5 缺零时")
            print(rid, "15–60 min Q/C", integrate(start+900, end))
        else:
            mass = values[runs.title, f"AJ{i}"]
            voltage = runs[f"Q{i}"].value
            ce = 96485 * mass / (14010 * charge)
            sec = voltage * charge / (3.6 * mass)
            check(equal(sec, (96485 / (3600*14.01))*voltage/ce), rid+" 电耗")
            print(rid, "CE%, SEC kWh/kg N", round(100*ce, 4), round(sec, 5))
        print(rid, "手记窗 Q/C, 平均 mA", round(charge, 6), round(charge/3.6, 5))


def verify_plr(summary, raw):
    """直接读取原始页内 CH1/2 与时间索引，不调用导入程序。"""
    rows = list(raw.iter_rows(min_row=4, values_only=True))
    with (CSV_ROOT / "segments_index.csv").open(encoding="utf-8-sig") as f:
        index = list(csv.reader(f))[1:]
    check(len(index) == summary.max_row - 3 == 14 + len(DEC30_PLR) and len(rows) == 2357 + sum(n for _, n in DEC30_PLR.values()), "PLR 行数")
    sources = {f: (ROOT.parent / "PLR" / f).read_bytes() for f in ("261221A.PLR","261224A.PLR","261225A.PLR","261230A.PLR")}
    results = {}
    for line, meta in zip(summary.iter_rows(min_row=4, values_only=True), index):
        name, src, seg, start, end = line[:5]
        data = sources[src]
        check(meta[:3] == [name, seg, src], name)
        check(name not in results, "重复 RunID")
        with (CSV_ROOT / meta[17]).open(encoding="utf-8-sig") as f:
            series = list(csv.reader(f))[1:]
        detail = [r for r in rows if r[2] == seg]
        check(len(series) == len(detail) == int(meta[8]) == line[7], name)
        amps, ec, charge = [], [], 0.0
        for i, (rec, row) in enumerate(zip(series, detail)):
            page, n = map(int, rec[-2:])
            live = ",LIVE," in row[9]
            base = 0x440 if live else 0x1440 + page * 4096
            a, b = struct.unpack_from("<HH", data, base + 16 * n)
            t, _, count = struct.unpack_from("<III", data, base + 3840 + 12 * (n // 16))
            stamp = dt.datetime(1970, 1, 1) + dt.timedelta(seconds=t + 30 * (n % 16))
            check(n % 16 < count and stamp == start + dt.timedelta(seconds=30 * i), rec)
            amps.append(a * 100 / 65535)
            ec.append(b * 9000 / 65535)
            if i:
                charge += (amps[-1] + amps[-2]) * 0.015
            expected = (
                name,
                src,
                seg,
                stamp,
                i / 2,
                b,
                a,
                round(ec[-1], 2),
                round(amps[-1], 4),
                f"pg={page},rec={n},{'LIVE' if live else 'RING'},mode={meta[3]}",
            )
            check(row == expected, (row, expected))
            check(
                rec[:4] == [name, seg, src, str(stamp)]
                and list(map(float, rec[4:10]))
                == [i / 2, a, b, expected[8], expected[7], round(charge, 4)],
                rec,
            )
            if i == 240:
                print(name, "120 min", "mean mA", round(mean(amps), 6), "Q/C", round(charge, 6))
        nums = [ec[0], ec[-1], min(ec), max(ec), amps[0], amps[-1], mean(amps), max(amps), charge]
        check(
            stamp == end
            and line[5:8] == (i / 2, 30, i + 1)
            and list(line[8:17]) == [round(x, 2) for x in nums],
            line,
        )
        check(
            meta[4:6] == [str(start), str(end)]
            and list(map(float, meta[6:16])) == list(line[5:10] + line[12:17])
            and meta[16] == line[17]
            and meta[18] == line[19],
            meta,
        )
        results[name] = line
    check(sum(x[7] for x in results.values()) == len(rows), "PLR 明细")
    for name, seg, count in [("A05", "20261220_1912", 121), ("A06", "20261220_2054", 121),
                             ("P02", "20261221_1405", 131), ("P03", "20261222_1423", 121),
                             ("T1223-M2","20261223_1647",138), ("T1223-M3","20261223_2006",119),
                             ("T1224-M4","20261224_1645",70),
                             ("T1225-M4","20261225_1326",180)]:
        check(results[name][2] == seg and results[name][7] == count, name)
    return results


SLURRY_HEADERS = "RunID 时间_min 电极样品ID 实际取样量_uL 显色分取量_uL 定容体积_mL 稀释倍数_D 吸光度_A 电极电导率_uS_cm 单点空白覆写_A0 净吸光度_ΔA 电极氨氮浓度_mgN_L 备注 索引键_RunID_t".split()


def guarded_volume(row, standard):
    # 仅对两组缺实取量的批次检查终点以内的记录，按批次和时间匹配，允许排序。
    samples = "采样明细_Samples!"
    criteria = (f"{samples}$A$4:$A$1000,A{row},"
                f'{samples}$B$4:$B$1000,"<="&ROUND(F{row},1)')
    return f'=IF(NOT(ISNUMBER(F{row})),"",IF(COUNTIFS({criteria})>COUNTIFS({criteria},{samples}$D$4:$D$1000,">0"),"",{standard[1:]}))'


def verify_oc(r, s, slurry, values):
    """12 月 20 日两组无炭开路对照。电极侧与进水侧独立核算。"""
    a0 = 0.0536
    for i, start, end, salt in [(9, "19:12", None, "0.5 g/L NaCl"), (10, "20:54", "21:54", "纯水（0 g/L NaCl）")]:
        day = dt.datetime(2026, 12, 20)
        stamp = lambda t: dt.datetime.fromisoformat("2026-12-20T" + t) if t else None
        check([r[c+str(i)].value for c in "BDEHIKLMNOQWX"] ==
              [day, stamp(start), stamp(end), "无炭", 0, salt, 70, "NH4Cl", 30, 50, 0, a0, None], i)
        check("开路" in r[f"V{i}"].value, i)
        for col in ("AF", "P", "AJ", "AK"):
            check(values[r.title, col+str(i)] is None, (i, col))
        for col, n in {"Y": a0, "Z": .3147, "AB": .2611, "AD": 265 if i==9 else 274,
                       "AG": .2616*20/.1749}.items():
            values[r.title, col+str(i)] = n
    for col, n in {"F": 60, "AA": .2749, "AC": .2213, "AE": 313, "AH": .2218*20/.1749,
                   "AI": 100*(1-.2218/.2616)}.items():
        values[r.title, col+"10"] = n
    points = [
        ("A05-1",0,"19:12",265,.3147), ("A5-2",60,"20:12",211,.1420),
        ("A5-3",120,"21:12",None,None), ("A6-1",0,"20:54",274,.3147),
        ("A6-2",15,"21:09",287,.2976), ("A6-3",30,"21:24",320,.2771),
        ("A6-4",60,"21:54",313,.2749)]
    for j,(sid,t,clock,ec,a) in enumerate(points,31):
        rid = "A05" if j < 34 else "A06"
        check([s[c+str(j)].value for c in "BCDEFHJK"] ==
              [t,sid,1000 if a and j!=34 else None,500 if a else None,10 if a else None,a,ec,None], sid)
        check(clock in s[f"C{j}"].comment.text, sid)
        net = a-a0 if a is not None else None
        conc = (net+.0005)*20/.1749 if net is not None else None
        rc = 100*(1-conc/(.2616*20/.1749)) if conc is not None else None
        for col,n in zip("GLMNOP",[20 if a else None,net,conc,0,None,f"{rid}|{t}"]):
            values[s.title,col+str(j)] = n
        print(sid, "mg N/L", conc, "Rc %",rc)
    check("见电极液明细_Slurry" in r["V10"].value, "V10")
    check([c.value for c in slurry[3]] == SLURRY_HEADERS, "电极液表头")
    check([c.row for c in slurry["A"][3:] if c.value] == (list(range(4, 35 if r["A22"].value == DEC30[0][0] else 31 if r["A19"].value == "G01" else 23 if r["A17"].value == "T1228-M1" else 19)) if r["A13"].value == TRIALS[0] else [4, 5, 6, 7, 8] if r["A11"].value else [4, 5, 6]), "电极液记录")
    for j, (t, ec, absorbance) in enumerate([(15, 9, None), (30, 29, .0689), (60, 18, None)], 4):
        check([slurry[c+str(j)].value for c in "ABCDEFHIJ"] ==
              ["A06", t, f"AF6-{j-2}", *([1000, 1000, 10] if absorbance else [None]*3), absorbance, ec, None], j)
        net = absorbance - a0 if absorbance is not None else None
        conc = (net + .0005)*10/.1749 if net is not None else None
        for col, n in zip("GKLN", [10 if absorbance else None, net, conc, f"A06|{t}"]):
            values[slurry.title, col+str(j)] = n
    check("手写似 AP6-4，记 AF6-4" in slurry["M6"].value, "AF6-4 备注")
    print("AF6-3 mg N/L", values[slurry.title, "L5"])


CAL_INDEX = {
    "K15": "标曲版本索引",
    "K16": "标曲版本ID", "L16": "斜率 k", "M16": "净截距 b", "N16": "适用范围",
    "K17": "CAL_AGY", "L17": "=L8", "M17": "=L9", "N17": "历史批次 A01–A06（锁定，不随新标曲变动）",
    "K18": "CAL_NEW", "L18": "=IF(ISNUMBER(L5),L5,L8)", "M18": "=IF(ISNUMBER(L6),L6,L9)",
    "N18": "12.21 起新正式标曲（录入左表后自动生效）",
}


def concentration_formula(row, net):
    version = (f'INDEX(批次台账_Runs!$AS$4:$AS$100,'
               f'MATCH(A{row},批次台账_Runs!$A$4:$A$100,0))')

    def convert(i):
        k, b = f"标曲与质控_QC!$L${i}", f"标曲与质控_QC!$M${i}"
        return (f'IF(AND(ISNUMBER({k}),{k}>0,ISNUMBER({b})),'
                f'MAX(0,({net}{row}-{b})/{k}*G{row}),"")')

    return (f'=IF(AND(ISNUMBER({net}{row}),ISNUMBER(G{row}),G{row}>0),'
            f'IF(IFERROR({version},"")=标曲与质控_QC!$K$17,{convert(17)},{convert(18)}),"")')


def verify_calibration(q, r, values):
    for ref, expected in CAL_INDEX.items():
        check(q[ref].value == expected, (q.title, ref))
    check(r.dimensions == "A1:AS100" and r["AS3"].value == "标曲版本", "台账 AS")
    locked = 20 if r["A22"].value == DEC30[0][0] else 18 if r["A19"].value == "G01" else 15 if r["A17"].value == "T1228-M1" else 13 if r["A13"].value == TRIALS[0] else 9 if r["A11"].value else 7
    check([c.value for c in r["AS"][3:]] == ["CAL_AGY"] * locked + [None] * (97 - locked), "批次标曲版本")
    k, b = q["L8"].value, q["L9"].value
    check((k, b, q["L10"].value) == (.1749, -.0005, None), "agy 基准")
    # 用独立的最小二乘计算核对已录入标液，历史批次始终返回参考方程。
    pts = [(i, x, y) for i, (x, y, use) in enumerate(
        q.iter_rows(min_row=4, max_row=50, min_col=3, max_col=5, values_only=True), 4)
        if use == 1 and isinstance(x, (float, int)) and isinstance(y, (float, int))]
    blanks = [y for _, x, y in pts if x == 0]
    blank = mean(blanks) if blanks else None
    fit_k = fit_b = r2 = None
    if blanks:
        for i, x, y in pts:
            values[q.title, f"H{i}"] = y - blank
            values[q.title, f"I{i}"] = x
        xs = [x for _, x, _ in pts]
        ys = [y - blank for _, _, y in pts]
        if len(xs) >= 3 and len(set(xs)) > 1:
            fit_k, fit_b = linear_regression(xs, ys)
            if len(set(ys)) > 1:
                r2 = correlation(xs, ys) ** 2
    new_k, new_b, source = ((k, b, "agy 参考方程") if fit_k is None else (fit_k, fit_b, "原始拟合"))
    for ref, val in zip("L4 L5 L6 L7 L11 L12 L13 L17 M17 L18 M18".split(),
                        [blank, fit_k, fit_b, r2, new_k, new_b, source, k, b, new_k, new_b], strict=True):
        values[q.title, ref] = val
    return k, b


def verify_pilots(q, r, s, slurry, values):
    """P02/P03 只记录了 D，分取、定容未提供，实取量按作者补充。名义量估算与正式质量账分开。"""
    estimates = []
    for i, blanks, absorbances, ecs, currents in [
        (11, [.0527, .0534], [.3423, .2695, .2260, .1997, .1753, .1549],
         [None, 263, 213, 185, 164, 138], [None, 2.63, None, 1.44, 1.34, 1.13]),
        (12, [.0618, .0580], [.2872, .2786, None, .2285, None, .2001],
         [292, 277, 250, 262, None, 192], [None]*6),
    ]:
        day = dt.datetime(2026, 12, i+10)
        rid = f"P0{i-9}"
        check([r[f"{col}{i}"].value for col in "ABGHIJLOQWX"] ==
              [rid, day, "SCC", "NCS1000", 1, 0, 50, 50, 1.2 if i == 11 else 0, *blanks], rid)
        if i == 12:
            check([r[c].value for c in ("D12","E12")] ==
                  [day.replace(hour=h, minute=23) for h in (14,15)], rid)
            values[r.title, "F12"] = 60
        blank = mean(blanks)
        cs = []
        for k,t in enumerate([-5,0,15,30,45,60]):
            j = 38 + 6*(i-11) + k
            a = absorbances[k]
            net = a - blank if a is not None else None
            conc = (net+.0005)*20/.1749 if net is not None else None
            cs.append(conc)
            check([s[f"{col}{j}"].value for col in "BCDEFHIJK"] ==
                  [t, f"P{i-9}-{k}", 1000 if a else None, None, None, a, currents[k], ecs[k], None], j)
            for col,n in zip("LMNOP",[net,conc,0,None,f"{rid}|{t}"]):
                values[s.title,col+str(j)] = n
        for col,n in zip("Y Z AA AB AC AD AE AG AH AI".split(),
                         [blank,absorbances[1],absorbances[-1],absorbances[1]-blank,
                          absorbances[-1]-blank,ecs[1],ecs[-1],cs[1],cs[-1],100*(1-cs[-1]/cs[1])]):
            values[r.title,col+str(i)] = n
    estimates.append((cs[1]-cs[-1])*.05)
    for j,t,a,ec,sid in [(7,0,.0867,231,"PF3-1"),(8,60,.2284,264,"PF3-5")]:
        check([slurry[f"{col}{j}"].value for col in "ABCDEFHIJ"] ==
              ["P03",t,sid,1000,None,None,a,ec,None],sid)
        net = a - blank
        for col,n in zip("KLN",[net,(net+.0005)*10/.1749,f"P03|{t}"]):
            values[slurry.title,col+str(j)] = n
    estimates.append((.2284-.0867)*10/.1749*.05)
    estimates.append(estimates[1]/estimates[0])
    for j,n in enumerate(estimates,29):
        values[q.title,f"L{j}"] = n
    check([q[f"L{j}"].value for j in range(22,28)] == [10,"<10",15,80,300,None], "浸出排查")
    print("P03 nominal mg N, ratio", estimates)


TRIALS = ("T1223-M2", "T1223-M3")


def verify_dec23(r, s, slurry, values):
    """按手记编号检查试跑，避免与方案 M2/M3 或 CAL_NEW 模拟批次混淆。"""
    day = dt.datetime(2026, 12, 23)
    for i, rid, start, end, first, times, amps, ecs, absorb in [
        (13, TRIALS[0], day.replace(hour=16, minute=47), day.replace(hour=17, minute=47),
         50, [-5, 0, 15, 30, 60], [None]*5, [294, 282, 229, 180, 150],
         [.2961, .2990, .2625, .2337, .1920]),
        (14, TRIALS[1], day.replace(hour=20, minute=5), day.replace(hour=21, minute=5), 55, [-5, 0, 30, 60],
         [0, 2.45, 1.37, None], [274, 252, 192, 158], [.2961, .2789, .2132, .1674]),
    ]:
        check([r[f"{c}{i}"].value for c in "ADEHI"] == [rid, start, end, "NCS1000", 1], rid)
        check([r[f"{c}{i}"].value for c in "BQWX"] ==
              [day, 1.2, .0560, .0504], rid)
        if i == 14:
            check(r["K14"].value == "纯水，洗后炭", "M3 电极液")
        check(all(r[f"{c}{i}"].value is None for c in "LRS") and r[f"O{i}"].value == 50, (rid, "体积和流量"))
        blanks = [r[f"{c}{i}"].value for c in "WX" if r[f"{c}{i}"].value is not None]
        blank = mean(blanks) if blanks else None
        def calc(a, dilution):
            if a is None or blank is None:
                return None, None
            net = a - blank
            return net, max(0, (net+.0005)*dilution/.1749)

        for j, (t, amp, ec, a) in enumerate(zip(times, amps, ecs, absorb, strict=True)):
            row = first+j
            check([s[f"{c}{row}"].value for c in "ABCDEFGHIJK"] ==
                  [rid, t, f"{rid[-2:]}-{j}", 1000, None, None, 20, a, amp, ec, None], row)
            for col, v in zip("LMP", [*calc(a, 20), f"{rid}|{t}"]):
                values[s.title, f"{col}{row}"] = v
        net0, c0 = calc(absorb[1], 20)
        net1, c1 = calc(absorb[-1], 20)
        rc = 100*(1-c1/c0) if c0 else None
        for col,v in zip("F Y Z AA AB AC AD AE AG AH AI".split(),
                         [60, blank, absorb[1], absorb[-1], net0, net1, ecs[1], ecs[-1], c0, c1, rc],
                         strict=True):
            values[r.title, f"{col}{i}"] = v
        print(rid, "blank, C0, C60, Rc%", blank, c0, c1, rc)
        for row, t, sid, a, ec in (
            [(9, -5, "MF2-0", None, 340), (10, 0, "MF2-1", .4298, 303),
             (11, 60, "MF2-4", .5714, None)] if i == 13 else
            [(12, -5, "MF3-0", .0941, 90), (13, 0, "MF3-1", None, None),
             (14, 60, "MF3-3", .2727, 233)]
        ):
            check([slurry[f"{c}{row}"].value for c in "ABCDEFHIJ"] ==
                  [rid, t, sid, 1000 if a else None, None, None, a, ec, None], sid)
            for col,v in zip("KLN", [*calc(a, 10), f"{rid}|{t}"]):
                values[slurry.title, f"{col}{row}"] = v


def verify_dec24(q, r, s, slurry, values):
    """按作者 12.24 更正核算实取量。以终点取样前的液量独立验证取样后余量公式。"""
    check([q[f"L{i}"].value for i in (43,44,45)] == [.52,.65,.67], "纸质库存")
    rid = "T1224-M4"
    day = dt.datetime(2026,12,24)
    check([r[f"{col}15"].value for col in "ABDEHIJNOQWX"] ==
          [rid,day,day.replace(hour=16,minute=45),day.replace(hour=17,minute=15),
           "NCS1000",1,10,30,50,1.2,.0564,.0557], rid)
    blank = mean([.0564,.0557])
    def calc(a):
        return (a-blank+.0005)*20/.1749 if a else None
    for j,(t,a,ec) in enumerate([(-5,None,287),(0,.307,280),(15,.2341,158),(30,.2055,None)],59):
        check([s[c+str(j)].value for c in "ABCHJ"] == [rid,t,f"M4-{j-59}",a,ec], j)
        for col,v in zip("GLMP",[20 if a else None,a-blank if a else None,calc(a),f"{rid}|{t}"]):
            values[s.title,col+str(j)] = v
    for j,t,sid,a,ec in [(15,-5,"MF4-0",.2585,450),(16,30,"MF4-6",.2828,None)]:
        check([slurry[c+str(j)].value for c in "ABCHI"] == [rid,t,sid,a,ec], sid)
        for col,v in zip("GKLN",[20,a-blank,calc(a),f"{rid}|{t}"]):
            values[slurry.title,col+str(j)] = v
    for col,v in zip("F Y Z AA AB AC AD AE AG AH AI".split(),
                     [30,blank,.307,.2055,.307-blank,.2055-blank,280,None,
                      calc(.307),calc(.2055),100*(1-calc(.2055)/calc(.307))]):
        values[r.title,col+"15"] = v
    for ws,stop in [(s,62),(slurry,16)]:
        for j in range(4,stop+1):
            sampled = ws[f"H{j}"].value is not None and not (ws == s and j == 34)
            check(ws[f"D{j}"].value == (1000 if sampled else None), (ws.title,j,"实取量"))
    for i in range(9,16):
        rid = r[f"A{i}"].value
        taken = []
        for j in range(31,63):
            if s[f"A{j}"].value != rid:
                continue
            t = s[f"B{j}"].value
            c = values[s.title,f"M{j}"]
            vol = s[f"D{j}"].value
            if vol and t >= 0:
                taken.append((t,c))
            values[s.title,f"N{j}"] = len(taken) if j<38 or (vol and t>=0) else None
            values[s.title,f"O{j}"] = c/1000 if vol else None
        if i == 9:  # A05 未记实际结束时间
            continue
        init = values[r.title,f"AG{i}"]
        end = values[r.title,f"AH{i}"]
        check(equal(taken[-1][1], end) and r[f"O{i}"].value == 50, rid)
        mass = (50*init - (51-len(taken))*end - sum(c for _,c in taken[:-1]))/1000
        for col,v in zip(["AF","P","AJ","AK"],[len(taken),50-len(taken),mass,100*mass/(init*.05)]):
            values[r.title,col+str(i)] = v
        print(rid, "mL, mg N, Rm%", len(taken), mass, 100*mass/(init*.05))


def verify_dec25(q, r, s, slurry, values):
    """核对 12 月 25 日 T1225-M4 双平行吸光、取样量（排除 -5 min）与去除率。"""
    rid = "T1225-M4"
    day = dt.datetime(2026, 12, 25)
    check([r[f"{col}16"].value for col in "ABDEHIJNOQSWX"] ==
          [rid, day, day.replace(hour=13, minute=25), day.replace(hour=14, minute=55),
           "NCS1000", 1, 10, 30, 50, 1.2, 20, 0.0540, 0.0533], rid)
    check([q["L53"].value, q["M53"].value] == [0.0540, 0.0533], "QC 12.25 空白")
    blank = mean([0.0540, 0.0533])

    def calc(a):
        return (a - blank + 0.0005) * 20 / 0.1749

    pts = [
        (-5, "M4-0", 0.3139, 0.3142, 0,    265),
        ( 0, "M4-1", 0.3019, 0.3004, None, 289),
        (15, "M4-2", 0.2439, 0.2441, 4.18, 233),
        (30, "M4-3", 0.1814, 0.1859, 3.48, 143),
        (60, "M4-4", 0.0978, 0.0974, 2.36,  57),
        (90, "M4-5", 0.0662, 0.0711, 1.57,  15),
    ]
    taken = []
    for idx, (t, sid, a1, a2, amp, ec) in enumerate(pts):
        j = 63 + idx
        am = round(mean([a1, a2]), 6)
        check([q[f"L{54+idx}"].value, q[f"M{54+idx}"].value] == [a1, a2], f"QC {sid}")
        check([s[c + str(j)].value for c in "ABCDEFHIJ"] ==
              [rid, t, sid, 1000, 500, 10, am, amp, ec], j)
        c = calc(am)
        if t >= 0:
            taken.append((t, c))
        for col, v in zip("GLMNOP", [20, am - blank, c, len(taken) if t >= 0 else None, c / 1000, f"{rid}|{t}"]):
            values[s.title, col + str(j)] = v

    sl_pts = [
        (-5, "MF4-0", 0.2690, 0.2695, 384),
        (90, "MF4-5", 0.4668, 0.4612, 674),
    ]
    for idx, (t, sid, a1, a2, ec) in enumerate(sl_pts):
        j = 17 + idx
        am = round(mean([a1, a2]), 6)
        check([q[f"L{60+idx}"].value, q[f"M{60+idx}"].value] == [a1, a2], f"QC {sid}")
        check([slurry[c + str(j)].value for c in "ABCDEFHI"] ==
              [rid, t, sid, 1000, 500, 10, am, ec], j)
        for col, v in zip("GKLN", [20, am - blank, calc(am), f"{rid}|{t}"]):
            values[slurry.title, col + str(j)] = v

    c0, ct = taken[0][1], taken[-1][1]
    mass = (50 * c0 - (51 - len(taken)) * ct - sum(c for _, c in taken[:-1])) / 1000
    rm = 100 * mass / (c0 * 0.05)
    for col, v in zip("F P Y Z AA AB AC AD AE AF AG AH AI AJ AK".split(),
                      [90, 50 - len(taken), blank, mean([0.3019, 0.3004]), mean([0.0662, 0.0711]),
                       mean([0.3019, 0.3004]) - blank, mean([0.0662, 0.0711]) - blank, 289, 15,
                       len(taken), c0, ct, 100 * (1 - ct / c0), mass, rm], strict=True):
        values[r.title, col + "16"] = v
    print(rid, "mL, mg N, Rm%", len(taken), mass, rm)


def verify_dec28(q, r, s, slurry, values):
    """手记 M1/M5 身份待核。独立检查原始双读数、共用空白与 M5 缺零时。"""
    blank = mean([.0504, .0483])
    check([q["L63"].value, q["M63"].value] == [.0504, .0483], "12.28 空白")
    day = dt.datetime(2026, 12, 28)
    batches = [
        (1, 12, 17, 0, [321,338,300,307,286,263,None,546],
         [(2973,2980),(2654,2651),(2571,2566),(2488,2485),(2326,2341),(2224,2223),(2673,2691),(1632,1639)]),
        (5, 15, 55, 1.2, [360,287,191,145,98,55,655,None],
         [(2995,2988),None,(2238,2240),(1585,1601),(1249,1243),(998,994),(2726,2721),(2039,2047)]),
    ]
    for off, (num, hh, mm, voltage, ec, pairs) in enumerate(batches):
        rid, ix = f"T1228-M{num}", str(17+off)
        start = day.replace(hour=hh, minute=mm)
        check([r[col+ix].value for col in "ABDEIJNOQ"] ==
              [rid, day, start, start+dt.timedelta(hours=1), 1, 10, 30, 50, voltage], rid)
        check("待核" in r["H"+ix].value, rid+" 材料")
        for col, source, v in [("W","L",.0504),("X","M",.0483)]:
            check(r[col+ix].value == f"=标曲与质控_QC!${source}$63", rid+" 空白引用")
            values[r.title, col+ix] = v
        taken, points = [], {}
        for j, (minute, pair) in enumerate(zip([-5,0,15,30,45,60,-5,60],pairs)):
            line = 65+9*off+j
            feed = j < 6
            ws = s if feed else slurry
            row = str(69+6*off+j if feed else 19+2*off+j-6)
            label = f"M{num}-{j}" if feed else f"MF{num}-{0 if j==6 else 5}"
            reads = [a/10000 for a in pair] if pair else [None,None]
            check([q[f"L{line}"].value,q[f"M{line}"].value] == reads, label+" 双平行")
            check(q[f"K{line}"].value.startswith(label+" "), label)
            dil = (50 if j==7 else 20) if pair else None
            check([ws[c+row].value for c in "ABCDEF"] ==
                  [rid, minute, label, 1000 if pair else 0, None, None], label)
            if pair:
                check(ws["G"+row].value == dil, label+" 稀释倍数")
            check(ws[("J" if feed else "I")+row].value == ec[j], label+" 电导")
            avg = net = conc = None
            if pair:
                addr = f"标曲与质控_QC!L{line}:M{line}"
                check(ws["H"+row].value == f'=IF(COUNT({addr})=2,AVERAGE({addr}),"")', label+" 均值")
                avg = mean(reads)
                values[ws.title, "H"+row] = avg
                net = avg-blank
                conc = (net+.0005)*dil/.1749
            else:
                check(ws["H"+row].value is None, "M5 零时不得补测值")
            key = f"{rid}|{minute}"
            if feed:
                current = [None,7.35,3.60,3.05,2.50,None][j] if off else None
                check(ws["I"+row].value == current, label+" 手记电流")
                if minute >= 0 and pair:
                    taken.append(conc)
                points[minute] = avg, net, conc
                cols, vals = "LMNOP", [net,conc,len(taken) if minute>=0 else None,
                                      conc/1000 if pair else None,key]
                if not pair:
                    values[ws.title,"G"+row] = None
            else:
                cols, vals = "KLN", [net,conc,key]
            for col, value in zip(cols, vals, strict=True):
                values[ws.title, col+row] = value
        a0, net0, c0 = points[0]
        at, nett, ct = points[60]
        rc = mass = rm = None
        if c0 is not None:
            rc = 100*(1-ct/c0)
            mass = (50*c0 - (51-len(taken))*ct - sum(taken[:-1]))/1000
            rm = 100*mass/(.05*c0)
        for col, value in zip("F P Y Z AA AB AC AD AE AF AG AH AI AJ AK".split(),
                              [60,50-len(taken),blank,a0,at,net0,nett,ec[1],ec[5],
                               len(taken),c0,ct,rc,mass,rm], strict=True):
            values[r.title, col+ix] = value
        print(rid, "mL, mg N, Rm%", len(taken), mass, rm)



def verify_dec29(q, r, s, slurry, values):
    """12.29 两页手记。核对双管、时点及两侧浓度，G02 的初末样按作者确认归位。"""
    blanks = (.0538, .0552)
    check((q["L83"].value, q["M83"].value) == blanks, "12.29 空白")
    blank = mean(blanks)
    day = dt.datetime(2026, 12, 29)
    # QC 行、相对时间、电导、手记电流、倍数、原读数 × 10000。
    feed = [
        (85, -5, None, None, None, None), (86, 0, 619, 7, 50, (2764, 2782)),
        (87, 60, 284, 3.74, 20, (2753, 2751)),
        (91, -5, 861, None, None, None), (92, 0, 912, 13, 100, (2289, 2306)),
        (93, 60, 504, 5, 50, (2173, 2204)),
        (98, -5, 674, None, None, None), (99, 0, 550, 7, 50, (2882, 2865)),
        (100, 60, 286, 3.5, 20, (3065, 3059)),
    ]
    electrode = [
        (88, 0, 618, None, 50, (2433, 2439)), (89, 60, 990, None, 50, (3647, 3629)),
        (94, -5, 1095, None, None, None), (95, 0, None, None, 100, (2201, 2193)),
        (96, 60, 1954, None, 100, (2992, 2974)),
        (101, -5, 798, None, None, None), (102, 0, None, None, 50, (2580, 2578)),
        (103, 60, 1008, None, 100, (1994, 1988)),
    ]
    points = {}
    for ws, start, rows in [(s, 81, feed), (slurry, 23, electrode)]:
        for i, (j, minute, ec, amp, dil, pair) in enumerate(rows, start):
            n = 1 if j < 90 else 2 if j < 97 else 3
            rid = f"G{n:02d}"
            label = ("G" if ws == s else "GF") + f"{n}-{[-5, 0, 60].index(minute)}"
            reads = [a / 10000 for a in pair] if pair else [None, None]
            check(q[f"K{j}"].value == f"{label} ({minute} min)", (label, j))
            check([q[f"{c}{j}"].value for c in "LM"] == reads, (label, reads))
            vol = 1000 if pair else 0
            check([ws[f"{c}{i}"].value for c in "ABCDEF"] ==
                  [rid, minute, label, vol, None, None], (ws.title, i))
            check(ws[("J" if ws == s else "I")+str(i)].value == ec, (label, "电导"))
            avg = net = conc = None
            if pair:
                address = f"标曲与质控_QC!L{j}:M{j}"
                check(ws[f"H{i}"].value == f'=IF(COUNT({address})=2,AVERAGE({address}),"")', label)
                check(ws[f"G{i}"].value == dil, label+" 倍数")
                avg = mean(reads)
                values[ws.title, f"H{i}"] = avg
                net = avg - blank
                conc = (net + .0005) * dil / .1749
            else:
                check(ws[f"H{i}"].value is None and ws[f"G{i}"].data_type == "f", label+" 无读数")
            if ws == s:
                check(s[f"I{i}"].value == amp, label+" 电流")
                points[n, minute] = avg, net, ec, conc
                cum = None if minute < 0 else 1 if minute == 0 else 2
                cols, vals = "LMNOP", [net, conc, cum, conc/1000 if pair else None, f"{rid}|{minute}"]
            else:
                cols, vals = "KLN", [net, conc, f"{rid}|{minute}"]
            for col, value in zip(cols, vals, strict=True):
                values[ws.title, col+str(i)] = value
    for i, (hh, mm, target, volts) in enumerate([(13, 48, 65, 1.1), (15, 10, 100, 1.4),
                                                (16, 35, 65, 1.1)], 19):
        n = i - 18
        rid = f"G{n:02d}"
        start = day.replace(hour=hh, minute=mm)
        check([r[f"{c}{i}"].value for c in "ABDEGHIJLNOQS"] ==
              [rid, day, start, start+dt.timedelta(hours=1), "SCC", "NCS1000", 1, 10, 50,
               target, 50, volts, 20], rid+" 工况")
        for col, src, value in zip("WX", "LM", blanks):
            check(r[f"{col}{i}"].value == f"=标曲与质控_QC!${src}$83", rid+" 空白")
            values[r.title, f"{col}{i}"] = value
        a0, net0, ec0, c0 = points[n, 0]
        at, nett, ect, ct = points[n, 60]
        rc = mass = rm = count = left = None
        if c0 is not None:
            count, left = 2, 48
            rc = 100*(1-ct/c0)
            mass = .049*(c0-ct)
            rm = 100*mass/(.050*c0)
        for col, val in zip("F P Y Z AA AB AC AD AE AF AG AH AI AJ AK".split(),
                            [60, left, blank, a0, at, net0, nett, ec0, ect, count, c0, ct, rc, mass, rm],
                            strict=True):
            values[r.title, f"{col}{i}"] = val
        print(rid, "C0, Ct, mN, Rm%", c0, ct, mass, rm)


# 12.30 两张原始手记。作者确认先 G06、后 G04，手记样号 G4、G5 保留。
# 每批含进水 −5/0/60 min 及电极液 0/60 min。读数为两管原值乘 10000。
DEC30 = [
    ("G06", 4, (15, 25), 1.1, .5, 30, (None, 292, 114, 562, 614), (0, 3.55, 1.81),
     [(2772, 2754, 20), (2208, 2216, 10), (2469, 2471, 20), (1643, 1655, 50)]),
    ("G04", 5, (16, 55), 1.1, 1.5, 30, (None, 249, 20, 440, 624), (None, 6, None),
     [(2695, 2714, 20), (854, 839, 10), (2471, 2450, 20), (1985, 1977, 50)]),
]


def verify_dec30(q, r, s, slurry, values):
    blanks = (.0525, .0508)
    check((q["L105"].value, q["M105"].value) == blanks, "12.30 空白")
    day = dt.datetime(2026, 12, 30)
    blank = mean(blanks)
    for j, (rid, label, clock, volts, carbon, target, ec, amps, readings) in enumerate(DEC30):
        start = day.replace(hour=clock[0], minute=clock[1])
        n = 22 + j
        check([r[f"{c}{n}"].value for c in "ABDEGHIJLNOQS"] ==
              [rid, day, start, start+dt.timedelta(hours=1), "SCC", "NCS1000", carbon, 10,
               50, target, 50, volts, 20], rid+" 工况")
        for col, src, value in zip("WX", "LM", blanks):
            check(r[f"{col}{n}"].value == f"=标曲与质控_QC!${src}$105", rid+" 空白")
            values[r.title, f"{col}{n}"] = value
        check(q[f"K{106+6*j}"].value == rid, rid+" QC")
        feed = []
        for k, t in enumerate([-5, 0, 60, 0, 60]):
            ws = s if k < 3 else slurry
            row = 90+3*j+k if k < 3 else 31+2*j+k-3
            sample = ("G" if k < 3 else "GF") + f"{label}-{k if k < 3 else k-2}"
            qc = 107+6*j+k
            check(q[f"K{qc}"].value == f"{sample} ({t} min)", sample)
            check([ws[f"{c}{row}"].value for c in "ABCDEF"] ==
                  [rid, t, sample, 1000 if k else 0, None, None], sample)
            check(ws[("J" if k < 3 else "I") + str(row)].value == ec[k], sample+" 电导")
            avg = net = conc = None
            if k:
                a, b, mult = readings[k-1]
                addr = f"标曲与质控_QC!L{qc}:M{qc}"
                check([q[f"{c}{qc}"].value for c in "LM"] == [a/10000, b/10000], sample+" 平行")
                check(ws[f"G{row}"].value == mult, sample+" 倍数")
                check(ws[f"H{row}"].value == f'=IF(COUNT({addr})=2,AVERAGE({addr}),"")', sample+" 均值")
                avg = (a+b)/20000
                values[ws.title, f"H{row}"] = avg
                net = avg-blank
                conc = (net+.0005)*mult/.1749
            else:
                check(ws[f"H{row}"].value is None and ws[f"G{row}"].data_type == "f", sample)
            if ws == s:
                check(ws[f"I{row}"].value == amps[k], sample+" 电流")
                feed.append((avg, net, conc))
                cols, vals = "LMNOP", [net, conc, k or None, conc/1000 if k else None, f"{rid}|{t}"]
            else:
                cols, vals = "KLN", [net, conc, f"{rid}|{t}"]
            for col, val in zip(cols, vals, strict=True):
                values[ws.title, f"{col}{row}"] = val
        (_, (a0, net0, c0), (at, nett, ct)) = feed
        mass = .049*(c0-ct)
        rm = 100*mass/(.05*c0)
        for col, val in zip("F P Y Z AA AB AC AD AE AF AG AH AI AJ AK".split(),
                            [60, 48, blank, a0, at, net0, nett, ec[1], ec[2], 2, c0, ct,
                             100*(1-ct/c0), mass, rm], strict=True):
            values[r.title, f"{col}{n}"] = val
        print(rid, "C0, Ct, mN, Rm%", c0, ct, mass, rm)


def evaluate(w):
    check(
        w.sheetnames[:6]
        == ["标曲与质控_QC", "批次台账_Runs", "采样明细_Samples", "电极液明细_Slurry", "PLR_段汇总_Summary", "PLR_明细_Raw"],
        w.sheetnames,
    )
    q, r, s, slurry, summary, raw = w.worksheets[:6]
    base = openpyxl.load_workbook(ROOT / "原始录入/backups/实验记录录入表_20261220_231353.xlsx")
    template = base[s.title]
    check(s.max_column == 16 and s.max_row == 1000 and
          all(d.max <= 16 for d in s.column_dimensions.values()), "采样范围")
    check(slurry.dimensions == "A1:N1000" and
          all(d.max <= 14 for d in slurry.column_dimensions.values()), "电极液范围")
    for i in (2, 3):
        check([c.value for c in s[i]] == [c.value for c in template[i]], ("采样表头", i))
    for dest, src in zip("GKN", "GLP"):
        formula = template[src+"4"].value
        if dest == "K":
            formula = formula.replace("K4", "J4")
        check(slurry[dest+"4"].value == formula, ("电极液公式", dest))
    pilots = r["A11"].value == "P02"
    trials = r["A13"].value == TRIALS[0]
    dec28 = r["A17"].value == "T1228-M1"
    dec29 = r["A19"].value == "G01"
    dec30 = r["A22"].value == DEC30[0][0]
    last_run, last_feed = (23, 95) if dec30 else (21, 89) if dec29 else (18, 80) if dec28 else (16, 68)
    last_electrode = 34 if dec30 else 30
    plr = verify_plr(summary, raw)
    values = {}
    # 检查各行公式相对引用、绝对引用与空白模板覆盖范围。
    for ws, cols, last in [
        (q, ["H", "I"], 50),
        (r, ["F", "P"] + [get_column_letter(i) for i in range(25, 45)], 100),
        (s, list("GLMNOP"), 1000),
        (slurry, list("GKLN"), 1000),
    ]:
        for col in cols:
            origin = col + "4"
            net = {(s, "M"): "L", (slurry, "L"): "K"}.get((ws, col))
            trans = Translator(ws[origin].value, origin=origin)
            for i in range(4, last + 1):
                ref = col + str(i)
                if dec29 and col == "G" and (
                        (ws == s and 81 <= i <= last_feed) or (ws == slurry and 23 <= i <= last_electrode)
                ) and ws[f"H{i}"].value is not None:
                    continue  # 实测倍数在各日复核函数中逐行核对。
                if dec28 and (
                    (ws == s and 69 <= i <= 80) or (ws == slurry and 19 <= i <= 22)
                ) and col == "G" and not (ws == s and i == 76):
                    # 12.28 只记录稀释倍数，按手记核对，分取量与定容量留空。
                    continue
                if ws == s and col == "N" and 38 <= i <= last_feed or ws == r and (
                        col == "AJ" and 11 <= i <= last_run or ref == "AF10"):
                    check(ws[ref].data_type == "f" and '">=0"' in ws[ref].value, ref)
                    values[ws.title, ref] = None
                    continue
                if trials:
                    if col == "G" and ((ws == s and 50 <= i <= 58)
                                       or (ws == slurry and i in (10, 11, 12, 14))):
                        check(ws[ref].value == (20 if ws == s else 10), ref)
                        continue
                    if dec29 and ws == r and col == "AF" and 19 <= i <= last_run:
                        expected = Translator(r["AF18"].value, origin="AF18").translate_formula(ref)
                        check(ws[ref].value == expected, ref)
                        values[ws.title, ref] = None
                        continue
                    if ws == r and (ref in ("AF13", "AF14", "AF16") or (dec28 and ref in ("AF17", "AF18"))):
                        check(ws[ref].value == Translator(r["AF12"].value, origin="AF12").translate_formula(ref), ref)
                        values[ws.title, ref] = None
                        continue
                if pilots:
                    if ws == r and ref == "F11":
                        check(ws[ref].value == 60, ref)
                        continue
                    if col == "G" and ((ws == s and 38 <= i <= 49 and i not in (46,48))
                                       or (ws == slurry and i in (7,8))):
                        check(ws[ref].value == (20 if ws == s else 10), ref)
                        continue
                    if ws == r and ref in ("AF11","AF12"):
                        formula = ws[ref].value
                        check(ws[ref].data_type == "f" and "COUNTIFS" in formula and
                              f",A{i}," in formula and '">=0"' in formula and
                              '"<="&F' + str(i) in formula and "SUMIFS" in formula, ref)
                        values[ws.title,ref] = None
                        continue
                if net:
                    expected = concentration_formula(i, net)
                elif ws == s:
                    expected = template[ref].value
                    if trials and col == "N" and 50 <= i <= 58:
                        expected = f'=IF(NOT(ISNUMBER(D{i})),"",{expected[1:]})'
                elif ws == r and ref in ("AF9", "AF10"):
                    expected = guarded_volume(i, base[r.title][ref].value)
                else:
                    expected = trans.translate_formula(ref)
                check(ws[ref].data_type == "f" and ws[ref].value == expected, (ws.title, ref))
                values[ws.title, ref] = None
    for col, source in zip("Z AA AB AC AD AE AG AH".split(), "HHLLJJMM"):
        check(f"采样明细_Samples!${source}$4:${source}$1000" in r[col + "4"].value, col)
    for col, source in zip("AL AM AN AO AP AQ AR".split(), "DFIJOQR"):
        check(f"PLR_段汇总_Summary!${source}$4:${source}$500" in r[col + "4"].value, col)
    for col in ["AF", "AJ"]:
        check('"<="&ROUND(F4,1)' in r[col + "4"].value, col)
    k, b = verify_calibration(q, r, values)
    additions = ["T1228-M1", "T1228-M5"] if dec28 else []
    groups = ["G01", "G02", "G03"] if dec29 else []
    if dec30:
        groups.extend(rec[0] for rec in DEC30)
    check([r[f"A{i}"].value for i in range(4, 101) if r[f"A{i}"].value] == list(RUNS) + ["A05", "A06"] + (["P02","P03"] if pilots else []) + (list(TRIALS) + ["T1224-M4", "T1225-M4"] if trials else []) + additions + groups, "批次")
    check(
        [c.value for c in s["A"][3:] if c.value] == [rid for rid, v in RUNS.items() for _ in v[3]] + ["A05"]*3 + ["A06"]*4
        + (["P02"]*6 + ["P03"]*6 if pilots else []) + ([TRIALS[0]]*5 + [TRIALS[1]]*4 + ["T1224-M4"]*4 + ["T1225-M4"]*6 if trials else [])
        + [run for run in additions for _ in range(6)] + [run for run in groups for _ in range(3)],
        "采样批次",
    )
    check([s[f"{c}11"].value for c in "CDEF"] == ["A01-8", 1000, 1000, 10], "终点")
    check(
        [s[f"H{i}"].value for i in range(4, 31)]
        == [0.2771, None, None, 0.1166, None, 0.0726, 0.053, 0.0619] + [
            0.3048, None, None, 0.1912, None, 0.1415, 0.1278, None, 0.2344, 0.078, 0.0572,
            0.3059, 0.1532, 0.0834, 0.0742, None, 0.292, 0.1355, 0.0831,
        ],
        "吸光度",
    )
    volumes = [500] * 7 + [1000, 500, None, None, 500, None, 500, 500, None] + [
        500, 500, 1000, 500, 500, 500, 1000, 1000, 500, 500, 500
    ]
    volumes[23] = None  # A03 120 min 仅测电导
    check([s[f"D{i}"].value for i in range(4, 31)] == [1000 if s[f"H{i}"].value else None for i in range(4,31)], "实际取样量")
    for i, u in enumerate(volumes[8:], 12):
        check([s[f"{c}{i}"].value for c in "EF"] == [u, 10 if u else None], i)
    for i in range(5, 9):
        check([r[f"{c}{i}"].value for c in "WX"] == [0.059, 0.0589], i)
    check([r["W4"].value, r["X4"].value] == [0.0524, 0.0499], "空白")
    for i, (rid, (day, time, voltage, times, conductivity)) in enumerate(RUNS.items(), 4):
        rec = {c.column_letter: c.value for c in r[i]}
        start = dt.datetime.fromisoformat(f"2026-12-{day}T{time}")
        check(
            [rec[c] for c in "BDEHILNOQ"]
            == [
                start.replace(hour=0, minute=0),
                start,
                start + dt.timedelta(hours=2),
                "无炭" if rid == "A04" else "有炭",
                {"A03": 5, "A04": 0}.get(rid, 2),
                70,
                30,
                50,
                voltage,
            ],
            rid,
        )
        duration = round((rec["E"] - rec["D"]).total_seconds() / 60, 1)
        blanks = [rec[c] for c in "WX" if rec[c] is not None]
        blank = mean(blanks) if blanks else None
        samples = [
            (j, row) for j, row in enumerate(s.iter_rows(min_row=4, values_only=True), 4) if row[0] == rid
        ]
        check([x[1] for j, x in samples] == times and [x[9] for j, x in samples] == conductivity, rid)
        points, volume, loss = {}, 0.0, 0.0
        for j, x in samples:
            _, t, sid, u, v, flask, _, a, _, cond, override = x[:11]
            dil = flask * 1000 / v if flask and v else None
            base = override if override is not None else blank
            net = a - base if base is not None and a is not None else None
            conc = max(0, (net - b) * dil / k) if net is not None and dil else None
            if rid == "A04":
                check(dil == 20, (rid, t, "稀释倍数"))
            if net is not None and dil:
                # 按附件 H5 直接反算，沿用台账的负值截零规则。
                check(equal(conc, max(0, (net + 0.0005) / 0.1749 * dil)), (rid, t, "agy 标曲"))
            mass = conc * u / 1e6 if conc is not None and u else None
            cum = sum(row[3] or 0 for _, row in samples if row[1] <= t) / 1000
            for col, val in zip("GLMNOP", [dil, net, conc, cum, mass, f"{rid}|{t:g}"]):
                values[s.title, col + str(j)] = val
            if t <= duration:
                volume += (u or 0) / 1000
                loss += mass or 0
            points[t] = (a, net, cond, conc)
        vt = rec["O"] - volume
        first, last = points[0], points[duration]
        c0, ct = first[-1], last[-1]
        rc = removed = rm = None
        if c0 and ct is not None:
            initial, residual = c0 * rec["O"] / 1000, ct * vt / 1000
            rc = 100 * (1 - ct / c0)
            removed = initial - residual - loss
            rm = 100 * removed / initial
            print(
                rid,
                dict(
                    C0=c0,
                    Ct=ct,
                    Rc=rc,
                    initial=initial,
                    residual=residual,
                    known_samples=loss,
                    difference=removed,
                    Rm=rm,
                ),
            )
        vals = [
            duration,
            vt,
            blank,
            first[0],
            last[0],
            first[1],
            last[1],
            first[2],
            last[2],
            volume,
            c0,
            ct,
            rc,
            removed,
            rm,
        ]
        vals.extend(plr[rid][j] for j in (3, 5, 8, 9, 14, 16, 17))
        for col, val in zip(
            "F P Y Z AA AB AC AD AE AF AG AH AI AJ AK AL AM AN AO AP AQ AR".split(), vals, strict=True
        ):
            values[r.title, col + str(i)] = val
    for row in range(9, last_run+1):
        key = r[f"A{row}"].value
        if key in plr:
            for col, pos in zip("AL AM AN AO AP AQ AR".split(), (3,5,8,9,14,16,17)):
                values[r.title, col+str(row)] = plr[key][pos]
    verify_oc(r, s, slurry, values)
    if pilots:
        verify_pilots(q, r, s, slurry, values)
    if trials:
        verify_dec23(r, s, slurry, values)
        verify_dec24(q, r, s, slurry, values)
        verify_dec25(q, r, s, slurry, values)
    if dec28:
        verify_dec28(q, r, s, slurry, values)
    if dec29:
        verify_dec29(q, r, s, slurry, values)
    if dec30:
        verify_dec30(q, r, s, slurry, values)
        verify_sampling_windows(r, plr, values)
    found = set()
    for ws in w:
        for row in ws:
            for c in row:
                check(c.data_type != "e", (ws.title, c.coordinate))
                if c.data_type == "f":
                    check("#" not in c.value and "_xlfn." not in c.value, c.value)
                    found.add((ws.title, c.coordinate))
    check(found == set(values), found.symmetric_difference(values))
    return values


def compare(path, values):
    wb = openpyxl.load_workbook(path, data_only=True)
    for ws in wb:
        for row in ws:
            for c in row:
                check(c.data_type != "e", (ws.title, c.coordinate, c.value))
    for (title, ref), expected in values.items():
        actual = wb[title][ref].value
        check(equal(actual, expected), (title, ref, actual, expected))
    print(
        path.name,
        len(values),
        "formulas checked,",
        sum(x is not None for x in values.values()),
        "nonblank, 0 errors",
    )


def verify_isolation(root):
    baseline, fitted = [openpyxl.load_workbook(root / "out" / name, data_only=True)
                        for name in ("check.xlsx", "fit.xlsx")]
    q, r, s, slurry = fitted.worksheets[:4]
    recent = r["A17"].value == "T1228-M1"
    dec29 = r["A19"].value == "G01"
    dec30 = r["A22"].value == DEC30[0][0]
    last = 23 if dec30 else 21 if dec29 else 18 if recent else 16
    for ws, col, stop in [(s, "M", 95 if dec30 else 89 if dec29 else 80 if recent else 68),
                          (slurry, "L", 34 if dec30 else 30 if dec29 else 22 if recent else 18),
                          (r, "AG", last), (r, "AH", last)]:
        for i in range(4, stop + 1):
            ref = f"{col}{i}"
            check(ws[ref].value == baseline[ws.title][ref].value, ("历史标曲变化", ws.title, ref))
    k, b = linear_regression([0, .2, .5, 1, 1.5, 2], [0, .044, .104, .204, .304, .404])
    for ref, val in {"L5": k, "L6": b, "L17": .1749, "M17": -.0005, "L18": k, "M18": b}.items():
        check(equal(q[ref].value, val), ("标曲切换", ref))
    for ws, col, rows in [(s, "M", (96, 97)), (slurry, "L", (35, 36))]:
        for i in rows:
            check(equal(ws[f"{col}{i}"].value, (.2-b)/k*10), ("新批次浓度", ws.title, i))
    print("历史批次 / 电极液 Δ=0, CAL_NEW (blank and explicit) slope, intercept and concentrations OK")


def refresh(w, values, original, ignore_lock=False):
    from lxml import etree as et
    from import_plr import backup_workbook, check_workbook_locks

    office = (
        shutil.which("soffice")
        or Path.home() / ".cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override/soffice"
    )
    with tempfile.TemporaryDirectory(dir=BOOK.parent) as tmp:
        root = Path(tmp)
        src = root / "check.xlsx"
        w.save(src)  # 清空旧缓存，强制独立引擎重新求值
        # 两份独立副本。仅 fit 中添加模拟批次，覆盖默认与显式 CAL_NEW。
        q, r, s, slurry = w.worksheets[:4]
        for i in range(4, 51):
            q[f"D{i}"] = None
        for i, absorbance in enumerate([.05, .094, .154, .254, .354, .454], 4):
            q[f"D{i}"] = absorbance
        for i, j, js, version in [(24, 96, 35, None), (25, 97, 36, "CAL_NEW")]:
            rid = f"SIM_{i}"
            r[f"A{i}"], r[f"W{i}"], r[f"AS{i}"] = rid, .05, version
            for ws, row_idx in [(s, j), (slurry, js)]:
                for col, val in zip("ABEFH", [rid, 0, 1000, 10, .25]):
                    ws[f"{col}{row_idx}"] = val
        w.save(root / "fit.xlsx")
        w = openpyxl.load_workbook(src)
        # 在副本验证超时取样排除、单点空白覆盖、0 体积、退化标曲。
        s, q = w.worksheets[2], w.worksheets[0]
        for i in range(4, 51):
            q[f"D{i}"] = None
        for col, v in zip("ABDEFHK", ["A01", 121, 1000, 1000, 10, 0.1, 0.01]):
            s[col + "96"] = v
        s["D13"] = 0
        w.worksheets[3]["J5"] = .01
        w.worksheets[1]["E9"] = dt.datetime(2026, 12, 20, 20, 12)
        s["D34"] = 500
        for i in (4, 5, 6):
            q[f"C{i}"], q[f"D{i}"] = 0, 0.01
        w.save(root / "edge.xlsx")
        subprocess.run(
            [
                str(office),
                "-env:UserInstallation=" + (root / "profile").as_uri(),
                "--headless",
                "--convert-to",
                "xlsx",
                "--outdir",
                str(root / "out"),
                str(src),
                str(root / "edge.xlsx"),
                str(root / "fit.xlsx"),
            ],
            check=True,
            timeout=90,
        )
        compare(root / "out/check.xlsx", values)
        verify_isolation(root)
        edge = openpyxl.load_workbook(root / "out/edge.xlsx", data_only=True)
        for i, refs in enumerate(
            [["L5", "L6", "L7", "L11", "L12"], ["AF4", "P4", "AJ4", "AK4"], ["N13", "O13"]]
        ):
            for ref in refs:
                ws = edge.worksheets[i]
                expected = ({"L11": .1749, "L12": -.0005}.get(ref) if i == 0 else values[ws.title, ref])
                check(equal(ws[ref].value, expected), ref)
        check(
            equal(edge.worksheets[2]["L96"].value, 0.09) and edge.worksheets[2]["O96"].value > 0, "override"
        )
        a05 = edge.worksheets[1]
        check(a05["AF9"].value == 2 and a05["P9"].value == 48, "A05 模拟 60 min 终点")
        check(equal(a05["AJ9"].value, .049*(a05["AG9"].value-a05["AH9"].value)), "A05 质量账")
        check(edge.worksheets[1]["AF10"].value == 3.5, "A06 实取量变动")
        check(equal(edge.worksheets[3]["K5"].value, .0589), "电极单点空白")
        print("boundary, blank override, zero volume, degenerate calibration OK")
        # 仅更新原始 OOXML 的公式缓存，不用 Calc 另存版本替换工作簿。
        dest = root / BOOK.name
        ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
        sheets = {f"xl/worksheets/sheet{i}.xml": title for i, title in enumerate(w.sheetnames[:4], 1)}
        cached = openpyxl.load_workbook(BOOK, data_only=True)
        changed = 0
        with ZipFile(BOOK) as zin, ZipFile(dest, "w") as zout:
            for item in zin.infolist():
                body = zin.read(item)
                if item.filename in sheets:
                    tree = et.fromstring(body)
                    for f in tree.iter(ns + "f"):
                        c = f.getparent()
                        value = values[sheets[item.filename], c.get("r")]
                        # 保留已通过校验的旧缓存，避免浮点末位变化。
                        if equal(cached[sheets[item.filename]][c.get("r")].value, value):
                            continue
                        changed += 1
                        v = c.find(ns + "v")
                        if v is None:
                            v = et.SubElement(c, ns + "v")
                        if isinstance(value, dt.datetime):
                            value = to_excel(value)
                        c.set("t", "str" if value is None or isinstance(value, str) else "n")
                        v.text = "" if value is None else str(value)
                    body = et.tostring(tree, encoding="utf-8")
                zout.writestr(item, body)
        compare(dest, values)
        if not changed:
            check(BOOK.read_bytes() == original, "工作簿已更改")
            print("公式缓存与重算一致，无需覆写")
            return
        lock = check_workbook_locks(BOOK, ignore_lock=ignore_lock)
        check(not lock and BOOK.read_bytes() == original, lock or "工作簿已更改")
        print("Backup", backup_workbook(BOOK))
        shutil.copymode(BOOK, dest)
        os.replace(dest, BOOK)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="在副本上重算校验，通过后备份并刷新公式缓存")
    parser.add_argument("--book", type=Path, default=BOOK, help="指定待复核的工作簿副本")
    parser.add_argument("--ignore-lock", action="store_true", help="忽略残留锁文件（仍拦截 lsof 活锁）")
    parser.add_argument("--csv-dir", type=Path, default=CSV_ROOT, help="指定与台账对应的 PLR 导出目录")
    args = parser.parse_args()
    CSV_ROOT = args.csv_dir.resolve()
    BOOK = args.book.resolve()
    before = BOOK.read_bytes()
    workbook = openpyxl.load_workbook(BOOK)
    expected = evaluate(workbook)
    if args.refresh:
        refresh(workbook, expected, before, ignore_lock=args.ignore_lock)
    compare(BOOK, expected)
