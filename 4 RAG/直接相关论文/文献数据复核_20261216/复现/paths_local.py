"""目录均由本文件定位。所有表中 PDF 页指从封面起数的物理页。"""
from pathlib import Path
import os, csv, json, hashlib, re, unicodedata, tempfile
HERE=Path(__file__).resolve().parent
DATA=HERE.parent
SRC=DATA.parent
BASE=SRC.parent.parent
FIG=SRC/'FCDI除氨论文/论文用图_20261216'
DOC=BASE/'1论文写作与大纲/第1至2章_论文稿_20261216'
TABLE=DATA/'数据表'
RAW=BASE/'5全部文献'
SUP=RAW/'本地补充_20261216'
WORK=Path(os.environ.get('FCDI_CACHE',str(Path(tempfile.gettempdir())/'fcdi_lit_1216')))
OLD=SRC/'FCDI除氨论文/绘图交付/绘图数据总表.csv'
XLS=SRC/'FCDI除氨论文/FCDI除氨文献实验数据汇编.xlsx'
LOG=BASE/'2实验方案与数据/0原始数据/原始录入/实验记录录入表.xlsx'
PLAN=BASE/'1论文写作与大纲/FCDI低浓度除铵实验执行方案_2026-12-13修订.md'
for p in (WORK,TABLE,FIG,DOC):p.mkdir(parents=True,exist_ok=True)
def rel(p): return str(Path(p).relative_to(BASE))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write_csv(path,rows,fields=None):
    rows=list(rows)
    with Path(path).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f, fieldnames=fields or rows[0].keys(),extrasaction='ignore')
        w.writeheader(); w.writerows(rows)
def read_csv(path):
    with Path(path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def load(path):return json.loads(Path(path).read_text(encoding='utf8'))
def save(path,obj):Path(path).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf8')
def norm(s):
    return re.sub(r'\s+', ' ',unicodedata.normalize('NFKC',s.replace('-\n','').replace('\xad\n','').replace('\u200b','').replace('\xad','').replace('\x03','−').replace('\x01','−').replace('','fi').replace('','ft'))).strip()
def library():
    return {r['编号']:r for r in read_csv(TABLE/'01_文献目录.csv')}
def fileof(k):
    if k=='P17S':return BASE/next(x['文件'] for x in read_csv(TABLE/'02_文件对应.csv') if x['卷内码']=='L44')
    return BASE/library()[k]['本地来源']
def textpages(k):
    return [norm(s) for s in load(WORK/(k+'.json'))]
