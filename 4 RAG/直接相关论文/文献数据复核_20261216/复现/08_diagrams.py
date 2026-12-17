"""根据可编辑构件表生成 draw.io 图。先写出 YAML，再将锚点与折线路径按精确坐标写入 mxGraph。"""
from paths_local import *
from lxml import etree as E
import yaml, subprocess, shutil, sys
from PIL import Image
DRAW=DOC/'第一章插图'
DRAW.mkdir(exist_ok=True)
SPEC=HERE/'原理图源文件'
SPEC.mkdir(exist_ok=True)
ink='#252E34';bf='#245879';lt='#EAF1F5';quiet='#46555F';ac='#C1D4E0'
def begin(n,w,h):
    global spec
    spec=dict(name=n,width=w,height=h,nodes=[],edges=[])
def node(i,x,y,w,h,t='',fill='none',stroke='none',font=22,thick=1.8,color=ink,extra='',shape='rectangle'):
    spec['nodes'].append(dict(id=i,x=x,y=y,w=w,h=h,text=t,fill=fill,stroke=stroke,font=font,thick=thick,color=color,extra=extra,shape=shape))
    return i
def pin(i,x,y):
    return node(i,x-.5,y-.5,1,1,'',extra='opacity=0;')
def note(i,x,y,w,h,t,font=22,color=ink,extra=''):
    return node(i,x-w/2,y-h/2,w,h,t,font=font,color=color,extra=extra)
def line(i,a,b,via=(),out=(.5,.5),inp=(.5,.5),color=ink,sw=2.5,arrow=True,other=False):
    spec['edges'].append(dict(id=i,start=a,end=b,via=[list(p) for p in via],exit=list(out),entry=list(inp),color=color,sw=sw,arrow=arrow,other=other))
def vector(i,x,y,u,v,**kwargs):
    line(i,pin(i+'-s',x,y),pin(i+'-t',u,v),**kwargs)
def save_spec():
    p=SPEC/(spec['name']+'.yaml');p.write_text(yaml.safe_dump(spec,sort_keys=False,allow_unicode=True))
    return p
def render(p):
    d=yaml.safe_load(p.read_text())
    f=E.Element('mxfile',host='app.diagrams.net',type='device',compressed='false')
    pg=E.SubElement(f,'diagram',name=d['name'],id='page1')
    model=E.SubElement(pg,'mxGraphModel',dx='1200',dy='800',grid='0',gridSize='10',guides='1',tooltips='1',connect='1',arrows='1',fold='1',page='1',pageScale='1',pageWidth=str(d['width']),pageHeight=str(d['height']),math='0',shadow='0',background='#ffffff')
    r=E.SubElement(model,'root');E.SubElement(r,'mxCell',id='0');E.SubElement(r,'mxCell',id='1',parent='0')
    nodes=set()
    for v in d['nodes']:
        i=v['id'];assert i not in nodes; nodes.add(i)
        t=v['text']
        style=(v['shape']+';html=0;whiteSpace=wrap;align=center;verticalAlign=middle;rounded=0;shadow=0;spacing=0;'
               'fontFamily=Songti SC;fontSize={font};fontColor={color};fillColor={fill};strokeColor={stroke};strokeWidth={thick};').format(**v)+v['extra']
        e=E.SubElement(r,'mxCell',id=i,parent='1',vertex='1',value=t,style=style)
        E.SubElement(e,'mxGeometry',x=str(v['x']),y=str(v['y']),width=str(v['w']),height=str(v['h']),**{'as':'geometry'})
    for v in d['edges']:
        assert v['start'] in nodes and v['end'] in nodes
        style=('edgeStyle=none;rounded=0;orthogonalLoop=1;jettySize=auto;html=0;strokeColor={color};strokeWidth={sw};'.format(**v)
        +'endArrow='+('open' if v['arrow'] else 'none')+';endFill=0;endSize=12;startArrow='+('open' if v['other'] else 'none')+';startFill=0;startSize=12;'
        +'exitX={};exitY={};exitDx=0;exitDy=0;exitPerimeter=0;entryX={};entryY={};entryDx=0;entryDy=0;entryPerimeter=0;'.format(*v['exit'],*v['entry']))
        e=E.SubElement(r,'mxCell',id=v['id'],parent='1',edge='1',source=v['start'],target=v['end'],style=style)
        geo=E.SubElement(e,'mxGeometry',relative='1',**{'as':'geometry'})
        if v['via']:
            w=E.SubElement(geo,'Array',**{'as':'points'})
            for x,y in v['via']:E.SubElement(w,'mxPoint',x=str(x),y=str(y))
    file=DRAW/(d['name']+'.drawio');file.write_bytes(E.tostring(f,encoding='utf-8',xml_declaration=True,pretty_print=True))
    assert len(set(r.xpath('./mxCell/@id')))==len(r)
    print('原生构件',len(d['nodes']),len(d['edges']),file.name,flush=True)
    return file
def schematic():
    begin('图1.1_SCC模式下的离子迁移与浆料循环',1040,614)
    # 两条浆料回路从同一储槽分出，电源两极只在图中以极性标识。
    node('feed',350,106,340,244,fill='#FFFFFF',stroke=ink)
    node('slurry-l',151,106,183,244,fill='#F4F6F7',stroke=ink)
    node('slurry-r',706,106,183,244,fill='#F4F6F7',stroke=ink)
    node('cc-l',134,106,17,244,fill=quiet,stroke=ink)
    node('cc-r',889,106,17,244,fill=quiet,stroke=ink)
    node('membrane-l',334,106,16,244,fill=ac,stroke=ink)
    node('membrane-r',690,106,16,244,fill=ac,stroke=ink)
    for loc,mid in [('left',342),('right',698)]:
        note('mem-'+loc,mid,30,170,36,'阳离子交换膜' if loc=='left' else '阴离子交换膜')
        line('to-'+loc,'mem-'+loc,'membrane-'+loc[0],out=(.5,1),inp=(.5,0),sw=1.55,arrow=False)
    note('feed-in',520,30,160,36,'含铵进水')
    note('feed-out',520,417,150,36,'出水')
    line('inlet','feed-in','feed',out=(.5,1),inp=(.5,0),color=bf)
    line('outlet','feed','feed-out',out=(.5,1),inp=(.5,0),color=bf)
    # 粒子位置避免压线。原图无外部电路，阴阳极集流体仅作极性标记。
    for id_,cx in [('l',242.5),('r',797.5)]:
        lab='阴极浆料' if id_=='l' else '阳极浆料'
        note('label-'+id_,cx,138,142,36,lab,21)
        for j,(xx,yy,rr) in enumerate([(-55,184,13),(5,182,10),(55,193,13),(-32,226,16),(17,231,10),(-63,265,10),(0,275,13),(57,272,14),(-42,311,14),(28,317,12)]):
            sgn='−' if id_=='l' else '+'
            if id_=='r':xx=-xx
            node('carbon-'+id_+str(j),cx+xx-rr,yy-rr,2*rr,2*rr,sgn if rr>=13 else '',ink,'none',20,0,'#FFFFFF','fontFamily=Times New Roman;','ellipse')
    note('minus',90,136,54,47,'−',36,ink,'fontFamily=Times New Roman;')
    note('plus',950,136,54,47,'+',36,ink,'fontFamily=Times New Roman;')
    for loc,x in [('l',89),('r',951)]:
        for j,t in enumerate('集流体'):note('coll-'+loc+str(j),x,204+29*j,40,31,t,22)
    # 目标离子的迁移方向与跨膜路径
    note('nh4',438,222,112,46,'NH₄⁺',28,bf,'fontFamily=Times New Roman;')
    note('cl',602,222,103,46,'Cl⁻',28,bf,'fontFamily=Times New Roman;')
    vector('left-ion',395,227,290,227,color=bf,sw=2.9)
    vector('right-ion',640,227,750,227,color=bf,sw=2.9)
    vector('feed-motion',520,148,520,306,color=bf,sw=2.3)
    # 浆料回流管，储槽中电荷中和
    node('mix',300,466,440,126,fill='#F4F6F7',stroke=ink,thick=2.0)
    note('mix-name',520,502,338,36,'共用浆料槽',23)
    note('mix-motion',520,551,330,36,'混合与电荷中和',21)
    for j,(x,y,rad) in enumerate([(330,497,11),(375,521,12),(339,553,9),(398,562,9),(706,500,11),(668,528,10),(701,559,13),(646,560,8)]):
        node('neutral-'+str(j),x-rad,y-rad,rad*2,rad*2,'',quiet,'none',18,0,shape='ellipse')
    for id_,cx,ix,ox,ixratio,oxratio in [('l',242.5,371,24,71/440,0),('r',797.5,669,1016,369/440,1)]:
        line('return-'+id_,'slurry-'+id_,'mix',[(cx,405),(ix,405)],(.5,1),(ixratio,0),ink,2.5)
        line('circulation-'+id_,'mix','slurry-'+id_,[(ox,529),(ox,76),(cx,76)],(oxratio,.5),(.5,0),ink,2.5)
        vector('riser-'+id_,ox,396,ox,340,sw=2.5)
    return save_spec()
def roadmap():
    begin('图1.2_研究技术路线',1040,650)
    def rect(n,cx,y,w,h,t,em=False):
        node(n,cx-w/2,y,w,h,t,lt if em else '#FFFFFF',ink,24 if em else 22.5,1.9)
    def down(id_,a,b,via=(),ox=.5,ix=.5):line(id_,a,b,via,(ox,1),(ix,0),sw=2.2)
    rect('question',520,12,575,59,'流动电极除铵及碳材料文献分析',True)
    rect('a1',260,122,454,60,'蟹壳炭制备与氮掺杂')
    rect('a2',260,222,454,60,'孔结构、表面化学及电化学表征')
    rect('a3',260,322,454,60,'筛选流动电极主体材料')
    rect('b1',780,122,454,60,'筛选运行因素与考察范围')
    rect('b2',780,222,454,60,'开路、通电及浆料循环试验')
    rect('b3',780,322,454,60,'确定评价时间与试验水平')
    for l,c in [('a',260),('b',780)]:
        down('start-'+l,'question',l+'1',[(520,96),(c,96)])
        for i in (1,2):down(l+'-'+str(i),l+str(i),l+str(i+1))
    rect('design',520,435,675,75,'SCC-FCDI 除铵响应面试验\n氨氮去除率与单位氮去除电耗',True)
    down('fa','a3','design',[(260,407),(397,407)],ix=(397-182.5)/675)
    down('fb','b3','design',[(780,407),(643,407)],ix=(643-182.5)/675)
    rect('check',520,561,575,60,'优选工况复验与实际污水验证')
    down('verify','design','check')
    return save_spec()
def export(file):
    # 调用 draw.io Desktop 原生导出。高分辨率 PNG 嵌入 Word，源图可直接在桌面端修改。
    exe=os.environ.get('DRAWIO_BIN') or shutil.which('drawio') or '/Applications/draw.io.app/Contents/MacOS/draw.io'
    for fmt,args in [('png',['--width','3580']),('pdf',['--crop'])]:
        dest=file.with_suffix('.'+fmt)
        subprocess.run([exe,'-x','--timeout','45','-b','8','-f',fmt,*args,'-o',str(dest),str(file)],check=True,timeout=65)
        assert dest.stat().st_size>2000
        if fmt=='png':
            with Image.open(dest) as im:
                im.load();im.save(dest,dpi=(600,600))
                im.thumbnail((850,580),Image.Resampling.LANCZOS);im.save(WORK/(file.name[1:4]+'.png'))
if __name__=='__main__':
    files=sorted(SPEC.glob('*.yaml')) if '--from-yaml' in sys.argv else [schematic(),roadmap()]
    for f in files: export(render(f))

