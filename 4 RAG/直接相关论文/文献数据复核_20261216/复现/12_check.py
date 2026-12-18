"""检查图、表、书目、文献链接、版式及出图数据。发布时只复制已经通过检查的文档和工作簿。"""
from paths_local import *
from zipfile import ZipFile
from lxml import etree as ET
import io,sys,shutil
from PIL import Image
import pymupdf as fitz
from collections import Counter
s=load(WORK/'draft.json')
refs=read_csv(TABLE/'12_章节引文对照.csv');lib=library()
sources='\n'.join((HERE/f'第{c}章_正文.md').read_text() for c in range(1,6))
keys=[k for group in re.findall(r'\{\{(.*?)\}\}',sources) for k in group.split(',')]
assert list(dict.fromkeys(keys))==[b['k'] for b in s['books']]
assert len(refs)==len(s['books'])==84 and len(set(keys))==84
for n,(r,b)in enumerate(zip(refs,s['books']),1):
    assert r['文献编号']==b['k'] and r['引文序号']==f'[{n}]' and r['原文定位'] and r['引用位置']
    if b['k'] in ('CN2023','GB18918','GB3838'):
        assert not r['DOI'] and not r['主文路径']
        assert r['书目信息']==b['b'] and r['原文定位'].endswith(b['b'])
        continue
    if b['k']=='EMERSON1975':
        assert r['DOI']=='10.1139/f75-274' and r['DOI'] in b['b'] and not r['主文路径']
        continue
    assert r['DOI'].lower() in b['b'].lower() and (BASE/r['主文路径']).is_file()
    if r['补充材料路径']:assert (BASE/r['补充材料路径']).is_file()
    assert Path(r['主文路径']).parts[0] in ('5全部文献','1论文写作与大纲')
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','wp':'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'}
def check_prose(t,body=True):
    t=re.sub(r'https?://\S+|DOI:\S+|evidence_quote','',t)
    bad=re.search(r'_|[{}$⟦⟧\x60]|\\[a-zA-Z]|\*\*|[57]0\s*mL|Gemini|Antigravity|Codex|AGY|注：注：',t,re.I)
    assert not bad,t[bad.start()-20:bad.end()+20]
    if not body:return
    assert '1.1研究背景' in ''.join(t.split())
    assert all('第'+c+'章' in t for c in '一二三四五')
idx=next(i for i,r in enumerate(refs,1) if r['文献编号']=='L37')
with ZipFile(WORK/'body.docx') as z:
    assert z.testzip() is None
    xml=ET.fromstring(z.read('word/document.xml'))
    q=lambda path:xml.xpath(path,namespaces=ns)
    check_prose('\n'.join(q('//w:t/text()')))
    for name in z.namelist():
        if name.startswith('word/header') and name.endswith('.xml'):
            assert not re.search(r'第1至2章|Gemini|Antigravity|Codex|AGY',''.join(ET.fromstring(z.read(name)).itertext()))
    assert '第1至5章' in z.read('docProps/core.xml').decode()
    bold=q('//w:r[w:rPr/w:b[not(@w:val="false" or @w:val="0")]]/w:t/text()')
    for span in re.findall(r'\*\*([^*]+)\*\*',sources):
        assert span in ''.join(bold),span
    assert q('//w:t[contains(.,"deepseek-v4.1-flash")]') and q('//w:t[contains(.,"Peak Table")]')
    ref66=q(f'//w:p[.//w:bookmarkStart[@w:name="Ref{idx}"]]')[0]
    assert 'Ca2+/Na+' in ''.join(ref66.itertext())
    assert '2+' in ref66.xpath('.//w:r[w:rPr/w:vertAlign[@w:val="superscript"]]/w:t/text()',namespaces=ns)
    paragraphs=[''.join(x.itertext()) for x in q('//w:p')]
    for n in range(1,len(refs)+1):
        assert any(t.startswith(f'[{n}]') and len(t)>40 for t in paragraphs)
    slots=[x['s'] for x in s['body'] if x['t']=='slot']
    assert len(slots)==16
    for slot in slots:
        assert slot in [t.replace('\xa0',' ') for t in paragraphs],slot
    assert len(q('//w:pPr/w:shd[@w:fill="FFF4DC"]'))>=16
    assert len(q('//w:vertAlign[@w:val="subscript"]'))>100
    runs=q('//w:r')
    pairs=Counter((''.join(a.itertext()),''.join(b.itertext())) for a,b in zip(runs,runs[1:]) if b.xpath('w:rPr/w:vertAlign[@w:val="subscript"]',namespaces=ns))
    required=Counter(re.findall(r'⟦([^;]+);([^⟧]+)⟧',str(s['body'])))
    assert required<=pairs,required-pairs
    ids=q('//w:bookmarkStart/@w:id')
    names=q('//w:bookmarkStart/@w:name')
    links=q('//w:hyperlink/@w:anchor')
    assert ids==q('//w:bookmarkEnd/@w:id') and len(ids)==len(set(ids))==len(refs)
    assert len(links)==len(keys)
    assert set(links)==set(names) and list(dict.fromkeys(links))==names
    assert all(t.strip('[],')==a[3:]for a,t in zip(links,q('//w:hyperlink[@w:anchor]//w:t/text()'),strict=True))
    assert len(set(q('//wp:docPr/@id')))==len(q('//wp:inline'))==23
    assert len(q('//w:tbl'))==9 and len(q('//w:pStyle[@w:val="Heading1"]'))==6
    counts=[len(tab['rows'])-1 for tab in s['front']]
    assert [len(tab.findall('w:tr',ns))-1 for tab in q('//w:tbl')[:2]]==counts
    for tab in q('//w:tbl')[:2]:
        assert tab.xpath('w:tr[1]/w:trPr/w:tblHeader',namespaces=ns)
        assert tab.xpath('.//w:vertAlign[@w:val="subscript"]',namespaces=ns)
    front_pairs=Counter(re.findall(r'⟦([^;]+);([^⟧]+)⟧',str(s['front'])))
    assert required+front_pairs<=pairs
    glossary='主要符号与缩略语对照表.md'
    check_prose((WORK/glossary).read_text(),body=False)
    assert not re.search(r'[_$\\⟦⟧]',(WORK/glossary).read_text())
    rels=ET.fromstring(z.read('word/_rels/document.xml.rels'))
    doi={r.get('Target').lower() for r in rels if r.get('TargetMode')=='External'}
    assert doi=={'https://doi.org/'+v['DOI'].lower() for v in refs if v['DOI']}
    imgs=[z.read(k)for k in z.namelist()if k.startswith('word/media/')and k.endswith('.png')]
    assert len(imgs)==23
    fig=[x for x in s['body'] if x['t']=='fig']
    eq=[x for x in s['body'] if x['t']=='eq']
    for items,chapter_counts in [(fig,(5,4)),(eq,(3,8,3)),([x for x in s['body'] if x['t']=='tab'],(2,3,2))]:
        assert [x['n'] for x in items]==[f'{c}.{i+1}' for c,n in enumerate(chapter_counts,1) for i in range(n)]
    expected=[]
    media={r.get('Id'):r.get('Target') for r in rels}
    embeds=q('//*[local-name()="blip"]/@*[local-name()="embed"]')
    for f,rid in zip((x for x in s['body'] if x['t'] in ('fig','eq')),embeds,strict=True):
        assert z.read('word/'+media[rid])==Path(f['path']).read_bytes()
        path=Path(f['path']);assert path.read_bytes() in imgs
        with Image.open(path) as im:
            assert min(im.info['dpi'])>=599 and im.width*25.4/f['w']>595
            expected.append(im.size)
        if f['t']=='eq':continue
        with fitz.open(path.with_suffix('.pdf'))as fr:
            assert len(fr)==1 and fr[0].get_drawings()
        v=path.with_suffix('.svg' if f['n'].startswith('2') or f['n']=='1.1'else '.drawio')
        vector=ET.parse(str(v))
        if v.suffix=='.drawio':assert len(vector.findall('.//mxCell'))>8
        else:assert len(vector.findall('.//{*}path'))>10 and not vector.findall('.//{*}image')
    raw=r'\{\{|\}\}|\$|\\[A-Za-z]+|⟦|⟧'
    assert not re.search(raw,''.join(q('//w:t/text()')))
    assert all('('+e['n']+')' in ''.join(q('//w:t/text()')) for e in eq)
    assert any('分离回收' in z.read(k).decode() for k in z.namelist() if k.startswith('word/header'))
    assert not re.search(r'\{\{|undefined|NaN|TODO',''.join(q('//w:t/text()')))
with fitz.open(WORK/'body.pdf') as doc:
    npage=len(doc);titles=doc.get_toc()
    assert sum(1 for t in titles if t[0]==1)==6
    assert len(titles)==len([x for x in s['body'] if x['t'].startswith('h')])+1
    assert [(i['width'],i['height']) for p in doc for i in p.get_image_info()]==expected
    text=[''.join(p.get_text().split())for p in doc]
    assert not any(re.search('[□�]|ERROR!|#REF!',t)for t in text)
    check_prose('\n'.join(p.get_text() for p in doc))
    assert not re.search(raw,''.join(text))
    assert all('分离回收' in t for t in text[1::2])
    assert titles[0][2]==6 and '目录' in text[3] and '目录（续）' in text[4] and '主要符号与缩略语对照表' in text[1]
    for i,tab in enumerate(s['front']):
        assert tab['c'] in text[i+1]
        for row in tab['rows']:
            assert ''.join(row[1].split()) in text[i+1],row
    eqpages={}
    for e in eq:
        pages=[p for p in doc if '('+e['n']+')' in text[p.number]]
        assert len(pages)==1 and Image.open(e['path']).size in [(i['width'],i['height']) for i in pages[0].get_image_info()]
        assert any(w[4]=='('+e['n']+')' and abs(w[2]-510)<2 for w in pages[0].get_text('words'))
        eqpages[e['n']]=pages[0].number+1
    for p in doc:
        assert abs(p.rect.width-595)<1 and abs(p.rect.height-842)<1
        header=p.get_text(clip=fitz.Rect(0,0,595,85))
        if not p.number:continue
        assert str(p.number+1) in header
    for tag,count in [('Fig.',9),('Table',7)]:
        assert sum(len(re.findall(tag+r'\d\.\d',t))for t in text)==count
    labels={}
    for f in fig:
        which=[j for j,t in enumerate(text) if 'Fig.'+f['n'] in t]
        assert len(which)==1 and doc[which[0]].get_image_info() and '图'+f['n'] in text[which[0]]
        labels['图'+f['n']]=which[0]+1
    for table_index,f in enumerate((x for x in s['body'] if x['t']=='tab'),2):
        page=next(i for i,t in enumerate(text) if 'Table'+f['n']in t)
        assert '表'+f['n'] in text[page]
        tail=''.join(q('//w:tbl')[table_index].findall('w:tr',ns)[-1].find('w:tc',ns).itertext()).split('[')[0]
        assert ''.join(tail.split()) in text[page],(f['n'],tail)
        labels['表'+f['n']]=page+1
    if '--preview' in sys.argv:
        import subprocess
        folder=Path(os.environ.get('PREVIEW_DIR',WORK/'pdf_preview'))
        folder.mkdir(exist_ok=True,parents=True)
        pages={1,2,3,npage,44,*labels.values(),*eqpages.values(),*(t[2] for t in titles if t[0]==1)}
        for page in sorted(pages):
            subprocess.run(['pdftoppm','-png','-r','110','-f',str(page),'-l',str(page),'-singlefile',str(WORK/'body.pdf'),str(folder/f'page-{page:02}')],check=True)
        print(folder,sorted(pages))
    lk=[i for p in doc for i in p.get_links()]
    assert {i['uri'].lower() for i in lk if i['kind']==2}==doi
    jumps=[i for i in lk if i['kind']==1]
    assert len(jumps)==len(links)
    dests={}
    for pg in range(titles[-1][2]-1,len(doc)):
        for item in doc[pg].get_text('words'):
            if re.fullmatch(r'\[\d+\]',item[4]):dests[int(item[4][1:-1])]=(pg,item[1])
    assert len(dests)==len(refs),dests
    alltargets={n:0 for n in dests}
    digits=[]
    for page in doc:
        if page.number>=titles[-1][2]-1:break
        chars=[c for b in page.get_text('rawdict',flags=0)['blocks'] for line in b.get('lines',[]) for span in line['spans'] for c in span['chars'] if c['c'].isdigit()]
        for link in page.get_links():
            if link['kind']==1:
                digits.append(''.join(c['c'] for c in chars if (fitz.Rect(c['bbox']).tl+fitz.Rect(c['bbox']).br)*0.5 in link['from']))
    for j,label in zip(jumps,digits,strict=True):
        best=min((abs(j['to'].y-y),n)for n,(p,y)in dests.items()if p==j['page'])
        assert label==str(best[1]),(label,best)
        assert best[0]<20,(best,j)
        alltargets[best[1]]+=1
    assert Counter(int(x[3:]) for x in links)==alltargets
    if sys.platform=='darwin':
        fonts={font[3].split('+')[-1]for p in doc for font in p.get_fonts()}
        assert {'STSongti-SC-Regular','STHeitiSC-Medium','TimesNewRomanPSMT'}<=fonts
results=read_csv(TABLE/'05_指标长表.csv');plot=read_csv(FIG/'作图数据.csv')
assert all(t['核对方式']!='另查原页'for t in read_csv(TABLE/'08_原文定位.csv'))
checks=dict(文件总数=len(read_csv(TABLE/'02_文件对应.csv')),文献记录=len(lib),纳入=sum(v['文献组']!='未纳入'for v in lib.values()),原始研究=len(set(t['编号']for t in results)),试验与配方=len(read_csv(TABLE/'04_实验组.csv')),指标条目=len(results),图中数据=len(plot),图中数据来源=dict(Counter(x['取值方式']for x in plot)),页数=npage,插图数=len(fig),表格数=7,前置表数据行数=counts,公式数=len(eq),公式页码=eqpages,未解析引文键=0,公式源码残留=0,正文下划线残留=0,行内变量下标=len(q('//w:vertAlign[@w:val="subscript"]')),图表页码=labels,文献条数=len(refs),已核对内部引文跳转=len(links),外部DOI条数=len(doi),占位段=len(slots))
print(checks)
save(WORK/'本次校验.json',checks)
if '--publish' in sys.argv or '--publish-doc' in sys.argv:
    dest=BASE/'1论文写作与大纲/学位论文初稿_第1至5章_20261217'
    dest.mkdir(exist_ok=True)
    bk='FCDI除铵及材料机理文献数据.xlsx'
    if '--publish' in sys.argv:assert (WORK/bk).is_file()
    for a,b in [(WORK/glossary,dest/glossary),(WORK/'body.docx',dest/'学位论文初稿_第1至5章_含图表.docx'),(WORK/'body.pdf',dest/'学位论文初稿_第1至5章_排版预览.pdf'),(WORK/bk,DATA/bk),(WORK/'本次校验.json',HERE/'本次校验.json')]:
        if a==WORK/bk and '--publish' not in sys.argv:continue
        t=b.with_suffix(b.suffix+'.part')
        shutil.copyfile(a,t)
        assert sha(t)==sha(a)
        t.replace(b)
    desk=BASE/'00_我的工作台/05_最新可交稿'
    for f in dest.iterdir():
        if f.name in ('学位论文初稿_第1至5章_含图表.docx','学位论文初稿_第1至5章_排版预览.pdf'):
            link=desk/f.name
            if link.is_symlink():link.unlink()
            link.symlink_to(os.path.relpath(f,desk))
    for link in desk.iterdir():
        if link.is_symlink() and link.resolve().parent==DOC:link.unlink()
    print('已输出',dest)
