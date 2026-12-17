"""用统一坐标生成 mxGraph 和矢量图。可加 --cli 调用 draw.io Desktop。"""
from pathlib import Path
import xml.etree.ElementTree as E
import subprocess,sys
import matplotlib as mpl
from matplotlib.patches import Circle,Rectangle
out=Path(__file__).resolve().parents[5]/'1论文写作与大纲/第1至2章_论文稿_20261216/第一章插图'
# 读取同组绘图脚本中的字体设置
src=next(out.glob('图1.1*.py'))
exec(src.read_text().split('# 按给定')[0].replace('__file__','str(src)'))
mpl.rcParams.update(styles)
ink='#243640'; water='#236689'; pale='#EAF4FA'; ash='#DFE6E9'
red='#AD513A'; teal='#257775'; white='#FFFFFF'; gray='#667781'
scale=148/25.4/1000
def start(name,h):
    global root,doc,fig,ax,target
    target=out/name
    doc=E.Element('mxfile',host='app.diagrams.net')
    model=E.SubElement(E.SubElement(doc,'diagram',name=name),'mxGraphModel',pageWidth='1000',pageHeight=str(h),grid='0')
    root=E.SubElement(model,'root')
    E.SubElement(root,'mxCell',id='0')
    E.SubElement(root,'mxCell',id='1',parent='0')
    fig=plt.figure(figsize=(1000*scale,h*scale))
    ax=fig.add_axes([0,0,1,1],xlim=(0,1000),ylim=(h,0))
    ax.axis('off')
def node(x,y,w,h,style,v=''):
    n=E.SubElement(root,'mxCell',id=str(len(root)),parent='1',vertex='1',style=style,value=v)
    E.SubElement(n,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),**{'as':'geometry'})
def box(x,y,w,h,c,edge='none',round_=False):
    node(x,y,w,h,('ellipse;' if round_ else 'rectangle;')+f'fillColor={c};strokeColor={edge};strokeWidth=2;')
    patch=Circle((x+w/2,y+h/2),w/2) if round_ else Rectangle((x,y),w,h)
    patch.set(facecolor=c,edgecolor=edge,linewidth=2*scale*72,zorder=len(root))
    ax.add_patch(patch)
def txt(x,y,s,size=22,c=ink):
    font='Songti SC' if any('\u4e00'<=i<='\u9fff' for i in s) else 'Times New Roman'
    node(x-max(100,len(s)*size*.55),y-size*.7,max(200,len(s)*size*1.1),size*1.4,f'text;html=0;align=center;verticalAlign=middle;spacing=0;fontFamily={font};fontSize={size};fontColor={c};strokeColor=none;fillColor=none;',s)
    if s in ('NH₄⁺','Cl⁻'):
        root[-1].set('style',root[-1].get('style').replace('html=0','html=1'))
        root[-1].set('value','NH<sub>4</sub><sup>+</sup>' if s.startswith('N') else 'Cl<sup>−</sup>')
        s=r'$\mathrm{NH_4^+}$' if s.startswith('N') else r'$\mathrm{Cl^-}$'
    ax.text(x,y,s,fontsize=size*scale*72,color=c,ha='center',va='center',zorder=len(root))
def line(*pts,c=ink,w=3,end=True):
    n=E.SubElement(root,'mxCell',id=str(len(root)),parent='1',edge='1',style=f'strokeColor={c};strokeWidth={w};endArrow={"block" if end else "none"};endSize=5;rounded=0;')
    g=E.SubElement(n,'mxGeometry',relative='1',**{'as':'geometry'})
    for p,k in zip((pts[0],pts[-1]),('sourcePoint','targetPoint')):
        E.SubElement(g,'mxPoint',x=str(p[0]),y=str(p[1]),**{'as':k})
    if len(pts)>2:
        a=E.SubElement(g,'Array',**{'as':'points'})
        for x,y in pts[1:-1]:E.SubElement(a,'mxPoint',x=str(x),y=str(y))
    ax.plot(*zip(*pts),lw=w*scale*72,color=c,zorder=len(root),solid_capstyle='butt')
    if end:
        x,y=pts[-1];u,v=pts[-2]
        dx,dy=np.sign(x-u)*13,np.sign(y-v)*13
        ax.fill([x,x-dx+dy*.45,x-dx-dy*.45],[y,y-dy-dx*.45,y-dy+dx*.45],color=c,lw=0,zorder=len(root))
def dot(x,y,s='',c=ink,r=15):
    box(x-r,y-r,r*2,r*2,c,'none',True)
    if s:txt(x,y,s,r*1.42,white)
def finish():
    f=lambda ext:str(target)+'.'+ext
    E.ElementTree(doc).write(f('drawio'),encoding='utf-8',xml_declaration=True)
    if '--cli' in sys.argv:
        from PIL import Image
        for ext,args in [('pdf',['--crop']),('png',['--width','3496'])]:
            subprocess.run(['drawio','-x','-f',ext,*args,'-o',f(ext),f('drawio')],check=True)
        im=Image.open(f('png'));im.load();im.save(f('png'),dpi=(600,600))
    else:
        for ext in ['pdf','png']:fig.savefig(f(ext),dpi=600)
    plt.close(fig)
start('图1.2_CDI_MCDI与FCDI离子分离原理对比',798)
for i,title in enumerate(['(a)  CDI','(b)  MCDI','(c)  FCDI']):
    y=126+236*i
    txt(102,y-20,title,28)
    txt(102,y+19,['固定电极','膜与固定电极','膜与流动电极'][i],21)
    box(232,y-48,682,96,pale)
    line((208,y),(955,y),c=water,w=4)
    for d,pol,ion,color,mem in [(-1,'+','−',teal,'AEM'),(1,'−','+',red,'CEM')]:
        box(232,y+d*99-5,682,10,ink)
        txt(207,y+d*94,pol,29)
        box(232,y+d*71-23,682,46,ash if i<2 else '#F0F3F4')
        if i:box(232,y+d*47-4,682,8,color);txt(952,y+d*47,mem,19,color)
        for x in (308,503,698):
            dot(x,y+d*22,ion,color,13)
            line((x+28,y+d*16),(x+28,y+d*65),c=color)
            dot(x+53,y+d*68,ion,color,12)
            dot(x+80,y+d*73,pol,ink,16)
        if i==2:line((814,y+d*72),(941,y+d*72),w=3)
for x,s,col,sign in [(43,'阳离子',red,'+'),(206,'阴离子',teal,'−'),(370,'带电炭颗粒',ink,'+')]:
    dot(x,765,sign,col);txt(x+(83 if x==370 else 58),765,s)
for x,s,col in [(568,'水流方向',water),(794,'浆料流向',ink)]:
    line((x,765),(x+52,765),c=col);txt(x+117,765,s)
finish()
start('图1.3_FCDI六种组合运行模式',1055)
for j,s in enumerate(['单程模式','批处理循环模式']):
    txt(300+j*460,28,s,26,water)
    txt(300+j*460,59,['Single-pass','Batch-mode'][j],22)
line((15,85),(985,85),w=1.6,end=False)
def tank(x,y,feed=False):
    box(x-29,y-22,58,44,pale if feed else ash,water if feed else ink)
    if feed:txt(x,y,'水槽',21,water)
    else:
        for dx,dy in [(-16,-7),(3,-7),(15,8),(-8,9)]:dot(x+dx,y+dy,r=5)
for i,mode in enumerate(['SCC','ICC','OC']):
    y=235+i*305
    txt(60,y-17,mode,27)
    txt(60,y+17,['共用槽','独立槽','开式'][i],21)
    if i:line((15,y-153),(985,y-153),c='#A9BAC4',w=1.4,end=False)
    for j in range(2):
        x=292+442*j
        txt(x-151,y-111,'('+chr(97+2*i+j)+')',23)
        box(x-25,y-67,50,134,pale)
        for d in [-1,1]:
            b=x+d*49;t=x+d*135
            box(b-20,y-67,40,134,ash)
            box(x+d*26-3,y-67,6,134,teal if d<0 else red)
            box(x+d*71-3,y-67,6,134,ink)
            txt(x+d*90,y,'+' if d<0 else '−',26)
            for k in range(5):dot(b+(-1)**k*6,y-48+24*k,r=7)
            if i==0:
                if d<0:tank(t,y)
                a=x-135 if d<0 else x-116
                line((b,y-67),(b,y-93 if d<0 else y-119),(a,y-93 if d<0 else y-119),(a,y-22))
                line((a,y+22),(a,y+93 if d<0 else y+119),(b,y+93 if d<0 else y+119),(b,y+67))
            else:
                off=46 if i==2 else 0
                tank(t,y-off)
                if off:tank(t,y+off)
                line((b,y-67),(b,y-93),(t,y-93),(t,y-off-22))
                line((t,y+off+22),(t,y+93),(b,y+93),(b,y+67))
        # 水路与浆料管线交叉处留白
        line((x,y+131),(x,y-131),c=white,w=10,end=False)
        if j:
            tank(x+211,y,True)
            line((x+211,y+22),(x+211,y+131),(x,y+131),(x,y+18),c=water)
            line((x,y+18),(x,y-131),(x+211,y-131),(x+211,y-22),c=water)
        else:
            line((x,y+131),(x,y-131),c=water)
            txt(x+87,y-116,'出水',20,water);txt(x+87,y+116,'进水',20,water)
for x,s,c in [(80,'水流方向',water),(335,'浆料流向',ink)]:
    line((x,1015),(x+55,1015),c=c);txt(x+120,1015,s)
tank(675,1015);txt(794,1015,'电极浆料槽')
finish()
start('图1.4_SCC模式下的装置结构与离子迁移',754)
box(375,141,250,248,pale,water)
txt(500,25,'含铵进水',24,water)
txt(500,469,'出水',24,water)
line((500,52),(500,444),c=water,w=4)

for d,s,pol,mem,ion,col in [(-1,'阳','+','AEM','Cl⁻',teal),(1,'阴','−','CEM','NH₄⁺',red)]:
    X=lambda v:500+d*v
    box(X(225)-94,141,188,248,ash,ink)
    box(X(125)-7,141,14,248,col)
    box(X(327)-9,140,18,250,ink)
    txt(X(327),28,s+'极集流体',23)
    line((X(327),52),(X(327),139),w=2,c=gray,end=False)
    txt(X(367),188,pol,38)
    txt(X(125),82,('阴离子交换膜' if d<0 else '阳离子交换膜'),22,col)
    txt(X(125),117,mem,23,col)
    txt(X(224),171,s+'极浆料',22)
    for v,h in [(171,217),(228,228),(281,210),(240,282),(288,311),(169,333),(223,358)]:
        dot(X(v),h,pol,r=17)
    for v,h in [(165,246),(211,283),(169,304)]:
        dot(X(v),h,'−' if d<0 else '+',col,12)
    txt(X(64),248,ion,27,col)
    line((X(36),278),(X(190),278),c=col,w=4)
    line((X(226),389),(X(226),516),w=3)
    line((X(317),616),(X(445),616),(X(445),96),(X(226),96),(X(226),140))
    txt(X(372),586,'浆料回流',21)
box(183,517,634,211,pale,ink)
txt(500,546,'共用浆料槽',25)
dot(247,612,'+',r=23);dot(293,612,'−',r=23)
line((329,612),(383,612));dot(409,612,r=21);dot(451,612,r=21)
txt(350,683,'炭颗粒接触与电荷中和',22)
line((500,580),(500,697),c='#96AAB6',w=1.5,end=False)
for x,y,s in [(571,594,'NH₄⁺'),(664,598,'Cl⁻'),(740,595,'NH₄⁺'),(566,639,'Cl⁻'),(647,636,'NH₄⁺'),(742,638,'Cl⁻')]:
    txt(x,y,s,23,red if s.startswith('N') else teal)
txt(658,683,'浆料液相中铵离子富集',22)
finish()
start('图1.5_研究技术路线',1030)
def stage(y,n,title):
    box(32,y,936,57,pale)
    box(32,y,134,57,water)
    txt(99,y+28,'第 '+str(n)+' 章',26,white)
    txt(567,y+28,title,26)
def task(x,y,w,s):
    box(x-w/2,y-29,w,58,white,gray)
    txt(x,y,s,23)
def down(x,y,v):
    line((x,y),(x,v),c=water,w=2.6)
stage(12,2,'文献数据挖掘与运行因素筛选')
for x,s in [(247,'流动电极除铵文献数据提取'),(753,'运行因素与取值范围筛选')]:
    task(x,133,428,s)
line((462,133),(538,133),c=water)
down(753,162,206)
stage(206,3,'氮掺杂蟹壳炭制备、FCDI 装置搭建与表征')
for x,a,b in [(247,'蟹壳炭制备与氮掺杂','孔结构、表面化学与电化学表征'),(753,'SCC-FCDI 装置搭建','开路、通电与浆料循环试验')]:
    task(x,326,428,a);down(x,356,392);task(x,422,428,b)
    line((x,452),(x,481),(500,481),c=water,end=False)
down(500,481,516)
stage(516,4,'单因素试验、响应面优化与实际污水验证')
for y,s in [(634,'单因素试验与因素水平确定'),(741,'Box–Behnken 设计（BBD）与响应面优化'),(848,'优选工况复验与实际污水验证'),(955,'铵分离与富集效果评价')]:
    if y>634:down(500,y-77,y-30)
    task(500,y,627,s)
finish()
