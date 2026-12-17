"""从文献文字、原表与原始图元生成实验组、长表、旧图改动表。数值与取值依据分开存放。"""
from paths_local import *
import fitz
import numpy as np
from collections import Counter
lib=library()
groups=[]; vals=[]; coords=[]; changes=[]; seq=Counter()
old={r['record_id']:r for r in read_csv(OLD)}
def fmt(v):return str(v) if v is not None else ''
def group(k,theme,purpose,conditions,levels,logic,contrast,source,use='扩展资料'):
    global g
    seq[k]+=1
    g=dict(编号=k,实验组=k+'-'+str(seq[k]).zfill(2),考察因素=theme,实验目的=purpose,固定条件=conditions,参数或对照=levels,定量结果='',解释及依据=logic,对照或限制=contrast,原文位置=source,用途=use)
    groups.append(g);return g
def pts(label,unit,xs,ys,xname='试样',xu='',time='',err=None,fig='',series='',src='',method='原文明列',bounds=None):
    assert len(xs)==len(ys),(g,xs,ys)
    pieces=[]
    for j,(x,y) in enumerate(zip(xs,ys)):
        if y is None:continue
        error=err[j] if err else ''
        lo,hi=bounds[j] if bounds else ('','')
        if error!='' and lo=='':lo,hi=round(y-error,6),round(y+error,6)
        if lo!='':assert lo<=y<=hi,(g,lo,y,hi)
        m=method[j] if type(method)==list else method
        if '%'==unit and '去除率' in label:assert 0<=y<=100
        v=dict(编号=g['编号'],实验组=g['实验组'],图号=fig,系列=series,自变量=xname,水平=x,水平单位=xu,时间=time,指标=label,数值=y,单位=unit,正负值=error,下端=lo,上端=hi,取值方式=m,原文位置=src or g['原文位置'])
        vals.append(v)
        pieces.append(('约' if '读' in m else '')+fmt(y)+('±'+str(error) if error!='' else ''))
    g['定量结果']+=(' / ' if g['定量结果'] else '')+((str(time)+' ') if time else '')+label+'（'+unit+'）'+'、'.join(pieces)
def single(label,value,unit,x,**kw):pts(label,unit,[x],[value],**kw)
def change(i,v,u,msg):
    r=old['R%04d'%i]
    changes.append(dict(编号=r['paper_id'],旧记录=r['record_id'],旧变量=r['param'],原水平=r['factor_value'],时间_min=r['time_min'],旧值=r['response_value'],旧单位=r['response_unit'],复核值=v,复核单位=u,处理=msg))
def vectors(k,page):
    with fitz.open(fileof(k)) as d:return [r['rect'] for r in d[page-1].get_drawings()]
def pixels(k,page,w):
    with fitz.open(fileof(k)) as d:
        im=next(v for v in d[page-1].get_images() if v[2]==w)
        pix=fitz.Pixmap(d,im[0]);assert pix.n==3
        return np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,w,3)
def log(k,loc,f,x,y,y0,y1,v0,v1,val,unit,type_='PDF 点'):
    coords.append(dict(来源=k,位置=loc,系列=f,横坐标=x,纵坐标=round(float(y),5),坐标单位=type_,基准一=round(float(y0),5),标值一=v0,基准二=round(float(y1),5),标值二=v1,估读值=val,单位=unit))
# 图 2.1。分别采用表中孔容。L08 的分项和与总量之间有原表舍入差。
for k,tag,prec,temps,bet,vt,vm,ve,N,cap in [
 ('M14','a','壳聚糖炭',[600,700,800],[1339,1929,2727],[.64,.96,1.83],[.56,.75,1.03],[.08,.21,.80],[8.6,7.5,2.0],[115,145,185]),
 ('L08','b','虾壳炭',[700,800,900],[970.48,1786.35,1614.36],[.64,1.15,1.05],[.40,.57,.35],[.24,.59,.70],[1.7,1.5,.7],[71.95,111.85,91.86])]:
    wu=k=='M14';p='PDF 4 表1' if wu else 'PDF 5 表1'
    cond='CTS-AC 系列，固定电极 CDI' if wu else 'SSHPC 系列，固定电极 MCDI'
    group(k,'活化温度与孔结构','区分微孔和介孔的变化',cond,'、'.join(map(str,temps))+' ℃','微孔与介孔孔容均增加' if wu else '800 ℃ 时微孔孔容最大，900 ℃ 时介孔孔容最大','氮吸附孔容，未测铵的进入量' if wu else 'SSHPC800 总孔容按原表列值，分项之和高 0.01 cm³/g',p,'图2.1'+tag)
    for lab,un,y in [('BET 比表面积','m²/g',bet),('总孔容','cm³/g',vt),('微孔孔容','cm³/g',vm),('介孔孔容','cm³/g',ve)]:
        pts(lab,un,temps,y,'活化温度','℃',fig='2.1'+tag if lab in ('微孔孔容','介孔孔容') else '',series=prec,method='原表')
    group(k,'氮含量与比电容','核对氮含量和储电量的测定方法',cond+('，GCD 1 A/g' if wu else '，CV 5 mV/s，1 mol/L NaCl'),'、'.join(map(str,temps))+' ℃','比电容与氮含量的变化不一致','XPS 表面原子分数' if wu else '元素分析质量分数，原表与 XPS 分开使用','PDF 5 表2及正文' if wu else 'PDF 5–7 元素分析及 CV','第二章材料讨论')
    pts('XPS 氮原子分数' if wu else '元素分析氮质量分数','at.%' if wu else 'wt.%',temps,N,'活化温度','℃')
    pts('GCD 比电容' if wu else 'CV 比电容','F/g',temps,cap,'活化温度','℃')
    if wu:
        for lab,v in [('吡啶氮',[21.4,21.9,20.6]),('吡咯氮',[65.3,56.9,54.2]),('季氮',[13.3,21.2,25.1])]:
            pts(lab+'占 N 1s 比例','%',temps,v,'活化温度','℃',method='原表')
# 图 2.2。以柱顶和误差线端部定位，保留原始缺项。
group('P07','初始氨氮浓度与时间','考察同一时刻各浓度的去除率','NH₄Cl 130 mL，1.2 V，pH 4，两侧 6.38 mL/min，5% 活性炭及 1.5% 石墨','20、40、60、80、100 mg N/L，30、60、90 min','早期不同浓度的去除率有差异，后期趋近','90 min 无 20 mg N/L 柱。误差线按图读取','PDF 2、4，图2d','图2.2a')
d=vectors('P07',4); y0,y1=d[1660].y0,d[1680].y0
assert abs(y0-388.17)<.02 and abs(y1-247.04)<.02
cv=lambda y:100*(y0-y)/(y0-y1)
j=0
for t,ids in [(30,[1033,1035,1037,1039,1041]),(60,[1075,1109,1143,1177,1211]),(90,[None,1283,1355,1427,1499])]:
    x=[];v=[];bounds=[]
    for z,i in enumerate(ids):
        oldid=209+5*(t//30-1)+z
        if i is None:
            change(oldid,'','','原图无对应柱，删除该点');continue
        bar=d[i]; high,low=d[1502+4*j],d[1504+4*j];j+=1
        assert abs(bar.y1-y0)<.05 and abs((bar.x0+bar.x1-high.x0-high.x1)*.5)<.2 and low.y0>bar.y0>high.y0
        x.append((z+1)*20);v.append(round(cv(bar.y0),1))
        bounds.append((round(cv(low.y0),2),round(cv(high.y0),2)))
        log('P07','图2d',str(t)+' min',x[-1],bar.y0,y0,y1,0,100,v[-1],'%')
        change(oldid,v[-1],'%','按图2d柱顶复读，误差线取原图两端')
    pts('氨氮去除率','%',x,v,'初始氨氮浓度','mg N/L',str(t)+' min',fig='2.2a',series=str(t)+' min',method='矢量读图',bounds=bounds)
assert j==14
group('T02','电极液 NaHCO₃ 质量浓度与时间','比较四个浓度在两个时刻的分离结果','模拟产乳酸发酵液，活性炭，进水 10 mL/min，浆料 18 mL/min','0.5、1.0、2.0、4.0 g/L，8、12 h','两个时刻的去除率极差依次为 21.6 和 4.1 个百分点','含缓冲盐和有机物，时间尺度长','PDF 31 正文 §2.3.4，32 图2-5','图2.2b')
for t,y in [('8 h',[86.4,96.6,92.9,75.0]),('12 h',[98.6,99.3,99.5,95.4])]:
    pts('氨氮去除率','%',[.5,1,2,4],y,'电极液 NaHCO₃ 质量浓度','g/L',t,fig='2.2b',series=t)
# 图 2.3。文字给出的百分数优先，图中独有的中间点按内嵌图像标尺再读。
li=pixels('P16',6,2100)
def redmarker(cx,cy):
    y,x=np.where((li[cy-10:cy+11,cx-7:cx+8,0]>170)&(li[cy-10:cy+11,cx-7:cx+8,1]<120)&(li[cy-10:cy+11,cx-7:cx+8,2]<120))
    assert len(y)>62
    return np.mean(y)+cy-10
op=pixels('P23',13,975)
def bar23(cx):
    a=op[45:714,cx-26:cx+26,:]
    return int(np.where(((a[:,:,0]<198)&(a[:,:,1]<220)&(a[:,:,2]<245)).mean(axis=1)>.8)[0][0])+45+1.5
for k,name,common,fix,y,temp in [
 ('P16','聚苯胺衍生炭','PDMC，NH₄Cl 10 mmol/L，100 mL，120 min','5 wt.%，5 mL/min',[63.3,71.5,72.1,73.9],'PDF 5–7，图6b，§3.3.2'),
 ('P23','改性橘皮炭','OP-400@0.5，进水 500 mg NH₄⁺/L（PDF 10），pH 6，120 min','2.5 wt.%，10 mL/min',[50.6,57.5,78.3,86.5],'PDF 11–12，图12，§3.4.3')]:
    isli=k=='P16'
    group(k,'外加电压','考察升压后的去除率增量',common+'，'+fix,'0.6、0.8、1.0、1.2 V','0.8 到 1.2 V 增加'+(' 2.4' if isli else ' 29.0')+' 个百分点','系列间进水浓度、材料、流量不同',temp,'图2.3a')
    pts('铵去除率','%',[.6,.8,1.0,1.2],y,'外加电压','V','120 min',fig='2.3a',series=name)
    for i,f in enumerate(y):change((421 if isli else 417)+i,f,'%','与原文一致')
    if isli:
        xs=[3,5,7,9]; y0,y1=1928.5,1362
        cy=[redmarker(x,h) for x,h in [(1354,1718),(1545,1657),(1735,1665),(1926,1696)]]
        by=[round(50+50*(y0-v)/(y0-y1),1) for v in cy]
        assert abs(by[1]-73.9)<.35 and abs(by[3]-70.4)<.35
        y=[by[0],73.9,by[2],70.4]
        source='PDF 6–7 图6e、f，§3.3.4'
        note='方法列出 10%，图例、横坐标及结果段为 9%，按后三者取值'
        logic='5% 时去除率较高，增加碳用量后下降'
    else:
        xs=[1,1.5,2,2.5];y0,y1=735.5,20.5
        cy=[bar23(t) for t in [265,473,680,890]]
        by=[round(100*(y0-v)/(y0-y1),1) for v in cy]
        assert abs(by[0]-54)<.4 and abs(by[3]-86.5)<.4,by
        y=[54.,by[1],by[2],86.5]
        source='PDF 12 §3.4.5，13 图14'
        note='2.5% 为试验上限，受流道压力及堵塞影响'
        logic='所考察范围内随碳用量增加而上升'
    for x,h,v in zip(xs,cy,by):log(k,'图6f' if isli else '图14','碳质量分数',x,h,y0,y1,50 if isli else 0,100,v,'%','原图像素')
    group(k,'碳质量分数','比较增大投加量的影响',common+'，1.2 V，'+('5' if isli else '10')+' mL/min','、'.join(map(str,xs))+' wt.%',logic,note,source,'图2.3b')
    methods=['图像读数' if i in ([0,2] if isli else [1,2]) else '原文明列' for i in range(4)]
    pts('铵去除率','%',xs,y,'碳质量分数','wt.%','120 min',fig='2.3b',series=name,method=methods)
    for i,f in enumerate(y):change((429 if isli else 425)+i,f,'%',methods[i]+'，'+note)
    if isli:
        group(k,'电压与单位能耗','核对升压代价',common+'，'+fix,'0.8、1.2 V（正文两点）','较高电压对应较高能耗','式4、式5以 NH₄⁺ 摩尔质量 18 g/mol 计算','PDF 3、7 式4、5及§3.3.2','第二章能耗讨论')
        pts('单位铵去除电耗','kWh/kg NH₄⁺',[.8,1.2],[1.19,2.02],'外加电压','V','120 min')
        p=redmarker(1933,847)
        last=round(50+50*(1255.5-p)/(1255.5-689),1)
        log(k,'图6d','流量',12.5,p,1255.5,689,50,100,last,'%','原图像素')
        change(441,last,'%','12.5 mL/min 依图6d复读，原表末点偏低')
        group(k,'流量','核对进水流量变化',common+'，1.2 V，5 wt.%','2.5、5、7.5、10、12.5 mL/min','10 mL/min 处去除率最高','原文对电极及水路流量的称呼交替，未用于跨论文比较','PDF 6–7 图6d 及 §3.3.3')
        pts('铵去除率','%',[2.5,5,7.5,10,12.5],[66.3,73.9,81.8,87.3,last],'流量','mL/min','120 min',method=['原文明列']*4+['图像读数'])
    else:
        group(k,'电极流量','核对流量变化',common+'，1.2 V，2.5 wt.%','5、7.5、10、12.5 mL/min','10 mL/min 处去除率最高','受流道尺度影响','PDF 11–12 §3.4.2，图11')
        pts('铵去除率','%',[5,7.5,10,12.5],[54.7,68.9,86.5,69.5],'电极流量','mL/min','120 min')
# 图 2.4。S1 中左右纵轴分开标定，不以左轴浓度的读数替代百分数。
group('P17','电极液中 NaCl 浓度','区分铵浓度降幅与铵钠选择性','SC，1.2 V，60 min，进水含 5 mmol/L NH₄Cl 和 20 mmol/L NaCl，进水 25 mL，电极液 40 mL','0、10、20、30 mmol/L','进水组成一定，改变电极侧盐浓度','选择性定义为铵与钠的去除率之比，不能解释为产品纯度','正文 PDF 6–7 式2，补充 PDF 3、7 图S1','图2.4')
d=vectors('P17S',7);y0,y1=d[83].y0,d[94].y0
assert abs(y0-338)<.05 and abs(y1-83.87)<.05
for idx,(label,u,top,digs) in enumerate([('铵浓度降幅','mmol/L',6,2),('铵钠选择性','1',40,1)]):
    xs=[0,10,20,30];vs=[];bs=[]
    for i,x in enumerate(xs):
        bar=d[(43 if idx else 20)+i]
        y=(bar.y0+bar.y1)/2 if idx else bar.y0
        f=(48 if idx else 25)+i*4;high,low=d[f],d[f+2]
        assert high.y0<y<low.y0 and abs(high.x0+high.x1-bar.x0-bar.x1)<.3
        conv=lambda z:top*(y0-z)/(y0-y1)
        v=round(conv(y),digs);vs.append(v)
        bs.append((round(conv(low.y0),3),round(conv(high.y0),3)))
        log('P17S','图S1',label,x,y,y0,y1,0,top,v,u)
        if not idx:change(457+i,v,u,'原图左轴为去除的铵浓度。旧表以百分数表示，整组替换')
    pts(label,u,xs,vs,'电极液 NaCl 浓度','mmol/L','60 min',fig='2.4'+'ab'[idx],series=label,method='矢量读图',bounds=bs)
# 其他逐篇摘录。组内每一项保持原文顺序，各组分别记录控制条件与可用范围。
exec(compile((HERE/'扩展摘录.py').read_text(encoding='utf8'),'扩展摘录.py','exec'))
for r in groups:
    assert r['编号'] in lib and r['定量结果'],r
write_csv(TABLE/'04_实验组.csv',groups)
write_csv(TABLE/'05_指标长表.csv',vals)
write_csv(TABLE/'06_读图标定.csv',coords)
write_csv(TABLE/'07_旧图核对.csv',changes)
write_csv(FIG/'作图数据.csv',[v for v in vals if v['图号']])
print('文献、实验组、测量指标、图中数据点',len(seq),len(groups),len(vals),sum(bool(v['图号']) for v in vals))
print('图中数据点',Counter(v['图号'] for v in vals))
print('覆盖',Counter(lib[k]['文献组'] for k in seq))
print('未摘录',*[k for k,r in lib.items() if k not in seq and r['文献组'] not in ['流动电极除铵','综述与方法','未纳入']])

