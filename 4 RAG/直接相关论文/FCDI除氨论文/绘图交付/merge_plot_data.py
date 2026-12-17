#!/usr/bin/env python3
"""Merge the three reviewed figure-data CSVs into one workbook and long CSV."""
from pathlib import Path
import csv, json
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT=Path(__file__).resolve().parent
SOURCES=['fig2_1_2_5_data.csv','fig2_2_2_3_2_4_data.csv','fig2_6_data.csv']
UNIFIED=['record_id','figure_id','panel','paper_id','series_id','param','factor_value','factor_unit','response_name','response_value','response_unit','time_min','operation_mode','material','fixed_conditions','value_status','source_ref','notes','source_csv','source_row']
rows=[]; raw=[]; report={'sources':{},'review_notes':[]}
for source in SOURCES:
    with (ROOT/source).open(encoding='utf-8-sig',newline='') as f:
        data=list(csv.DictReader(f))
    report['sources'][source]={'rows':len(data),'columns':list(data[0])}
    for i,r in enumerate(data,2):
        panel=r.get('panel','')
        if source=='fig2_6_data.csv':
            figure='fig2_6'
        elif panel.startswith('fig2_'):
            figure=panel[:5]
        else:
            parts=panel.split('.')
            figure='fig'+parts[0]+'_'+parts[1][0] if len(parts)>1 and parts[1] else 'fig2_6'
        # Figure 2.1/2.5 panels are encoded by their data category.
        if source=='fig2_1_2_5_data.csv':
            figure='fig2_1' if panel.startswith('fig2_1') else 'fig2_5'
        series=r.get('series_id') or r.get('series') or r.get('exp_group_id','')
        status=r.get('value_status','')
        if source=='fig2_1_2_5_data.csv': status='estimated' if r.get('results_est_read')=='是' else ''
        note=r.get('notes') or r.get('note','')
        unified={
            'record_id':f'R{len(rows)+1:04d}','figure_id':figure,'panel':panel,
            'paper_id':r.get('paper_id',''),'series_id':series,
            'param':r.get('factor') or r.get('param',''),
            'factor_value':r.get('factor_value') or r.get('levels',''),
            'factor_unit':r.get('factor_unit') or r.get('unit',''),
            'response_name':r.get('response') or r.get('response_name',''),
            'response_value':r.get('response_value',''),
            'response_unit':r.get('response_unit',''),
            'time_min':r.get('time_min',''),
            'operation_mode':r.get('mode') or r.get('mode_class',''),
            'material':r.get('material',''),
            'fixed_conditions':r.get('fixed_conditions') or r.get('conditions',''),
            'value_status':status,
            'source_ref':r.get('source_fig_page') or r.get('source',''),
            'notes':note,'source_csv':source,'source_row':i,
        }
        # Canonical short mode labels; verbose classifications remain in Raw_Combined.
        mode=unified['operation_mode']
        if mode.startswith('SCC'): unified['operation_mode']='SCC'
        elif mode.startswith('ICC'): unified['operation_mode']='ICC'
        elif mode.startswith('单路串联'): unified['operation_mode']='SC'
        rows.append(unified)
        raw.append({'record_id':unified['record_id'],**{'orig_'+k:v for k,v in r.items()}})
with (ROOT/'绘图数据总表.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=UNIFIED);w.writeheader();w.writerows(rows)
wb=Workbook();ws=wb.active;ws.title='Unified_Long'
for stale in ['Raw_Combined','Field_Map','README']:
    if stale in wb.sheetnames: del wb[stale]
ws.delete_rows(1,ws.max_row)
ws.append(UNIFIED)
for r in rows:ws.append([r[k] for k in UNIFIED])
ws2=wb.create_sheet('Raw_Combined');raw_fields=list(raw[0])
ws2.append(raw_fields)
for r in raw:ws2.append([r.get(k,'') for k in raw_fields])
ws3=wb.create_sheet('Field_Map');ws3.append(['统一字段','来源字段/规则','说明'])
for field in UNIFIED:
    ws3.append([field,'各源CSV同义字段映射；原字段保留于Raw_Combined','缺失留空；分类行和流程行可无响应数值'])
ws4=wb.create_sheet('README')
for row in [
    ['项目','FCDI除氨图2.1–2.6绘图数据总表'],
    ['记录数',len(rows)],
    ['来源','fig2_1_2_5_data.csv、fig2_2_2_3_2_4_data.csv、fig2_6_data.csv'],
    ['使用','按figure_id和panel筛选；不同工况不直接作因果比较'],
    ['值状态','exact=正文精确；estimated=图估读；converted=换算或派生值'],
    ['注意','图2.1/2.5含分类、流程和参数梯度记录，不一定有响应值'],
    ['审核修正','P07富集时间12h=720min；P10=ICC；P17=SC；P23浓度基准不明不统一换算'],
]:ws4.append(row)
for sheet in wb:
    sheet.freeze_panes='A2'
    sheet.auto_filter.ref=sheet.dimensions
    for cell in sheet[1]:
        cell.font=Font(bold=True,color='FFFFFF')
        cell.fill=PatternFill('solid',fgColor='264653')
        cell.alignment=Alignment(wrap_text=True,vertical='center')
    for col in range(1,sheet.max_column+1):
        sheet.column_dimensions[get_column_letter(col)].width=24 if col>3 else 16
    for row in sheet.iter_rows(min_row=2):
        for cell in row:cell.alignment=Alignment(wrap_text=True,vertical='top')
wb.save(ROOT/'绘图数据总表.xlsx')
report.update({'total_rows':len(rows),'rows_by_figure':{f:sum(r['figure_id']==f for r in rows) for f in sorted({r['figure_id'] for r in rows})},'review_notes':['P07 enrichment duration corrected to 720 min','P10 operation mode corrected to ICC','P17 operation mode corrected to SC','Derived enrichment factors marked converted','P23 ambiguous concentration not forced onto a unified axis'],'validation':{'record_ids_unique':len({r['record_id'] for r in rows})==len(rows),'figure_ids':sorted({r['figure_id'] for r in rows})}})
(ROOT/'merge_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report['rows_by_figure'],ensure_ascii=False), 'total',len(rows))
