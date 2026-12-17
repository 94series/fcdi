"""为 Excel 编排可筛选的工作表。原文页码为从封面起计的物理页。"""
from paths_local import *
from collections import Counter,defaultdict
import math
lib=library();g=read_csv(TABLE/'04_实验组.csv');v=read_csv(TABLE/'05_指标长表.csv')
qc=read_csv(TABLE/'08_原文定位.csv');doi={r['编号']:r for r in read_csv(TABLE/'03_DOI书目核对.csv')}
refs={
'M02':('养分回收的材料与运行条件','PDF 1 摘要及图文摘要','按储盐机制区分碳电极与发生氧化还原反应的电极','P10、P14'),
'M04':('构型及操作参数','PDF 1 题名与摘要','区分电流、电压、流动方式和电极固含量','P09、P16、P19'),
'M11':('混合盐中选择性的来源','PDF 1 摘要','分别考察材料与膜的贡献，并记录竞争离子','P08、P17'),
'A08':('水中铵的吸附回收','PDF 1 摘要','从材料容量、离子竞争与再生评价吸附剂','P13、P14'),
'L34':('流动电极选择性分离','PDF 1 摘要','将多离子体系的迁移与电吸附分开分析','L59、L88'),
'L35':('膜材料和膜组件的选择性','PDF 1 图文摘要','区分膜本身的选择性与液膜室、多室构型的作用','P05、P08、P19'),
'L56':('废水氨回收路线','PDF 1 摘要，4 研究背景','区分进水氮的去除、富集和形成产品三个环节','A05、P31、P32'),
'L62':('浆态电极组成与流动特性','PDF 1–2','结合导电性、黏度和团聚解释浆料固含量的影响','P16、L77'),
'L95':('从孔结构到电极反应','PDF 1 摘要','把材料性质、颗粒传导和电池性能作为三类证据','L87、P18、L63'),
'R01':('可比的脱盐性能指标','本地 Markdown，摘要','记录分离程度、处理通量和能耗的计算分母','P21、P25'),
'R02':('电容去离子的基本原理','本地 Markdown，第5.1节','以电双层储荷解释多孔炭的离子吸附','M14、L08'),
'R04':('电容去离子的离子选择性','本地 Markdown，摘要及选择性定义','比较选择性前先明确目标离子、竞争离子及其初始比例','L75、P17'),
'R05':('流动电极的循环和再生','本地 Markdown，图6及相邻正文','按两股浆料离开电极室后的流向区分 ICC、SCC 和 SC','P07、P17、L27'),
'R07':('电荷转移与离子储存','本地 Markdown，机理分类图','区分电双层储荷、表面氧化还原、离子嵌入和转化','M12、P10')}
assert set(refs)=={k for k,r in lib.items() if r['文献组']=='综述与方法'}
review=[dict(编号=k,首作者=lib[k]['首作者'],年份=lib[k]['年份'],主题=t,用于判断=b,原始研究示例=c,原文位置=p) for k,(t,p,b,c) in refs.items()]
write_csv(TABLE/'09_综述及方法.csv',review)
grp={r['实验组']:r for r in g}
labs=defaultdict(list);temp=defaultdict(list)
for r in g:
    labs[r['编号']].append(r['实验组'])
    temp[r['编号']].append(r)
listpaper=[];orig=[]
for k,r in lib.items():
    a=temp[k][0] if temp[k] else {}
    topic=refs.get(k,('','','',''))
    summary='排除' if r['文献组']=='未纳入' else (a.get('用途') or '机理和方法')
    listpaper.append(dict(编号=k,文献组=r['文献组'],首作者=r['首作者'],年份=r['年份'],技术体系=r['体系'],研究对象=r['研究对象'],提取主题=r['提取主题'],实验组='、'.join(labs[k]),代表工况=a.get('固定条件',''),参数或对照=a.get('参数或对照',''),代表结果=a.get('定量结果',topic[2]),对照与说明=a.get('对照或限制',topic[3]),原文位置=a.get('原文位置',topic[1]),题名=r['题名'],期刊或学校=r['期刊或学校'],DOI=r['DOI']))
    d=doi.get(k,{})
    if k=='P38':d=dict(卷='41',期='5',页码或文章号='227-239')
    orig.append(dict(编号=k,首作者=r['首作者'],年份=r['年份'],题名=r['题名'],期刊或学校=r['期刊或学校'],卷=d.get('卷',''),期=d.get('期',''),页或文章号=d.get('页码或文章号',''),DOI=r['DOI'],核对来源='原文、Crossref' if k in doi else '本地原件',对应文件码=r['合并索引'],主文件页数=r['页数'],相对论文根目录=r['本地来源']))
write_csv(TABLE/'10_文献概览.csv',listpaper)
write_csv(TABLE/'11_书目索引.csv',orig)
valrows=[];plot=[]
for a,b in zip(v,qc,strict=True):
    assert a['编号']==b['编号'] and a['指标']==b['指标'] and a['数值']==b['数值']
    r=dict(a,页内匹配位置=b['数值位置'])
    if r['取值方式']=='原文明列' and '模型' in r['指标']:r['取值方式']='原文模型预测'
    valrows.append({key:r[key] for key in '编号 实验组 自变量 水平 水平单位 时间 指标 数值 单位 正负值 下端 上端 取值方式 原文位置 图号 系列 页内匹配位置'.split()})
    if a['图号']:
        plot.append({key:r[key] for key in '图号 编号 实验组 系列 自变量 水平 水平单位 时间 指标 数值 单位 下端 上端 取值方式 原文位置'.split()})
plot.sort(key=lambda r:(r['图号'],r['系列'],r['指标'],float(r['水平'])))
# 在工作簿内按本地资料夹惯用编号排序。同一实验组的长表紧邻。
def order(r):
    k=r['编号'];return ('MPLTAR'.index(k[0]),int(k[1:]))
for t in [listpaper,orig,g,valrows,review]:t.sort(key=order)
changes=read_csv(TABLE/'07_旧图核对.csv')
guide=[
('文献概览','看各篇解决的问题','按文献组筛选。M01–M18 和 P01–P38 沿用两个专题目录的编号。代表结果只展示每篇第一组，同一篇其余数据见实验数据详表。','136 条记录含 5 条排除项'),
('实验数据详表','查条件和对照','按编号查固定条件、文中给出的水平及定量结果。多组数字与参数顺序一致。只列了部分端点时，按原文位置回查完整试验。',f'{len(g)} 组试验与配方，来自 {len(set(x["编号"] for x in g))} 篇研究'),
('指标长表','按指标筛选数值','同一工况的不同指标各占一行。正负值列保留原文 ± 后的数值，图上误差线只记录两端。百分数保留原数值（如 80% 记为 80），单位为 1 表示无量纲。',f'{len(v)} 个数值，含工况及原文报告的模型值'),
('作图数据','复核四张数据图','按图号和系列筛选。正文或原表直接给出的数值优先于图上估读。图2.2a 的 20 mg N/L、90 min 组合无柱，留缺。','58 个点，其中 26 个取自读图'),
('旧图复核','定位与旧表不同的值','旧记录对应原“绘图交付/绘图数据总表.csv”。P17 的原图左轴以 mmol/L 表示铵浓度降幅，新旧两列不能直接相减。','只列本次逐点回查的旧记录'),
('综述与方法','查机理和评价方法','综述用于理解概念和追溯原始研究。表中另列相应的实验文献编号。','14 篇综述与方法文献'),
('书目索引','定位本地原件','PDF 页从文件的第一页起计。P17 主文与补充材料分开计页，补充材料编码 L44。非 PDF 按章节或关键词定位。','路径相对“毕业论文”目录'),
('数据表目录','回查重复文件和读图标尺','02_文件对应.csv 保存所有文件路径及 SHA-256。06_读图标定.csv 保存坐标基准。08_原文定位.csv 核对数值是否出现在相应页。','按文献编号关联各组试验')]
guide=[dict(位置=x,用途=y,说明=z,范围=t)for x,y,z,t in guide]
tabs=[]
num=['年份','主文件页数','水平','数值','正负值','下端','上端','时间_min','旧值','复核值','原水平']
def fix(k,val):
    if val in ('',None):return None
    if k in num and re.fullmatch(r'-?\d+(\.\d+)?',str(val)):
        return float(val) if '.' in str(val) else int(val)
    return val
def emit(n,t,rows,widths,freeze=2,role='input'):
    fields=list(rows[0])
    assert len(widths)==len(fields),(fields,widths)
    data=[[fix(k,r[k]) for k in fields]for r in rows]
    tabs.append(dict(name=n,title=t,fields=fields,widths=widths,freeze=freeze,role=role,rows=data,nums=[i for i,k in enumerate(fields) if k in num]))
emit('使用说明','FCDI 除铵与材料机理文献数据',guide,[21,27,72,39],2,'output')
emit('文献概览','研究对象、代表工况与主要结果',listpaper,[12,22,22,11,20,25,38,24,43,32,53,40,27,65,38,39],2)
emit('实验数据详表','实验条件、定量结果与对照',g,[12,14,29,37,43,32,60,42,43,30,27],3)
emit('指标长表','按实验组和工况拆分的指标值',valrows,[12,14,25,25,16,12,29,13,19,13,12,12,20,32,11,23,19],3)
emit('作图数据','第二章四幅图的坐标与原文位置',plot,[12,12,14,20,25,14,17,12,21,13,15,12,12,17,31],3)
emit('旧图复核','原绘图数据的逐点核对',changes,[12,15,27,13,16,13,14,14,17,53],3)
emit('综述与方法','支持机理解释和评价方法的文献',review,[12,22,11,33,59,29,40],2)
emit('书目索引','原文题名、出处及本地文件',orig,[12,23,11,68,43,11,11,19,39,21,26,17,91],2)
save(WORK/'book.json',tabs)
print([(s['name'],len(s['rows']))for s in tabs])

