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
sources='\n'.join((HERE/f'第{c}章_正文.md').read_text() for c in (1,2))
keys=[k for group in re.findall(r'\{\{(.*?)\}\}',sources) for k in group.split(',')]
assert list(dict.fromkeys(keys))==[b['k'] for b in s['books']]
assert len(refs)==len(s['books'])
for n,(r,b)in enumerate(zip(refs,s['books']),1):
    assert r['文献编号']==b['k'] and r['引文序号']==f'[{n}]' and r['原文定位'] and r['引用位置']
    if b['k']=='EMERSON1975':
        assert r['DOI']=='10.1139/f75-274' and r['DOI'] in b['b'] and not r['主文路径']
        continue
    assert r['DOI'].lower() in b['b'].lower() and (BASE/r['主文路径']).is_file()
    if r['补充材料路径']:assert (BASE/r['补充材料路径']).is_file()
    assert Path(r['主文路径']).parts[0]=='5全部文献'
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','wp':'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'}
def check_prose(t):
    assert '_' not in t
    assert '1.1含铵废水处理与铵资源回收' in ''.join(t.split())
assert refs[65]['文献编号']=='L37' and 'Ca²⁺/Na⁺' in refs[65]['书目信息']
with ZipFile(WORK/'body.docx') as z:
    assert z.testzip() is None
    xml=ET.fromstring(z.read('word/document.xml'))
    q=lambda path:xml.xpath(path,namespaces=ns)
    check_prose('\n'.join(q('//w:t/text()')))
    ref66=q('//w:p[.//w:bookmarkStart[@w:name="Ref66"]]')[0]
    assert 'Ca2+/Na+' in ''.join(ref66.itertext())
    assert '2+' in ref66.xpath('.//w:r[w:rPr/w:vertAlign[@w:val="superscript"]]/w:t/text()',namespaces=ns)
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
    assert len(set(q('//wp:docPr/@id')))==len(q('//wp:inline'))==20
    assert len(q('//w:tbl'))==6 and len(q('//w:pStyle[@w:val="Heading1"]'))==3
    assert len(q('//w:tbl[last()]/w:tr[3]/w:tc[not(.//w:t/text())]'))==3
    counts=[len(tab['rows'])-1 for tab in s['front']]
    assert counts==[29,31]
    assert [len(tab.findall('w:tr',ns))-1 for tab in q('//w:tbl')[:2]]==counts
    for tab in q('//w:tbl')[:2]:
        assert tab.xpath('w:tr[1]/w:trPr/w:tblHeader',namespaces=ns)
        assert tab.xpath('.//w:vertAlign[@w:val="subscript"]',namespaces=ns)
    front_pairs=Counter(re.findall(r'⟦([^;]+);([^⟧]+)⟧',str(s['front'])))
    assert required+front_pairs<=pairs
    glossary='主要符号与缩略语对照表.md'
    assert not re.search(r'[_$\\⟦⟧]',(WORK/glossary).read_text())
    rels=ET.fromstring(z.read('word/_rels/document.xml.rels'))
    doi={r.get('Target').lower() for r in rels if r.get('TargetMode')=='External'}
    assert doi=={'https://doi.org/'+v['DOI'].lower() for v in refs if v['DOI']}
    imgs=[z.read(k)for k in z.namelist()if k.startswith('word/media/')and k.endswith('.png')]
    assert len(imgs)==20
    fig=[x for x in s['body'] if x['t']=='fig']
    eq=[x for x in s['body'] if x['t']=='eq']
    for items,chapter_counts in [(fig,(5,4)),(eq,(8,3)),([x for x in s['body'] if x['t']=='tab'],(2,2))]:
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
    assert not re.search(r'\{\{|待补|undefined|NaN|TODO',''.join(q('//w:t/text()')))
with fitz.open(WORK/'body.pdf') as doc:
    npage=len(doc);titles=doc.get_toc()
    assert sum(1 for t in titles if t[0]==1)==3
    assert len(titles)==len([x for x in s['body'] if x['t'].startswith('h')])+1
    assert [(i['width'],i['height']) for p in doc for i in p.get_image_info()]==expected
    text=[''.join(p.get_text().split())for p in doc]
    assert not any(re.search('[□�]|ERROR!|#REF!',t)for t in text)
    check_prose('\n'.join(p.get_text() for p in doc))
    assert 'Ca2+/Na+' in ''.join(text).rsplit('[66]',1)[1].split('[67]')[0]
    assert not re.search(raw,''.join(text))
    assert all(len(t)>120 or 'Fig.' in t for t in text)
    assert all('分离回收' in t for t in text[1::2])
    assert titles[0][2]==3 and '主要符号与缩略语对照表' in text[0]
    for i,tab in enumerate(s['front']):
        assert tab['c'] in text[i]
        for row in tab['rows']:
            assert ''.join(row[1].split()) in text[i],row
    eqpages={}
    for e in eq:
        pages=[p for p in doc if '('+e['n']+')' in text[p.number]]
        assert len(pages)==1 and Image.open(e['path']).size in [(i['width'],i['height']) for i in pages[0].get_image_info()]
        eqpages[e['n']]=pages[0].number+1
    for p in doc:
        assert abs(p.rect.width-595)<1 and abs(p.rect.height-842)<1
        header=p.get_text(clip=fitz.Rect(0,0,595,85))
        assert str(p.number+1) in header
    for tag,count in [('Fig.',9),('Table',4)]:
        assert sum(len(re.findall(tag+r'\d\.\d',t))for t in text)==count
    labels={}
    for f in fig:
        which=[j for j,t in enumerate(text) if 'Fig.'+f['n'] in t]
        assert len(which)==1 and doc[which[0]].get_image_info() and '图'+f['n'] in text[which[0]]
        labels['图'+f['n']]=which[0]+1
    for f in [x for x in s['body'] if x['t']=='tab']:
        page=next(i for i,t in enumerate(text) if 'Table'+f['n']in t)
        assert '表'+f['n'] in text[page]
        tail=f['rows'][-1][0].split('[')[0].translate(str.maketrans('₂₄⁻¹','24−1'))
        assert ''.join(tail.split()) in text[page],(f['n'],tail)
        labels['表'+f['n']]=page+1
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
checks=dict(文件总数=len(read_csv(TABLE/'02_文件对应.csv')),文献记录=len(lib),纳入=sum(v['文献组']!='未纳入'for v in lib.values()),原始研究=len(set(t['编号']for t in results)),试验与配方=len(read_csv(TABLE/'04_实验组.csv')),指标条目=len(results),图中数据=len(plot),图中数据来源=dict(Counter(x['取值方式']for x in plot)),页数=npage,插图数=len(fig),表格数=6,前置表数据行数=counts,公式数=len(eq),公式页码=eqpages,未解析引文键=0,公式源码残留=0,正文下划线残留=0,行内变量下标=sum(required.values()),图表页码=labels,文献条数=len(refs),已核对内部引文跳转=len(links),外部DOI条数=len(doi),设计矩阵=load(WORK/'设计核对.json'))
print(checks)
save(WORK/'本次校验.json',checks)
if '--publish' in sys.argv or '--publish-doc' in sys.argv:
    bk='FCDI除铵及材料机理文献数据.xlsx'
    if '--publish' in sys.argv:assert (WORK/bk).is_file()
    for a,b in [(WORK/glossary,DOC/glossary),(WORK/'body.docx',DOC/'第一章与第二章_含图表.docx'),(WORK/'body.pdf',DOC/'第一章与第二章_排版预览.pdf'),(WORK/bk,DATA/bk),(WORK/'本次校验.json',HERE/'本次校验.json')]:
        if a==WORK/bk and '--publish' not in sys.argv:continue
        t=b.with_suffix(b.suffix+'.part')
        shutil.copyfile(a,t)
        assert sha(t)==sha(a)
        t.replace(b)
    print('已输出',DOC,DATA)
