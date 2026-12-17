"""从带文献键的中文稿生成 Word 排版数据、顺序编码文献表和引文定位清单。"""
from paths_local import *
from PIL import Image
from collections import defaultdict
import html
lib=library();meta=load(HERE/'公开书目.json')
blocks=[];citeorder=[];locations=defaultdict(list)
def refname(a):
    last=a['family'].upper().strip()
    val=a.get('given','').strip()
    initials=' '.join('-'.join(l[0].upper() for l in re.split('[-‐‑]',q) if l) for q in re.split(r'[ .]+',val) if q)
    return last+' '+initials
def clean(s):return re.sub(r'\s+',' ',html.unescape(s)).strip()

lib['EMERSON1975']={'DOI':'10.1139/f75-274','本地来源':''}
def sentence(title):
    keep=set('Ca Na Mg Mn Ni Co Fe Ti Al Cr Cu Zn Si Pb Cd Li NH Cl NO PO SO CO OH'.split()) | {'pH','Na','Fe','Box','Behnken','CapAmm','MXene','MgO','NaCl','CoN','CNTs','Al'}
    def word(m):
        w=m[0]
        if w in keep or w.isupper() or any(c.isdigit() for c in w):return w
        return w.capitalize() if not m.start() or title[:m.start()].rstrip().endswith(':') else w.lower()
    return re.sub(r'[A-Za-z][A-Za-z0-9₀-₉]*',word,title)
def bibliography(k):
    if k=='EMERSON1975':return 'EMERSON K, RUSSO R C, LUND R E, et al. Aqueous ammonia equilibrium calculations: Effect of pH and temperature[J]. Journal of the Fisheries Research Board of Canada, 1975, 32(12): 2379-2383. DOI:10.1139/f75-274.'
    if k in ('M18','R10'):
        a=lib[k]; city='南京' if k=='R10' else '无锡'
        return f"{a['首作者']}. {a['题名']}[D]. {city}: {a['期刊或学校']}, {a['年份']}."

    if k=='P38':return '牛文娟, 宋涛, 须吴潇, 等. 多孔炭流动电极对氮磷钾钙离子的电容去离子性能分析[J]. 农业工程学报, 2025, 41(5): 227-239. DOI:10.11975/j.issn.1002-6819.202409018.'
    if k=='T02':return '刘同辉. 流动电极电容去离子分离产乳酸发酵液中氮磷效能研究[D]. 无锡: 江南大学, 2025.'
    a=meta[k]
    authors=', '.join(refname(u) for u in a['author'][:3])
    if len(a['author'])>3:authors+=', et al'
    if k=='A04':authors=authors.replace('JOO CHOI H','CHOI H J')
    t=clean(a['title'][0])
    t=t.replace('NH<sub>4</sub><sup>+</sup>','NH₄⁺').replace('K<sub>2</sub>Ti<sub>2</sub>O<sub>5</sub>','K₂Ti₂O₅').replace('NiCo2S4','NiCo₂S₄').replace('NH2-MIL','NH₂-MIL')
    t=sentence(t.replace('NH4+','NH₄⁺').replace('Ca2+/Na+','Ca²⁺/Na⁺'))
    j=clean(a['container-title'][0])
    vol=a['volume']+('('+a['issue']+')' if a['issue'] else '')
    year=(a['published-print'] or a['published'])['date-parts'][0][0];pages=a['page'] or a['article-number']
    assert str(year)==lib[k]['年份'] and pages and not re.search(r'<|>|&amp;',t)
    return f"{authors}. {t}[J]. {j}, {year}, {vol}: {pages}. DOI:{a['DOI']}."
def repl(m):
    ns=[]
    for k in m[1].split(','):
        assert k in lib
        if k not in citeorder:citeorder.append(k)
        if loc not in locations[k]:locations[k].append(loc)
        ns.append(citeorder.index(k)+1)
    return '['+','.join(str(n)for n in sorted(ns))+']'
def refs(s):return re.sub(r'\{\{([A-Z0-9,]+)\}\}',repl,s)
def img(i):
    files={
        '1.1':'不同温度和pH下NH4与NH3形态分布','1.2':'CDI_MCDI与FCDI离子分离原理对比',
        '1.3':'FCDI六种组合运行模式','1.4':'SCC模式下的装置结构与离子迁移','1.5':'研究技术路线',
        '2.1':'活化温度与孔容','2.2':'评价时间与氨氮去除率','2.3':'外加电压和碳质量分数与铵去除率','2.4':'电极液盐浓度与铵迁移及选择性'}
    p=(FIG if i[0]=='2' else DOC/'第一章插图')/f'图{i}_{files[i]}.png'
    with Image.open(p) as im:a,b=im.size
    return str(p),b/a

from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
def equation(src,num):
    path=WORK/f'eq{num}.png'
    expr=re.sub(r'\\mathrm ([A-Za-z])',r'\\mathrm{\1}',src.replace(r'\displaystyle',''))
    math_to_image('$'+expr+'$',path,prop=FontProperties(size=13,math_fontfamily='stix'),dpi=900,format='png')
    with Image.open(path) as im:
        return dict(t='eq',n=num,path=str(path),w=im.width*25.4/900,ratio=im.height/im.width)
def inline(m):
    base,_,sub=m[1].partition('_')
    base=base.replace(r'\nu','ν')
    sub=sub.replace(r'\mathrm','').replace('{','').replace('}','').strip().replace('NH_4^+','NH₄⁺').replace('Na^+','Na⁺')
    return '⟦'+base+';'+sub+'⟧'
for chap in (1,2):
    lines=iter((HERE/f'第{chap}章_正文.md').read_text().splitlines())
    for l in lines:
        l=l.strip()
        if not l:continue
        if l=='$$':
            rows=[]
            while (line:=next(lines).strip())!='$$':rows.append(line)
            num=re.fullmatch(r'（(\d+\.\d+)）',next(lines).strip())[1]
            blocks.append(equation(' '.join(rows),num));continue
        l=re.sub(r'\$([^$]+)\$',inline,l).replace('NH4+与NH3','NH₄⁺与NH₃')
        l=re.sub(r'(?<![A-Za-z])((?:Δm|SEC|[vVMmCwνt])_(?:slurry,t|feed,[0t]|add|el|[NfCis]))(?![A-Za-z])',inline,l)
        if l.startswith('#'):
            h,s=l.split(' ',1)
            loc=s.split('　')[0];last=loc
            blocks.append(dict(t='h'+str(len(h)),s=s));continue
        if l.startswith('!'):
            key,c,e,w=l[1:].split('|')
            loc=key;id=key[1:]
            u=dict(t='fig' if key.startswith('图')else 'tab',n=id,c=refs(c),e=e)
            if u['t']=='fig':
                u['path'],u['ratio']=img(id)
                with Image.open(u['path']) as im:u['w']=min(int(w),im.width*25.4/600)
            else:
                u['widths']=[int(x)for x in w.split(',')];assert sum(u['widths'])==100;u['rows']=[]
            blocks.append(u);continue
        if l.startswith('|'):
            row=refs(l[1:-1]).split('|')
            assert len(row)==len(u['widths']),row
            u['rows'].append(row);continue
        if l.startswith('>'):
            u['note']=refs(l[1:].strip());continue
        loc=last
        blocks.append(dict(t='p',s=refs(l)))
result=[];books=[]
origin=defaultdict(list)
origin['EMERSON1975'].append('式（1.3）温度关系，期刊页码 2379–2383，按 DOI 核对书目')
for name in ('04_实验组.csv','09_综述及方法.csv'):
    for row in read_csv(TABLE/name):origin[row['编号']].append(row['原文位置'])
for i,k in enumerate(citeorder,1):
    r=lib[k];b=bibliography(k)
    result.append(dict(引文序号='['+str(i)+']',文献编号=k,引用位置='、'.join(locations[k]),书目信息=b,DOI=r['DOI'],主文路径=r['本地来源'],原文定位=' / '.join(origin[k]),补充材料路径=rel(fileof('P17S')) if k=='P17' else ''))
    books.append(dict(k=k,i=i,b=b))
write_csv(TABLE/'12_章节引文对照.csv',result)
data=dict(title='氮掺杂蟹壳炭流动电极电容去离子分离回收废水中铵的性能与响应面优化',body=blocks,books=books)
save(WORK/'draft.json',data)
print(len(blocks),'个正文块',len(citeorder),'篇文献',len([u for u in blocks if u['t']=='fig']),'图',len([u for u in blocks if u['t']=='tab']),'表')

