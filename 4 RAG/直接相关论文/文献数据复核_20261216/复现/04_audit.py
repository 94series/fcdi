"""对定量摘录做原文定位、表间一致性校验。文本数字核对不用于判断试验归属。"""
from paths_local import *
from collections import Counter,defaultdict
from decimal import Decimal
import itertools
import numpy as np
from openpyxl import load_workbook
lib=library();idx=read_csv(TABLE/'02_文件对应.csv')
groups=read_csv(TABLE/'04_实验组.csv')
samples=read_csv(TABLE/'05_指标长表.csv')
code={r['实验组']:r for r in groups};fig=read_csv(FIG/'作图数据.csv')
assert fig==[v for v in samples if v['图号']]
assert all(x['编号'] in lib and (BASE/x['文件']).exists() for x in idx)
assert set(r['编号'] for r in samples)=={k for k,r in lib.items() if r['文献组'] not in ['未纳入','综述与方法']}
assert len({r['DOI'].lower().strip() for r in lib.values() if r['DOI']})==sum(bool(r['DOI']) for r in lib.values())
cache={};check=[]
def numbers(s):
    s=s.replace('1 574 m2','1574 m2')  # L109 国标千位分隔符
    return {Decimal(x) for x in re.findall(r'(?<![.0-9])\d+(?:\.\d+)?',re.sub(r'(\d)\. +(?=\d)',r'\1.',s.replace('× 10−3','e-3')))} | {Decimal(x.replace(' ','').replace('×10−','e-')) for x in re.findall(r'\d+\.\d+\s*×\s*10−\d+',s)}
def pages_for(s):
    if 'PDF ' not in s:return [1]
    p=s.split('PDF ')[1]
    nums=[int(i) for i in re.split('[–、]',re.match(r'[\d、–]+',p)[0])]
    return list(range(nums[0],nums[-1]+1)) if '–' in re.match(r'[\d、–]+',p)[0] else nums
for i,v in enumerate(samples,1):
    k=v['编号'];desc=v['原文位置']
    assert code[v['实验组']]['编号']==k and (BASE/lib[k]['本地来源']).exists()
    r=dict(序号=i,编号=k,实验组=v['实验组'],指标=v['指标'],数值=v['数值'],单位=v['单位'],原文位置=desc,取值方式=v['取值方式'],核对方式='',数值位置='',正负值位置='')
    if '读' in v['取值方式']:
        r.update(核对方式='依原图标尺读取',数值位置=('补充图 S1' if k=='P17' else '图2d' if k=='P07' else '图14' if k=='P23' else '图6d' if v['自变量']=='流量' else '图6f'))
    else:
        if k not in cache:cache[k]={j:numbers(t) for j,t in enumerate(textpages(k),1)}
        pp=pages_for(desc)
        marks=[]
        for col,c in [('数值','数值位置'),('正负值','正负值位置')]:
            if v[col]=='' or not v[col]:continue
            a=Decimal(v[col]);found=[j for j in pp if a in cache[k][j]]
            if found:
                r[c]='、'.join(map(str,found)) if fileof(k).suffix.lower()=='.pdf' else '本地全文'
                marks.append(True)
            else:
                marks.append(False)
                print('定位例外',i,k,v['指标'],a,desc,[j for j,s in cache[k].items() if a in s][:4])
        r['核对方式']='原文对应页数值匹配' if all(marks) else '另查原页'
    check.append(r)
write_csv(TABLE/'08_原文定位.csv',check)
print('核查',Counter(r['核对方式']for r in check))
# 当前试验记录和备选设计仅核计方法，排除任何模拟数据。
wb=load_workbook(LOG,data_only=True,read_only=True)
raw=[r for r in list(wb['批次台账_Runs'].values)[3:] if r[0]]
print('台账',[(x[0],x[5:19]) for x in raw[:4]])
wb.close()
runs={}
for ln in PLAN.read_text().replace('−','-').splitlines():
    if ln.startswith('| G') and re.search(r'G[01]\d ',ln):
        cols=[s.strip()for s in ln.strip('|').split('|')]
        for idx in (0,4):
            if cols[idx] and cols[idx][1:].isdigit():runs[cols[idx]]=list(map(int,cols[idx+1:idx+4]))
X=np.array([runs[k] for k in sorted(runs)])
assert X.shape==(17,3)
z=np.column_stack((np.ones(len(X)),X,X[:,0]*X[:,1],X[:,1]*X[:,2],X[:,0]*X[:,2],X*X))
rank=int(np.linalg.matrix_rank(z));nuniq=len(np.unique(X,axis=0));centers=sum(np.all(X==0,axis=1))
assert (rank,nuniq,centers)==(10,13,5)
assert all((x*x).sum() in (0,2) for x in X)
print('设计', dict(运行数=len(X),不同组合数=nuniq,秩=rank,残差自由度=len(X)-rank,纯误差自由度=len(X)-nuniq,失拟自由度=nuniq-rank))
save(WORK/'设计核对.json',dict(文件=rel(PLAN),运行数=len(X),不同组合数=nuniq,秩=rank,残差自由度=len(X)-rank,纯误差自由度=len(X)-nuniq,失拟自由度=nuniq-rank))
print('图中原表/原文/估读',Counter(r['取值方式'] for r in fig))
print('分组',Counter(r['文献组']for r in lib.values()))

