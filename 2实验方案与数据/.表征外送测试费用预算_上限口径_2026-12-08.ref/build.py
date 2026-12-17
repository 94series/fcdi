try:
    import openpyxl
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "openpyxl>=3.1.0"])
    import openpyxl

import json
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.properties import PageSetupProperties
from openpyxl.utils import get_column_letter

MAT_DIR = "/Users/csb/project/毕业论文/.sheet-materials/20261208_210454"
OUTPUT = "/Users/csb/project/毕业论文/2实验方案与数据/表征外送测试费用预算_上限口径_2026-12-08.xlsx"
TITLE = "外送表征测试费用预算表（上限口径）"


def xl_color(css_hex: str) -> str:
    value = css_hex.removeprefix("#").upper()
    if len(value) != 6:
        raise ValueError(f"Expected #RRGGBB, got: {css_hex}")
    return "FF" + value


XL_PRIMARY = xl_color("#4472C4")
XL_TITLE = xl_color("#2F5597")
XL_LIGHT = xl_color("#D9E2F3")
XL_CALC = xl_color("#F2F2F2")
XL_WHITE = xl_color("#FFFFFF")
XL_TEXT = xl_color("#1A1A1A")
XL_MUTED = xl_color("#595959")
XL_BORDER = xl_color("#BFBFBF")

thin_side = Side(style="thin", color=XL_BORDER)
grid = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
money_fmt = "¥#,##0"

with open(MAT_DIR + "/price_data.json", encoding="utf-8") as fh:
    payload = json.load(fh)
rows = payload["rows"]
meta = payload["meta"]

# ---- 布局锚点（改数据行数也只需改这里） ----
R_TITLE = 1
R_META = 2
R_HEADER = 3
R_FIRST = R_HEADER + 1
R_LAST = R_FIRST + len(rows) - 1
R_TOTAL = R_LAST + 1
R_FOOT = R_TOTAL + 1
C_LAST = 8

wb = Workbook()
ws = wb.active
ws.title = "费用预算（上限）"
wb.properties.title = TITLE
wb.properties.subject = "6 个蟹壳炭样品外送表征测试费用上限预算（e测试平台券前原价）"

widths = {"A": 6, "B": 22, "C": 46, "D": 11, "E": 8, "F": 13, "G": 13, "H": 48}
for col, width in widths.items():
    ws.column_dimensions[col].width = width

# ---- 标题区 / 口径说明区 ----
ws.merge_cells(start_row=R_TITLE, start_column=1, end_row=R_TITLE, end_column=C_LAST)
ws.merge_cells(start_row=R_META, start_column=1, end_row=R_META, end_column=C_LAST)
ws.merge_cells(start_row=R_TOTAL, start_column=1, end_row=R_TOTAL, end_column=3)
ws.merge_cells(start_row=R_FOOT, start_column=1, end_row=R_FOOT, end_column=C_LAST)

ws.cell(R_TITLE, 1, TITLE)
ws.cell(R_META, 1, meta["note_line"])
ws.cell(R_TOTAL, 1, "合计（预算上限）")
ws.cell(R_FOOT, 1, meta["foot_line"])

ws.row_dimensions[R_TITLE].height = 34
ws.row_dimensions[R_META].height = 34
ws.row_dimensions[R_HEADER].height = 28
for r in range(R_FIRST, R_LAST + 1):
    ws.row_dimensions[r].height = 48
ws.row_dimensions[R_TOTAL].height = 28
ws.row_dimensions[R_FOOT].height = 40

# 标题 / 说明 / 表尾的样式
c = ws.cell(R_TITLE, 1)
c.font = Font(name="微软雅黑", size=16, bold=True, color=XL_WHITE)
c.alignment = Alignment(horizontal="center", vertical="center")
c.fill = PatternFill("solid", fgColor=XL_TITLE)

c = ws.cell(R_META, 1)
c.font = Font(name="微软雅黑", size=9.5, color=XL_TEXT)
c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
c.fill = PatternFill("solid", fgColor=XL_LIGHT)

c = ws.cell(R_FOOT, 1)
c.font = Font(name="微软雅黑", size=9, color=XL_MUTED)
c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
c.fill = PatternFill("solid", fgColor=XL_CALC)

headers = ["序号", "测试项目", "最贵计价口径（规格 / 条件）", "单价（元）", "数量", "小计（元）", "周期（工作日）", "数据交付要求 / 备注"]
for col, name in enumerate(headers, start=1):
    c = ws.cell(R_HEADER, col, name)
    c.font = Font(name="微软雅黑", size=10.5, bold=True, color=XL_WHITE)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.fill = PatternFill("solid", fgColor=XL_PRIMARY)
    c.border = grid

# ---- 明细区 ----
for i, row in enumerate(rows):
    r = R_FIRST + i
    values = [row["seq"], row["item"], row["spec"], row["unit_price"], row["count"], None, row["cycle"], row["note"]]
    for col, value in enumerate(values, start=1):
        if col == 6:
            continue
        c = ws.cell(r, col, value)
        c.font = Font(name="微软雅黑", size=10, color=XL_TEXT)
        c.border = grid
        if col in (1, 7):
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        elif col in (2, 3, 8):
            c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
        else:
            c.alignment = Alignment(horizontal="right", vertical="center")
    ws.cell(r, 4).number_format = money_fmt
    ws.cell(r, 5).number_format = "0"
    ws.cell(r, 4).fill = PatternFill("solid", fgColor=XL_LIGHT)
    ws.cell(r, 5).fill = PatternFill("solid", fgColor=XL_LIGHT)
    # 计算列：小计 = 单价 × 数量
    c = ws.cell(r, 6, f"=D{r}*E{r}")
    c.font = Font(name="微软雅黑", size=10, bold=True, color=XL_TEXT)
    c.alignment = Alignment(horizontal="right", vertical="center")
    c.number_format = money_fmt
    c.fill = PatternFill("solid", fgColor=XL_CALC)
    c.border = grid

# ---- 合计区 ----
ws.cell(R_TOTAL, 5, f"=SUM(E{R_FIRST}:E{R_LAST})")
ws.cell(R_TOTAL, 6, f"=SUM(F{R_FIRST}:F{R_LAST})")
ws.cell(R_TOTAL, 7, "最长 8")
ws.cell(R_TOTAL, 8, "24 样次测试 + 6 份谱拟合；不含加急费")
for col in range(1, C_LAST + 1):
    c = ws.cell(R_TOTAL, col)
    c.font = Font(name="微软雅黑", size=10.5, bold=True, color=XL_WHITE)
    c.fill = PatternFill("solid", fgColor=XL_TITLE)
    c.border = grid
    if col in (1, 5, 7):
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    elif col in (6,):
        c.alignment = Alignment(horizontal="right", vertical="center")
    else:
        c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
ws.cell(R_TOTAL, 5).number_format = "0"
ws.cell(R_TOTAL, 6).number_format = money_fmt

# 合并区的边框补齐（保证打印/预览时外框完整）
for r, end_col in ((R_TITLE, C_LAST), (R_META, C_LAST), (R_TOTAL, 3), (R_FOOT, C_LAST)):
    for col in range(1, end_col + 1):
        ws.cell(r, col).border = grid

# ---- 打印与展示设置 ----
ws.page_setup.orientation = "landscape"
ws.page_setup.paperSize = ws.PAPERSIZE_A4
ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 1
ws.print_area = f"A1:H{R_FOOT}"
ws.print_options.horizontalCentered = True
ws.page_margins.left = 0.3
ws.page_margins.right = 0.3
ws.page_margins.top = 0.4
ws.page_margins.bottom = 0.4
ws.sheet_view.showGridLines = False
ws.sheet_properties.tabColor = XL_PRIMARY

wb.save(OUTPUT)
print("saved:", OUTPUT, "rows:", len(rows), "total_row:", R_TOTAL)
