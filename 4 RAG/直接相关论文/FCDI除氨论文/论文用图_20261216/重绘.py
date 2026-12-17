"""四幅正文用图。直接运行 python3 重绘.py。只读同目录作图数据.csv。"""
from pathlib import Path
import os,csv
from collections import Counter
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
HERE=Path(__file__).resolve().parent
with (HERE/'作图数据.csv').open(encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
assert Counter(r['图号'] for r in rows)=={'2.1a':6,'2.1b':6,'2.2a':14,'2.2b':8,'2.3a':8,'2.3b':8,'2.4a':4,'2.4b':4}
fonts={r.name for r in font_manager.fontManager.ttflist}
def choose(*names):return next(n for n in names if n in fonts)
cn=choose('Songti SC','SimSun','Noto Serif CJK SC','Noto Sans CJK SC','Microsoft YaHei','STHeiti')
# macOS 宋体合集的首个字重是特黑。只在临时目录读取常规字重。
if cn=='Songti SC' and font_manager.findfont(cn).endswith('.ttc'):
    from tempfile import TemporaryDirectory
    from fontTools.ttLib import TTCollection
    td=TemporaryDirectory()
    coll=TTCollection(font_manager.findfont(cn),lazy=True)
    tt=next(ft for ft in coll.fonts if ft['name'].getDebugName(6)=='STSongti-SC-Regular')
    temp_name='CUGFigureSong'
    for name in tt['name'].names:
        if name.nameID in (1,16,21):name.string=temp_name.encode(name.getEncoding())
    path=Path(td.name)/'font.ttf';tt.save(path)
    font_manager.fontManager.addfont(str(path))
    cn=temp_name
en=choose('Times New Roman','Liberation Serif','DejaVu Serif')
styles={'font.family':[en,cn,'DejaVu Serif'],'font.size':9,'axes.labelsize':9.5,'axes.labelpad':4,'ytick.labelsize':8.8,'xtick.labelsize':8.8,'axes.linewidth':.75,'lines.linewidth':1.05,'xtick.major.width':.66,'ytick.major.width':.66,'xtick.major.size':3.2,'ytick.major.size':3.2,'xtick.major.pad':3,'ytick.major.pad':3,'xtick.direction':'in','ytick.direction':'in','legend.frameon':False,'legend.fontsize':8.7,'legend.handletextpad':.4,'legend.columnspacing':1.4,'legend.borderpad':0,'axes.unicode_minus':False,'pdf.fonttype':42,'ps.fonttype':42,'svg.fonttype':'path','svg.hashsalt':'cug_fcdi','mathtext.fontset':'stix','axes.spines.top':False,'axes.spines.right':False,'axes.axisbelow':True,'figure.facecolor':'white','axes.facecolor':'white','savefig.facecolor':'white'}
black='#181D22';blue='#245879';gray='#595F65'
def panel(h=65,top=12,bottom=13,labels=('(a)','(b)'),gap=16,margin=16):
    # 148 mm 放入 150 mm 版心；边距为绝对尺寸
    fig=plt.figure(figsize=(148/25.4,h/25.4),dpi=150)
    w=(148-margin-4-gap)*.5
    ax=[]
    for j,s in enumerate(labels):
        a=fig.add_axes([(margin+j*(w+gap))/148,bottom/h,w/148,(h-bottom-top)/h])
        a.text(.0,1.039,s,transform=a.transAxes,va='bottom',ha='left',fontsize=9.6,color=black)
        a.tick_params(which='major',colors=black)
        ax.append(a)
    return fig,ax
def finish(fig,title):
    fig.canvas.draw()
    ren=fig.canvas.get_renderer()
    for t in fig.findobj(mpl.text.Text):
        if t.get_visible() and t.get_text() and t.get_in_layout():
            box=t.get_window_extent(ren)
            if not box.width or not box.height:continue
            if box.x0<-.5 or box.y0<-.5 or box.y1>fig.bbox.height+.5 or box.x1>fig.bbox.width+.5:print('版面检查',title,t.get_text(),box.bounds)
    for ext in ['png','svg','pdf']:
        kw={'metadata':{'Date':None}} if ext=='svg' else ({'metadata':{'CreationDate':None}} if ext=='pdf' else {})
        fig.savefig(HERE/(title+'.'+ext),dpi=600,**kw)
    plt.close(fig)
def data(key,series=None,label=None):
    return sorted((r for r in rows if r['图号']==key and (not series or r['系列']==series) and (not label or label==r['指标'])),key=lambda r:float(r['水平']))
def arr(s,k):return np.array([float(r[k]) for r in s])
def curve(a,s,n,name,err=False):
    x=arr(s,'水平');y=arr(s,'数值')
    col=[black,blue,gray][n];m=['o','s','^'][n]
    dash=['-',(0,(4,2)),(0,(1.2,1.5))][n]
    if err:
        lo=arr(s,'下端');hi=arr(s,'上端')
        a.errorbar(x,y,yerr=[y-lo,hi-y],ecolor=col,capsize=2.4,elinewidth=.75,capthick=.75,linestyle='none',fmt='none',zorder=2)
    return a.plot(x,y,marker=m,ms=4 if n!=2 else 4.5,markeredgecolor=col,markerfacecolor='white' if n==1 else col,markeredgewidth=.95,color=col,ls=dash,label=name,zorder=3)[0]
def common(f,handles):
    f.legend(handles=handles,loc='upper center',bbox_to_anchor=(.535,.953),ncol=2,handlelength=2.1,frameon=False,borderaxespad=0)
def pore():
    f,aa=panel(62,top=12,labels=('(a)  壳聚糖炭','(b)  虾壳炭'),gap=14)
    for a,tag in zip(aa,'ab'):
        for j,l in enumerate(['微孔','介孔']):
            d=data('2.1'+tag,label=l+'孔容');x=np.arange(3)
            a.bar(x+(-.164 if j==0 else .164),arr(d,'数值'),.314,facecolor=blue if j==0 else 'white',edgecolor=blue if j==0 else black,lw=.84,label=l)
        a.set_xticks(x,[str(r['水平']) for r in d]);a.set_xlim(-.56,2.56)
        a.set_ylim(0,1.2);a.set_yticks(np.linspace(0,1.2,7));a.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))
        a.tick_params(axis='x',length=0,pad=3.4)
        a.set_xlabel('活化温度 / ℃')
    aa[0].set_ylabel('孔容 / (cm³·g⁻¹)')
    common(f,aa[0].get_legend_handles_labels()[0])
    finish(f,'图2.1_活化温度与孔容')
def timeplot():
    f,aa=panel(62,top=10,gap=14)
    for idx,(a,tag,times) in enumerate(zip(aa,'ab',[['30 min','60 min','90 min'],['8 h','12 h']])):
        for j,t in enumerate(times):curve(a,data('2.2'+tag,t),j,t,err=not idx)
        a.set_ylim(50,102);a.set_yticks([50,60,70,80,90,100])
        if idx==0:
            a.set_xticks([20,40,60,80,100]);a.set_xlim(14,106)
            a.set_xlabel('初始氨氮浓度 / (mg N·L⁻¹)')
        else:
            a.set_xticks([.5,1,2,3,4],['0.5','1.0','2.0','3.0','4.0']);a.set_xlim(.25,4.25)
            from matplotlib.offsetbox import AnchoredOffsetbox, HPacker, TextArea
            parts = ['电极液 ', r'$\mathrm{NaHCO_3}$', ' 浓度 / (g·L⁻¹)']
            label = HPacker(children=[TextArea(s, textprops={'size':9.5}) for s in parts],
                            align='baseline', pad=0, sep=0)
            a.add_artist(AnchoredOffsetbox(loc='upper center', child=label,
                bbox_to_anchor=(.5, -.135), bbox_transform=a.transAxes,
                frameon=False, pad=0, borderpad=0))
        a.legend(loc='lower center',bbox_to_anchor=(.575,1.028),borderaxespad=0,ncol=len(times),handlelength=1.48,columnspacing=.98,fontsize=8.1)
    aa[0].set_ylabel('氨氮去除率 / %')
    finish(f,'图2.2_评价时间与氨氮去除率')
def controls():
    f,aa=panel(62,top=12,gap=14)
    for a,tag in zip(aa,'ab'):
        for j,n in enumerate(['聚苯胺衍生炭','改性橘皮炭']):curve(a,data('2.3'+tag,n),j,n)
        a.set_ylim(45,90);a.set_yticks([50,60,70,80,90])
    aa[0].set_xticks([.6,.8,1.,1.2]);aa[0].set_xlim(.55,1.25)
    aa[0].xaxis.set_major_formatter(FormatStrFormatter('%.1f'))
    aa[0].set_xlabel('外加电压 / V');aa[0].set_ylabel('铵去除率 / %')
    aa[1].set_xticks([1,2,3,4,5,6,7,8,9]);aa[1].set_xlim(.5,9.5);aa[1].set_xlabel('碳质量分数 / %')
    common(f,aa[0].get_legend_handles_labels()[0])
    finish(f,'图2.3_外加电压和碳质量分数与铵去除率')
def salt():
    f,aa=panel(61,top=9,gap=21,margin=17)
    for j,(a,tag) in enumerate(zip(aa,'ab')):
        s=data('2.4'+tag);x=arr(s,'水平');y=arr(s,'数值')
        if j==0:
            a.bar(x,y,5.6,color='#D1DEE7',ec=black,lw=.72,zorder=1)
            a.errorbar(x,y,[y-arr(s,'下端'),arr(s,'上端')-y],color=black,elinewidth=.8,capsize=2.2,capthick=.75,fmt='none',zorder=4)
            a.set_ylabel('铵浓度降幅 / (mmol·L⁻¹)')
        else:
            curve(a,s,0,'',err=True);a.set_ylabel('铵对钠的选择性')
        a.set_xlabel('电极液 NaCl 浓度 / (mmol·L⁻¹)')
        a.set_ylim(0,40 if j else 4);a.set_yticks((10 if j else 1)*np.arange(5))
        a.set_xticks([0,10,20,30]);a.set_xlim(-5,35)
    finish(f,'图2.4_电极液盐浓度与铵迁移及选择性')
if __name__=='__main__':
    with mpl.rc_context(styles):
        pore();timeplot();controls();salt()
    print('完成 4 组图，PNG 600 dpi，PDF 和 SVG 保留矢量线条。')

