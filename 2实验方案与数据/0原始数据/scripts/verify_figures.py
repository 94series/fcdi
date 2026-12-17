"""复核两幅图的实际交付文件及其数据来源。"""

import csv
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

import fitz
import openpyxl
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "论文级图表"
SKILL = Path.home() / ".agents/skills/scientific-visualization/scripts"


def run(script, *args):
    return json.loads(subprocess.check_output([sys.executable, SKILL / script, *args], text=True))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(stem):
    manifest = FIG / (stem + ".export.json")
    meta = json.loads(manifest.read_text(encoding="utf-8"))
    check(manifest.stat().st_mode & 0o777 == 0o644, manifest)
    check("/tmp/" not in str(meta) and len(meta["outputs"]) == 3, manifest)
    prov = meta["provenance"]
    for name, sha in prov["sha256"].items():
        p = Path(name)
        check(p.resolve().is_relative_to(ROOT) and hashlib.sha256(p.read_bytes()).hexdigest() == sha, p)
    for item in meta["outputs"]:
        ext = item["format"]
        p = Path(item["path"])
        check(
            p == FIG / (stem + "." + ext)
            and p.stat().st_mode & 0o777 == 0o644
            and item["size_bytes"] == p.stat().st_size,
            p,
        )
        opts = (
            ["--mode", "RGB", "--min-dpi", "600", "--alpha-policy", "forbid", "--target-width-mm", "176"]
            if ext == "png"
            else []
        )
        report = run("image_metadata.py", p, "--format", ext, *opts)
        check(report["screening_summary"]["fail"] == 0, report["checks"])
        m = report["metadata"]
        if ext == "png":
            check(m["dpi_x"] >= 600 and m["dpi_y"] >= 600 and not m["has_alpha"], m)
            print(p.name, m["width_px"], m["height_px"], m["mode"], m["dpi_x"], "dpi")
        if ext == "svg":
            check(m["image_element_count"] == 0 and m["text_element_count"] > 0, m)
            print(p.name, m["text_element_count"], "editable text elements")
        if ext == "pdf":
            check(m["font_resources"]["all_embedded"], m)
            fonts = PdfReader(p).pages[0]["/Resources"]["/Font"]
            for ref in fonts.values():
                descendant = ref.get_object()["/DescendantFonts"][0].get_object()
                check(
                    descendant["/Subtype"] == "/CIDFontType2"
                    and "/FontFile2" in descendant["/FontDescriptor"],
                    ref,
                )
            with fitz.open(p) as doc:
                page = doc[0]
                chars = [c for span in page.get_texttrace() for c in span["chars"]]
                check(not page.get_images() and any(0x4E00 <= c[0] <= 0x9FFF for c in chars), p)
                check(all(c[1] > 0 and c[0] not in (0xFFFD, 0x25A1) for c in chars), p)
                print(p.name, len(fonts), "TrueType fonts,", len(chars), "glyphs, 0 missing")
    return prov


def main():
    for colors, role, bg in [
        ("0072B2 009E73 1F2937", "graphical", "FFFFFF"),
        ("0072B2 005D40 1F2937", "normal-text", "FFFFFF"),
        ("005D40 1F2937", "normal-text", "F3F4F6"),
    ]:
        args = [v for color in colors.split() for v in ("--color", color)]
        result = run(
            "palette_audit.py", *args, "--role", role, "--background", bg, "--fail-on", "background"
        )
        pairs = result["pairs"]
        check(not result["grayscale_screen"]["review_count"], pairs)
        print(
            role,
            bg,
            [c["contrast_against_background"] for c in result["palette"]["colors"]],
            "min ΔL*",
            min(p["grayscale_delta_lstar"] for p in pairs),
        )
    first = audit("fig1_desalination_conductivity_comparison")
    second = audit("fig2_NH4_removal_and_electrical_response")
    wb = openpyxl.load_workbook(ROOT / "原始录入/实验记录录入表.xlsx", data_only=True)
    runs, samples = wb.worksheets[1:3]
    for key, col in [
        ("Vt_mL", "P"),
        ("difference_including_unmeasured_N_mg", "AJ"),
        ("Rm_estimate_pct", "AK"),
        ("Rc_pct", "AI"),
    ]:
        check(math.isclose(second["mass_balance_A01"][key], runs[col + "4"].value, abs_tol=1e-10), key)
    for prov, fields, n in [
        (first, {"feed_cond_uS_cm": "J"}, 19),
        (second, {"dilution_D": "G", "delta_A": "L", "conc_clamped_mgN_L": "M", "sampled_N_mg": "O"}, 8),
    ]:
        with open(prov["derived_table"], encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        check(len(rows) == n, "CSV rows")
        for row in rows:
            matches = [
                i
                for i in range(4, 23)
                if samples[f"A{i}"].value == row["RunID"]
                and samples[f"B{i}"].value == float(row["time_min"])
            ]
            check(len(matches) == 1, row)
            for key, col in fields.items():
                x = samples[col + str(matches[0])].value
                check(row[key] == "" if x is None else math.isclose(x, float(row[key]), abs_tol=5e-5), row)
    print("manifest, hashes, 0644, 27 table rows and mass balance OK")


if __name__ == "__main__":
    main()
