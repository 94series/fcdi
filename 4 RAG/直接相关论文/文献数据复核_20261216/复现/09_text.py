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
# K18、K37 本地为在线优先版，卷页按 ACS 正式目录补齐。
extra={
'K18':'KIM T, GORSKI C A, LOGAN B E. Ammonium removal from domestic wastewater using selective battery electrodes[J]. Environmental Science & Technology Letters, 2018, 5(9): 578-583. DOI:10.1021/acs.estlett.8b00334.',
'K22':'SEFFAR Y, MOUTANASSIM L, EL KASSAOUI M, et al. Ammonia removal from water by capacitive deionization using N-doped carbon derived from ZIF-8[J]. Langmuir, 2026, 42(12): 8606-8621. DOI:10.1021/acs.langmuir.5c06636.',
'K23':'LEWIS P, PEREZ E, PIKTUS A, et al. Retrieval-augmented generation for knowledge-intensive NLP tasks[C]//Advances in Neural Information Processing Systems: Vol. 33. Curran Associates, 2020: 9459-9474.',
'K27':'XU B, WU G, LI Z, et al. Towards domain-adapted large language models for water and wastewater management: Methods, datasets and benchmarking[J]. npj Clean Water, 2025, 8: 82. DOI:10.1038/s41545-025-00509-8.',
'K28':'LIN F, LUO Z, MA B, et al. Water-MAS: A multi-agent LLM framework with instruction-data decoupling for smart water management[J]. Water Research, 2026, 302: 126163. DOI:10.1016/j.watres.2026.126163.',
'K34':'LUO L, YU H-Q. Coexisting ion concentration polarization in ammonia recovery via flow-electrode CDI: Impacts, mechanisms, and optimizations[J]. Environmental Science & Technology, 2025, 59(25): 13054-13062. DOI:10.1021/acs.est.5c02340.',
'K35':'YAO S, ZHAO J, YU D, et al. ReAct: Synergizing reasoning and acting in language models[C]//The Eleventh International Conference on Learning Representations. OpenReview.net, 2023.',
'K36':'POLAK M P, MORGAN D. Extracting accurate materials data from research papers with conversational language models and prompt engineering[J]. Nature Communications, 2024, 15: 1569. DOI:10.1038/s41467-024-45914-8.',
'K37':'ZHAI M, ZENG Q, QIU R, et al. WaterRAG: A multiagent retrieval-augmented generation framework to support water industry transitions to net-zero[J]. Environmental Science & Technology, 2026, 60(15): 11529-11541. DOI:10.1021/acs.est.5c15806.',
'K38':'TAKAHARA W, YAMAGUCHI Y, OGANO M, et al. Materials dual-source knowledge retrieval-augmented generation for local large language models in photocatalysts[J]. Journal of Chemical Information and Modeling, 2025, 65(24): 13098-13114. DOI:10.1021/acs.jcim.5c01941.',
'K39':'TARPEH W A, CHEN X. Making wastewater obsolete: Selective separations to enable circular water treatment[J]. Environmental Science and Ecotechnology, 2021, 5: 100078. DOI:10.1016/j.ese.2021.100078.',
'K40':'MENG J, SHI X, WANG S, et al. Application of electrodialysis technology in nutrient recovery from wastewater: A review[J]. Journal of Water Process Engineering, 2024, 65: 105855. DOI:10.1016/j.jwpe.2024.105855.'
}
proposal=BASE/'1论文写作与大纲/归档/开题最终/程思博-1202420296-开题报告.md'
for k,b in extra.items():
    lib[k]={'本地来源':rel(next(RAW.glob('本地补充_开题报告/'+k+'_*.pdf'))),'DOI':b.partition(' DOI:')[2].rstrip('.')}
entries=dict(re.findall(r'^\[(\d+)\] (.+)$',proposal.read_text(),re.M))
proposal_doi={
    1:'10.1038/ngeo325',2:'10.1021/acsenergylett.4c01391',3:'10.1021/jacsau.2c00138',
    4:'10.1038/s41893-024-01423-6',5:'10.1021/acs.est.9b00603',6:'10.1038/s41893-024-01420-9',
    9:'10.1016/j.joule.2024.11.005',10:'10.1021/acs.est.7b05488',13:'10.1039/C3EE24443A',
    21:'10.1016/j.apenergy.2020.114616',27:'10.1039/C5EE00519A',
    65:'10.1038/s41467-024-45563-x',66:'10.1038/s41524-025-01719-x'}
for n,doi in proposal_doi.items():
    k='K27S' if n==27 else f'K{n:02}'
    authors,title=entries[str(n)].split('. ',1)
    title,j=title.split('[J]. ')
    title=sentence(title.replace('Pathway s','Pathways').replace(' :',':'))
    j=re.sub(r'([,:]) *(?=\d)',r'\1 ',j.replace('- ','-'))
    if n==13:authors='JEON S-I, PARK H-R, YEO J-G, et al'
    extra[k]=f'{authors}. {title}[J]. {j} DOI:{doi}.'
    lib[k]={'本地来源':rel(proposal),'DOI':doi}
chinese={
    'CN2023':'生态环境部. 2023年生态环境统计年报[R]. 北京: 生态环境部, 2024.',
    'GB18918':'国家环境保护总局, 国家质量监督检验检疫总局. 城镇污水处理厂污染物排放标准: GB 18918—2002[S]. 北京: 中国环境科学出版社, 2002.',
    'GB3838':'国家环境保护总局, 国家质量监督检验检疫总局. 地表水环境质量标准: GB 3838—2002[S]. 北京: 中国环境科学出版社, 2002.',
}
for k in chinese:lib[k]={'DOI':'','本地来源':''}
def bibliography(k):
    if k in chinese:return chinese[k]
    if k in extra:return extra[k]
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
        assert k in lib,k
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
    source={'2.2':'2.3','2.3':'2.4','2.4':'2.2'}.get(i,i)
    p=(FIG if i[0]=='2' else DOC/'第一章插图')/f'图{source}_{files[source]}.png'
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
for chap in range(1,6):
    lines=iter((HERE/f'第{chap}章_正文.md').read_text().splitlines())
    for l in lines:
        l=l.strip().replace('（evidence_quote）', '')
        if not l:continue
        if l=='$$':
            rows=[]
            while (line:=next(lines).strip())!='$$':rows.append(line)
            num=re.fullmatch(r'（(\d+\.\d+)）',next(lines).strip())[1]
            blocks.append(equation(' '.join(rows),num));continue
        l=l.replace('NH4+与NH3','NH₄⁺与NH₃')
        assert l.count('$')%2==0,l
        if l.startswith('!占位|'):
            blocks.append(dict(t='slot',s=refs(l.split('|',1)[1])));continue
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
            if blocks[-1]['t'] in ('fig','tab') and 'note' not in blocks[-1]:
                blocks[-1]['note']=refs(l[1:].strip())
            else:blocks.append(dict(t='p',s=refs(l[1:].strip())))
            continue
        loc=last
        blocks.append(dict(t='p',s=refs(l)))
result=[];books=[]
origin=defaultdict(list)
for k in chinese:origin[k].append('作者提供的核定书目：'+chinese[k])
origin['EMERSON1975'].append('式（1.3）温度关系，期刊页码 2379–2383，按 DOI 核对书目')
for name in ('04_实验组.csv','09_综述及方法.csv'):
    for row in read_csv(TABLE/name):origin[row['编号']].append(row['原文位置'])
for i,k in enumerate(citeorder,1):
    if k in extra:origin[k].append('PDF 首页' if lib[k]['本地来源'].endswith('.pdf') else f'开题报告参考文献 [{int(k[1:3])}]')
    r=lib[k];b=bibliography(k)
    result.append(dict(引文序号='['+str(i)+']',文献编号=k,引用位置='、'.join(locations[k]),书目信息=b,DOI=r['DOI'],主文路径=r['本地来源'],原文定位=' / '.join(origin[k]),补充材料路径=rel(fileof('P17S')) if k=='P17' else ''))
    books.append(dict(k=k,i=i,b=b))
write_csv(TABLE/'12_章节引文对照.csv',result)
data=dict(title='氮掺杂蟹壳炭流动电极电容去离子分离回收废水中铵的性能与响应面优化',body=blocks,books=books)
# 同一份表格数据同时供 Word 和独立 Markdown 使用。
glossary="""# 主要符号与缩略语对照表

## 主要缩略语对照表

缩略语|英文全称|中文名称
AC|Activated carbon|活性炭
AEM|Anion exchange membrane|阴离子交换膜
BBD|Box–Behnken design|Box–Behnken 试验设计
BET|Brunauer–Emmett–Teller method|布鲁纳–埃米特–特勒法
CB|Carbon black|炭黑
CDI|Capacitive deionization|电容去离子
CE|Charge efficiency|电荷效率
CEM|Cation exchange membrane|阳离子交换膜
CF|Concentration factor|富集倍数
CV|Cyclic voltammetry|循环伏安法
DO|Dissolved oxygen|溶解氧
ED|Electrodialysis|电渗析
EIS|Electrochemical impedance spectroscopy|电化学阻抗谱
FCDI|Flow-electrode capacitive deionization|流动电极电容去离子
FTIR|Fourier transform infrared spectroscopy|傅里叶变换红外光谱
GCD|Galvanostatic charge–discharge|恒流充放电
HRTEM|High-resolution transmission electron microscopy|高分辨透射电子显微术
ICC|Isolated closed cycle|独立闭合循环
LLM|Large language model|大语言模型
MCDI|Membrane capacitive deionization|膜电容去离子
NCS|Nitrogen-doped crab shell carbon|氮掺杂蟹壳炭
OC|Open cycle / open circuit|开式循环／外电路开路
RAG|Retrieval-augmented generation|检索增强生成
RSM|Response surface methodology|响应面法
SC|Single cycle|单循环
SCC|Short-circuited closed cycle|短路闭合循环
⟦SEC;N⟧|Specific energy consumption for nitrogen removal|单位氮去除能耗
SEM|Scanning electron microscopy|扫描电子显微术
VFA|Volatile fatty acid|挥发性脂肪酸
XPS|X-ray photoelectron spectroscopy|X 射线光电子能谱
XRD|X-ray diffraction|X 射线衍射

## 主要符号及物理量说明表

符号|物理意义|单位
⟦α;NH₄⁺⟧，⟦α;NH₃⟧|铵离子、游离氨分别占总氨的摩尔分数|1
pH|溶液的酸碱度|1
⟦K;a⟧，p⟦K;a⟧|铵离子的酸解离常数及其负常用对数|1
⟦T;⟧|热力学温度|K
⟦C;feed,0⟧，⟦C;feed,t⟧|淡水侧初始及运行至 t 时的氨氮质量浓度|mg N/L
⟦C;slurry,t⟧|运行至 t 时浆料液相的氨氮质量浓度|mg N/L
⟦V;f⟧|淡水侧循环水体积|L
⟦R;⟧|按淡水侧浓度降幅计算的氨氮去除率|%
⟦Δm;N⟧|淡水侧去除的氮量（扣除取样带出的氮）|mg N
⟦A;⟧|铵迁移所经阳离子交换膜的有效面积|m²
⟦t;⟧|运行时间|min
⟦v;N⟧|单位有效膜面积的平均除铵速率|mg N/(m²·min)
⟦t;s⟧，⟦τ;⟧|评价时段的秒数、电流积分的时间变量|s
⟦I;⟧(⟦τ;⟧)|外电路瞬时电流|A
⟦U;⟧，⟦U;⟧(⟦τ;⟧)|电池两端电压及其瞬时值|V
⟦F;⟧|法拉第常数（96 485 C/mol）|C/mol
⟦M;N⟧，⟦M;i⟧|氮与组分 i 的摩尔质量|g/mol
CE|以淡水侧氨氮去除量计算的电荷效率|%
⟦SEC;N⟧|电化学单元去除单位质量氮的耗电量|kWh/kg N
CF|浆料液相与初始进水的氨氮浓度比|1
⟦C;N⟧|以氮计的氨氮质量浓度|mg N/L
⟦C;i⟧|铵离子或铵盐组分 i 的质量浓度|mg/L
⟦ν;N⟧|每个离子或化学式单元所含的氮原子数|1
⟦m;C⟧，⟦m;add⟧，⟦m;el⟧|主体炭、固体导电添加剂和电极液的质量|g
⟦w;s⟧|浆料中总固体的质量分数|%
⟦R;NH₄⁺⟧，⟦R;Na⁺⟧|同一时段内铵离子与钠离子的去除率|%
⟦S;NH₄⁺/Na⁺⟧|铵对钠的选择性系数|1
⟦R;C⟧|按淡水侧氨氮浓度降幅计算的去除率|%
⟦R;m⟧|经取样修正的氨氮质量去除率|%
⟦m;carbon⟧|主体炭与炭黑的总质量|g
⟦L;0⟧|单位总碳质量对应的初始进水氮量|mg N/g
⟦q;t⟧|运行至 t 时单位总碳质量对应的去除氮量|mg N/g
"""
data['front']=[]
md=['# 主要符号与缩略语对照表']
for block,widths in zip(glossary.split('\n## ')[1:],([13,55,32],[23,57,20]),strict=True):
    title,content=block.strip().split('\n\n')
    rows=[line.split('|') for line in content.splitlines()]
    data['front'].append(dict(c=title,widths=widths,rows=rows,front=True))
    md.extend(['','## '+title,''])
    for j,row in enumerate(rows):
        line='| '+' | '.join(row)+' |'
        md.append(re.sub(r'⟦([^;]+);([^⟧]*)⟧',lambda m:m[1]+('<sub>'+m[2]+'</sub>' if m[2] else ''),line))
        if not j:md.append('|:---:|:---|:---|')
(WORK/'主要符号与缩略语对照表.md').write_text('\n'.join(md)+'\n')
save(WORK/'draft.json',data)
print(len(blocks),'个正文块',len(citeorder),'篇文献',len([u for u in blocks if u['t']=='fig']),'图',len([u for u in blocks if u['t']=='tab']),'表')

