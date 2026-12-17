"""补全静态 DOI 及原文件超链接，按 OOXML 顺序写入，再核对保存后的实际单元格。"""
from paths_local import *
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E
from openpyxl import load_workbook
import subprocess,sys,urllib.parse
tabs=load(WORK/'book.json')
result=WORK/'FCDI除铵及材料机理文献数据.xlsx'
tools=Path(os.environ.get('SKXL',str(Path.home()/'.codex/plugins/cache/openai-primary-runtime/spreadsheets/26.1215.10338/skills/spreadsheets')))/'container_tools'
ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
pkg='{http://schemas.openxmlformats.org/package/2006/relationships}'
rns='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
def dump(e):return E.tostring(e,xml_declaration=True,encoding='utf-8',standalone=True)
def col(i):return chr(65+i)
with ZipFile(WORK/'work.xlsx') as z:pack={p:z.read(p)for p in z.namelist()}
links={};printargs=[];sty=['--middle']
for j,s in enumerate(tabs,1):
    tab=s['name'];filename=f'xl/worksheets/sheet{j}.xml';rels=f'xl/worksheets/_rels/sheet{j}.xml.rels'
    sht=E.fromstring(pack[filename]);relfile=E.fromstring(pack[rels]);count=0
    ls=E.Element(ns+'hyperlinks',nsmap={'r':rns})
    for i,row in enumerate(s['rows'],6):
        for m,lab in enumerate(s['fields'],1):
            v=row[m-1]
            if not v or lab not in ('DOI','相对论文根目录'):continue
            if lab=='DOI':
                assert v.lower().startswith('10.')
                target='https://doi.org/'+urllib.parse.quote(str(v),safe='()/:.-_')
            else:
                assert (BASE/v).is_file()
                target=urllib.parse.quote(os.path.relpath(BASE/v,DATA),safe='/.-_')
            count+=1
            rid='rIdSource'+str(count);ref=col(m)+str(i)
            E.SubElement(relfile,pkg+'Relationship',Id=rid,Type=rns+'/hyperlink',Target=target,TargetMode='External')
            h=E.SubElement(ls,ns+'hyperlink',ref=ref,tooltip='查看出版信息' if lab=='DOI' else '打开本地原文')
            h.set('{'+rns+'}id',rid);links[tab,ref]=target
    if count:
        before={'printOptions','pageMargins','pageSetup','headerFooter','rowBreaks','colBreaks','drawing','legacyDrawing','extLst','tableParts'}
        sht.insert(next((ix for ix,e in enumerate(sht)if E.QName(e).localname in before),len(sht)),ls)
        pack[filename]=dump(sht);pack[rels]=dump(relfile)
    rule=['--print-'+s['role'],tab];printargs.extend(rule);sty.extend(rule+['--gutter',tab+'!A','--title',tab+'!B2:'+col(len(s['fields']))+'2'])
with ZipFile(result,'w',compression=ZIP_DEFLATED) as z:
    for p,b in pack.items():z.writestr(p,b)
def run(fn,args):
    c=subprocess.run([sys.executable,str(tools/fn),str(result)]+args,capture_output=True,text=True)
    (WORK/(fn+'.log')).write_text(c.stdout+c.stderr)
    print(fn,c.returncode,(c.stdout+c.stderr)[-550:])
    return c.returncode
if tools.exists():
    assert not run('set_default_font.py',['--middle']+printargs)
    # 已有打印区域后，再生成一次标题行名称，使首次与重复保存的名称顺序一致。
    assert not run('set_default_font.py',['--middle']+printargs)
    check1=run('check_style.py',sty);check2=run('check_formulas.py',[])
w=load_workbook(result);assert w.sheetnames==[t['name']for t in tabs]
for s in tabs:
    ws=w[s['name']];assert ws.freeze_panes==col(s['freeze'])+'6',(s['name'],ws.freeze_panes)
    assert ws['B3'].value==ws.title and ws['B2'].value==s['title']
    assert len(ws.tables)==1 and next(iter(ws.tables.values())).autoFilter is not None
    for i,row in enumerate([s['fields']]+s['rows'],5):
        for j,val in enumerate(row,2):
            x=ws.cell(i,j)
            assert x.data_type not in ('e','f') and val==x.value,(s['name'],x.coordinate,val,x.value)
            if (ws.title,x.coordinate)in links:assert x.hyperlink.target==links[ws.title,x.coordinate]
print('已核对工作表、单元格、筛选、冻结、超链接',len(tabs),len(links))
if tools.exists():assert check1==check2==0

