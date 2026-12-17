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
# 按给定的温度经验式计算平衡形态分布，T 以 K 计。
base=Path(__file__)
mpl.rcParams.update(styles)
fig,ax=plt.subplots(figsize=(5.83,3.52))
fig.subplots_adjust(left=.105,right=.968,bottom=.145,top=.87)
ax.axvspan(6.5,8,color='#E6EFF4',zorder=0)
ph=np.linspace(4,12,801)
handles=[]
with base.with_suffix('.csv').open('w',encoding='utf-8-sig',newline='') as out:
    w=csv.writer(out)
    w.writerow(['温度/°C','pH','pKa','NH4+摩尔分数/%','NH3摩尔分数/%'])
    for t,c in zip((15,25,35),('#427A91','#232E39','#AB573B')):
        k=.09018+2729.92/(273.15+t)
        a=100/(1+10**(ph-k))
        w.writerows((t,round(x,2),k,y,100-y) for x,y in zip(ph,a))
        ax.plot(ph,a,color=c,lw=1.25)
        ax.plot(ph,100-a,color=c,ls=(0,(4,2)),lw=1.25)
        handles.append(Line2D([],[],color=c,label=f'{t} °C',lw=1.6))
        if t==25:
            ax.plot(k,50,'o',ms=4,mfc='white',mec=c,zorder=5)
            ax.annotate(r'25 °C   $\mathrm{p}K_{\mathrm{a}}=9.25$',(k,50),(10.25,50),va='center',arrowprops=dict(arrowstyle='-',color=c,lw=.75))
handles.extend(Line2D([],[],color=black,ls=s,label=l) for s,l in [('-',r'$\mathrm{NH_4^+}$'),('--',r'$\mathrm{NH_3}$')])
ax.legend(handles=handles,ncol=5,loc='lower center',bbox_to_anchor=(.5,1.035))
ax.text(6.5,56,'市政污水常规 pH 区间',ha='center',color=blue,fontsize=10)
ax.text(6.5,46,r'6.5–8.0  (15 °C, $\mathrm{NH_4^+}>95\%$)',ha='center',color=blue)
ax.set(xlim=(4,12),ylim=(0,100),xticks=range(4,13),xlabel='pH',ylabel='摩尔分数 / %')
ax.spines[['top','right','bottom']].set_zorder(1)
for ext in ['png','pdf','svg']:
    fig.savefig(base.with_suffix('.'+ext),dpi=600)
