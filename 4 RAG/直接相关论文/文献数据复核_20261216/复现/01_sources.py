"""本地文献盘点和全文索引。只在指定目录中读取原文件，额外原文按原字节补入单独的目录。"""
from paths_local import *
import pymupdf as fitz
import shutil, subprocess, sys
from collections import Counter
from openpyxl import load_workbook
# 手工排查的独立全文。R 为其它核心资料，A 为早期归档，T 为本地学位论文。
# 题名按原件，不将残缺引文扩展为数据。
extra={
'P36':(2026,'Zhao','Concentration-Dependent Performance Reversal of Functionalized Carbon Nanotube Flow Electrodes for Simultaneous Nitrogen and Phosphorus Removal by Flow-Electrode Capacitive Deionization','Langmuir','10.1021/acs.langmuir.6c06170','FCDI','氨氮、磷酸盐'),
'P37':(2026,'Wang','Redox-active electrode architectures for selective nitrogen and phosphorus recovery via flow-electrode capacitive deionization (FCDI): a material-driven strategy','International Journal of Metrology and Quality Engineering','10.1051/ijmqe/2026010','FCDI','氮、磷，未按铵单列'),
'M18':(2024,'黄胜杰','流动电极电容去离子技术分离沼液中氮磷的效能与影响因素研究','江南大学','','FCDI','氨氮、磷酸盐'),
'T02':(2025,'刘同辉','流动电极电容去离子分离产乳酸发酵液中氮磷效能研究','江南大学','','FCDI','氨氮、磷酸盐、乳酸'),
'T04':(2025,'金锐','流动电极电容去离子技术去除土壤中六价铬的研究','浙江大学','','FCDI','六价铬'),
'T05':(2021,'杨娅','流动电极电容去离子技术除镉性能研究','东北农业大学','','FCDI','镉'),
'A02':(2019,'Kim','Effect of Brine Water on Discharge of Cations in Membrane Capacitive Deionization and Its Implications on Nitrogen Recovery from Wastewater','ACS Sustainable Chemistry & Engineering','10.1021/acssuschemeng.9b01286','MCDI','多种阳离子、铵解吸'),
'A03':(2024,'Fałtynowicz','Activated Carbons for Removing Ammonia from Piggery Vent Air: A Promising Tool for Mitigating the Environmental Impact of Large-Scale Pig Breeding','Sustainability','10.3390/su16146122','气相吸附','氨气'),
'A04':(2024,'Tahmid','Concentrating Nitrogen Waste with Electrodialysis for Fertilizer Production','Environmental Science & Technology Letters','10.1021/acs.estlett.4c00595','电渗析','含氮废液'),
'A05':(2024,'Kogler','Long-Term Robustness and Failure Mechanisms of Electrochemical Stripping for Wastewater Ammonia Recovery','ACS Environmental Au','10.1021/acsenvironau.3c00058','电化学吹脱','氨'),
'A06':(2024,'Ye','Molten Alkali-Assisted Formation of Silicate Gels and Its Application for Preparing Zeolites','Gels','10.3390/gels10060392','材料制备','硅酸盐凝胶'),
'A07':(2025,'Choi','Concentrating Ammonia from Wastewater with Electrodialysis','ACS ES&T Water','10.1021/acsestwater.5c00721','电渗析','氨氮'),
'A08':(2026,'Hairuddin','Ammonium removal from wastewater: advances, challenges and future prospects with microelectronic sludge as a prospective adsorbent precursor','International Journal of Environmental Science and Technology','10.1007/s13762-026-07301-2','综述','铵'),
'R01':(2019,'Hawks','Performance metrics for the objective assessment of capacitive deionization systems','Water Research','10.1016/j.watres.2018.10.074','CDI','脱盐评价'),
'R02':(2013,'Porada','Review on the science and technology of water desalination by capacitive deionization','Progress in Materials Science','10.1016/j.pmatsci.2013.03.005','CDI','脱盐原理'),
'R03':(2021,'De Jaegher','Enhancing mechanistic models with neural differential equations to predict electrodialysis fouling','Separation and Purification Technology','10.1016/j.seppur.2020.118028','电渗析','膜污染模型'),
'R04':(2021,'Gamaethiralalage','Recent advances in ion selectivity with capacitive deionization','Energy & Environmental Science','10.1039/d0ee03145c','CDI','离子选择性'),
'R05':(2021,'Zhang','Flow Electrode Capacitive Deionization (FCDI): Recent Developments, Environmental Applications, and Future Perspectives','Environmental Science & Technology','10.1021/acs.est.0c06552','FCDI','构型、运行与评价'),
'R06':(2025,'Li','Unveiling the neglected role of oxygen doping in nitrogen-doped carbon for enhanced capacitive deionization performance','Nature Communications','10.1038/s41467-025-56694-0','CDI','NaCl'),
'R07':(2020,'Srimuk','Charge-transfer materials for electrochemical water desalination, ion separation and the recovery of elements','Nature Reviews Materials','10.1038/s41578-020-0193-1','电化学分离','电荷转移'),
'R09':(2023,'Peng','Facilitating two-electron oxygen reduction with pyrrolic nitrogen sites for electrochemical hydrogen peroxide production','Nature Communications','10.1038/s41467-023-40118-y','电催化','过氧化氢'),
'R10':(2021,'李翱','流动电极电容去离子除氨性能研究与工艺优化','东南大学','','FCDI','氨氮'),
'R11':(2014,'Zhao','Optimization of the operational parameters for desalination with response surface methodology during a capacitive deionization process','Desalination','10.1016/j.desal.2013.12.024','CDI','脱盐、响应面'),
'P17':(2020,'Lin','Selective Ammonium Removal from Synthetic Wastewater by Flow-Electrode Capacitive Deionization Using a Novel K2Ti2O5-Activated Carbon Mixture Electrode','Environmental Science & Technology','10.1021/acs.est.0c04383','FCDI','铵、钠'),
'L16':(2023,'Deng','Supplemental data for Critical review in transmembrane electro-chemisorption technology for ammonia recovery from wastewater','','','补充材料','氨回收')}
def getfiles():
    seen={}; dmap={}; fmap={}; assignments={}; groups={}; link=[]
    for tag,folder in [('L',RAW/'papers'),('P',SRC/'FCDI除氨论文/PDF'),('M',SRC/'非铵体系_材料机理文献'),('T',BASE/'3核心参考资料/模仿案例/FCDI'),('A',BASE/'归档')]:
        for i,p in enumerate(sorted(folder.rglob('*.pdf')),1):
            key=f'{tag}{i:02d}'
            with fitz.open(p) as f:
                s=f[0].get_text(); n=len(f)
            fp=re.sub(r'\s+','',s)
            digest=sha(p)
            doi=re.findall(r'10\.\d{4,9}/[a-zA-Z0-9\._/()-]+',s)
            ds=(doi[0].lower(),n) if doi else None
            if digest in seen:root=seen[digest];how='内容哈希一致'
            elif len(fp)>50 and fp in fmap:root=fmap[fp];how='首页去空白后相同'
            elif ds and ds in dmap:root=dmap[ds];how='同 DOI 且同页数'
            elif key=='L44':root='L43';how='Lin 等的补充材料'
            else:root=key;how='登记首份'
            seen[digest]=root;fmap[fp]=root
            if ds:dmap[ds]=root
            if root not in groups:groups[root]=[]
            groups[root].append((key,p,n))
            assignments[key]=root
            link.append(dict(卷内码=key,编号='',文件=rel(p),页数=n,归并依据=how,文件校验值=digest))
    core=BASE/'3核心参考资料/参考资料'
    for i,p in enumerate(sorted(core.glob('*.md'))+sorted(core.glob('*.html')),1):
        key=f'R{i:02d}'
        root='L43' if key=='R08' else key
        groups.setdefault(root,[]).append((key,p,''))
        assignments[key]=root
        link.append(dict(卷内码=key,编号='',文件=rel(p),页数='',归并依据='Lin 等的出版版转写' if root=='L43' else '按题名及 DOI 排重',文件校验值=sha(p)))
    ids={root:next((k for k,_,_ in g if k[0] in 'PM'),root) for root,g in groups.items()}
    for r in link:r['编号']=ids[assignments[r['卷内码']]]
    assert len(link)==231 and len(groups)==136 and len(set(ids.values()))==len(groups),(len(link),len(groups))
    assert ids['L43']=='P17' and ids['L18']=='P07' and ids['L83']=='M14' and ids['L102']=='M17'
    return groups,ids,link
def archive(p,key):
    if p.is_relative_to(RAW) or key in ('A03','A06','R03','R09'):return p
    dest=SUP/(key+'_'+p.name)
    if not dest.exists():
        SUP.mkdir(parents=True,exist_ok=True)
        if sys.platform!='darwin' or subprocess.run(['cp','-c',str(p),str(dest)],capture_output=True).returncode:shutil.copy2(p,dest)
    assert sha(p)==sha(dest)
    return dest
def category(k):
    if k in ('L16','A03','A06','R03','R09'):return '未纳入'
    if k in ('M02','M04','M11','L34','L35','L56','L62','L95','A08','R01','R02','R04','R05','R07'):return '综述与方法'
    if k in ('A04','A05','A07'):return '其他氨分离工艺'
    if k in ('M12','L65','L75','L79','A02'):return '固定电极含铵'
    if k in ('T02','M18','L108','R10') or (k.startswith('P') and k not in ('P01','P11','P37')):return '流动电极除铵'
    if k in ('M01','M03','M05','M08','M13','M14','M15','M16','M17','L08','L24','L30','L36','L39','L76','L109','L110','L111','L112','L114','R06','R11'):return '固定电极与材料'
    return '流动电极与机理'
def main():
    groups,ids,link=getfiles()
    hand=load(HERE/'筛选主题.json') if (HERE/'筛选主题.json').exists() else {}
    indexdir=next(d for d in [BASE/'4 RAG/myrag/data/extracted',BASE/'myrag/data/extracted'] if d.is_dir())
    indexed=sorted(indexdir.glob('*.json'))
    tab=[];mapping={}
    for root,g in groups.items():
        key=ids[root];mainkey,p,n=g[0];f0=p
        if root.startswith('L'):
            nm=p.parent.name if p.parent.name!='papers' else p.stem
            fs=[x for x in indexed if nm.startswith(x.stem) or x.stem.startswith(nm)]
            assert len(fs)==1,(key,fs)
            mapping[key]=rel(fs[0])
            raw=load(fs[0])['extraction']['paper']
            au=nm.split(' - ')[0] if ' - ' in nm else re.split('[,，;、 ]',raw['authors'])[0]
            row=(raw.get('year'),au,raw.get('title'),raw.get('journal') or '',raw.get('doi') or '','/'.join(raw.get('tech_type') or []),'、'.join(raw.get('target_ions') or []))
        if key in extra:row=extra[key]
        y,au,title,j,doi,tech,ion=row
        cat=category(key)
        if key=='L110':y=2026
        if key=='L108':au='孙慧敏'
        if key=='L113':tech='流动电极悬浮液'
        if key=='P38':j='农业工程学报'
        if key=='P01':ion='正磷酸盐'
        if key=='P11':ion='碳酸氢根、碳酸氢铵富集'
        if key=='L70':ion='硝酸盐还原制氨'
        if key=='L61':title='Urea-melamine-derived nitrogen-doped biochar flow electrodes for enhanced treatment of nickel-containing electroplating wastewater'
        if key in hand and len(hand[key])>=2 and hand[key][1]:ion=hand[key][1]
        if key in hand and len(hand[key])>=3 and hand[key][2]:tech=hand[key][2]
        note=hand[key][0] if key in hand else ''
        if key=='L35':note+='（2026 年在线，卷年 2027）'
        if key=='L110':note+='（网络首发年）'
        p=archive(f0,key)
        if p.suffix=='.pdf':
            with fitz.open(p) as d:texts=[pg.get_text() for pg in d]
        elif p.suffix=='.md':texts=[p.read_text()]
        else:
            from bs4 import BeautifulSoup
            texts=[BeautifulSoup(p.read_text(),'html.parser').get_text(' ',strip=True)]
        save(WORK/(key+'.json'),texts)
        tab.append(dict(编号=key,文献组=cat,首作者=au,年份=y,体系=tech,研究对象=ion,提取主题=note,题名=title,期刊或学校=j,DOI=doi,页数=n,本地来源=rel(p),合并索引=' '.join(k for k,_,_ in g)))
        if key=='P17':
            with fitz.open(BASE/next(r['文件'] for r in link if r['卷内码']=='L44')) as d:save(WORK/'P17S.json',[pg.get_text() for pg in d])
    order='流动电极除铵 流动电极与机理 固定电极含铵 固定电极与材料 其他氨分离工艺 综述与方法 未纳入'.split()
    tab.sort(key=lambda r:(order.index(r['文献组']),r['编号'][0] not in 'PM',r['编号'][0],int(r['编号'][1:])))
    write_csv(TABLE/'01_文献目录.csv',tab);write_csv(TABLE/'02_文件对应.csv',link)
    save(WORK/'indexed.json',mapping)
    print(Counter(r['文献组'] for r in tab))
    print('档案',len(tab),'输入',len(link),'已关联旧索引',len(mapping),'补充来源',len(list(SUP.glob('*'))))
def saved_index():
    # 按已核过的文件清单复算。以后增加论文时不因目录排序变化而把原编号移给别的文件。
    objs=library()
    for key in [*objs,'P17S']:
        p=fileof(key)
        if p.suffix=='.pdf':
            with fitz.open(p) as d:texts=[pg.get_text() for pg in d]
        elif p.suffix=='.md':texts=[p.read_text()]
        else:
            from bs4 import BeautifulSoup
            texts=[BeautifulSoup(p.read_text(),'html.parser').get_text(' ',strip=True)]
        save(WORK/(key+'.json'),texts)
    print('使用固定清单，文献记录',len(objs))
if __name__=='__main__':
    saved_index() if '--saved-index' in sys.argv else main()
