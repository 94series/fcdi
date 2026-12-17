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
def bibliography(k):
    if k=='P38':return '牛文娟, 宋涛, 须吴潇, 等. 多孔炭流动电极对氮磷钾钙离子的电容去离子性能分析[J]. 农业工程学报, 2025, 41(5): 227-239. DOI:10.11975/j.issn.1002-6819.202409018.'
    if k=='T02':return '刘同辉. 流动电极电容去离子分离产乳酸发酵液中氮磷效能研究[D]. 无锡: 江南大学, 2025.'
    a=meta[k]
    authors=', '.join(refname(u) for u in a['author'][:3])
    if len(a['author'])>3:authors+=', et al'
    if k=='A04':authors=authors.replace('JOO CHOI H','CHOI H J')
    t=clean(a['title'][0])
    t=t.replace('NH<sub>4</sub><sup>+</sup>','NH₄⁺').replace('K<sub>2</sub>Ti<sub>2</sub>O<sub>5</sub>','K₂Ti₂O₅').replace('NiCo2S4','NiCo₂S₄').replace('NH2-MIL','NH₂-MIL')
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
    p=next((FIG if i[0]=='2' else DOC/'第一章插图').glob('图'+i+'_*.png'))
    with Image.open(p) as im:a,b=im.size
    return str(p),b/a
for chap in (1,2):
    for l in (HERE/f'第{chap}章_正文.md').read_text().splitlines():
        l=l.strip()
        if not l:continue
        if l.startswith('#'):
            h,s=l.split(' ',1)
            loc=s.split('　')[0];last=loc
            blocks.append(dict(t='h'+str(len(h)),s=s));continue
        if l.startswith('!'):
            key,c,e,w=l[1:].split('|')
            loc=key;id=key[1:]
            u=dict(t='fig' if key.startswith('图')else 'tab',n=id,c=refs(c),e=e)
            if u['t']=='fig':
                u['w']=int(w);u['path'],u['ratio']=img(id)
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

