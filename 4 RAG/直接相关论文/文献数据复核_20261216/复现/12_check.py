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
assert len(refs)==len(s['books'])
for n,(r,b)in enumerate(zip(refs,s['books']),1):
    assert r['文献编号']==b['k'] and r['引文序号']==f'[{n}]' and r['原文定位'] and r['引用位置']
    assert r['DOI'].lower() in b['b'].lower() and (BASE/r['主文路径']).is_file()
    if r['补充材料路径']:assert (BASE/r['补充材料路径']).is_file()
    assert Path(r['主文路径']).parts[0]=='5全部文献'
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','wp':'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'}
with ZipFile(WORK/'body.docx') as z:
    assert z.testzip() is None
    xml=ET.fromstring(z.read('word/document.xml'))
    q=lambda path:xml.xpath(path,namespaces=ns)
    ids=q('//w:bookmarkStart/@w:id')
    names=q('//w:bookmarkStart/@w:name')
    links=q('//w:hyperlink/@w:anchor')
    assert ids==q('//w:bookmarkEnd/@w:id') and len(ids)==len(set(ids))==len(refs)
    assert set(links)==set(names) and list(dict.fromkeys(links))==names
    assert all(t.strip('[],')==a[3:]for a,t in zip(links,q('//w:hyperlink[@w:anchor]//w:t/text()'),strict=True))
    assert len(set(q('//wp:docPr/@id')))==len(q('//wp:inline'))==6
    assert len(q('//w:tbl'))==5 and len(q('//w:pStyle[@w:val="Heading1"]'))==3
    assert len(q('//w:tbl[last()]/w:tr[3]/w:tc[not(.//w:t/text())]'))==3
    rels=ET.fromstring(z.read('word/_rels/document.xml.rels'))
    doi={r.get('Target').lower() for r in rels if r.get('TargetMode')=='External'}
    assert doi=={'https://doi.org/'+v['DOI'].lower() for v in refs if v['DOI']}
    imgs=[z.read(k)for k in z.namelist()if k.startswith('word/media/')and k.endswith('.png')]
    assert len(imgs)==6
    fig=[x for x in s['body'] if x['t']=='fig']
    expected=[]
    for f in fig:
        path=Path(f['path']);assert path.read_bytes() in imgs
        with Image.open(path) as im:
            assert min(im.info['dpi'])>=599 and im.width*25.4/f['w']>595
            expected.append(im.size)
        with fitz.open(path.with_suffix('.pdf'))as fr:
            assert len(fr)==1 and fr[0].get_drawings()
        v=path.with_suffix('.svg' if f['n'].startswith('2')else '.drawio')
        vector=ET.parse(str(v))
        if v.suffix=='.drawio':assert len(vector.findall('.//mxCell'))>8
        else:assert len(vector.findall('.//{*}path'))>10 and not vector.findall('.//{*}image')
    assert not re.search(r'\{\{|待补|undefined|NaN|TODO',''.join(q('//w:t/text()')))
with fitz.open(WORK/'body.pdf') as doc:
    npage=len(doc);titles=doc.get_toc()
    assert sum(1 for t in titles if t[0]==1)==3
    assert len(titles)==len([x for x in s['body'] if x['t'].startswith('h')])+1
    assert [(i['width'],i['height']) for p in doc for i in p.get_image_info()]==expected
    text=[''.join(p.get_text().split())for p in doc]
    assert not any(re.search('[□�]|ERROR!|#REF!',t)for t in text)
    assert all(len(t)>120 for t in text)
    for p in doc:
        assert abs(p.rect.width-595)<1 and abs(p.rect.height-842)<1
        header=p.get_text(clip=fitz.Rect(0,0,595,85))
        assert str(p.number+1) in header
    for tag,count in [('Fig.',6),('Table',5)]:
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
    for j in jumps:
        best=min((abs(j['to'].y-y),n)for n,(p,y)in dests.items()if p==j['page'])
        assert best[0]<20,(best,j)
        alltargets[best[1]]+=1
    assert Counter(int(x[3:]) for x in links)==alltargets
    if sys.platform=='darwin':
        fonts={font[3].split('+')[-1]for p in doc for font in p.get_fonts()}
        assert {'STSongti-SC-Regular','STHeitiSC-Medium','TimesNewRomanPSMT'}<=fonts
results=read_csv(TABLE/'05_指标长表.csv');plot=read_csv(FIG/'作图数据.csv')
assert all(t['核对方式']!='另查原页'for t in read_csv(TABLE/'08_原文定位.csv'))
checks=dict(文件总数=len(read_csv(TABLE/'02_文件对应.csv')),文献记录=len(lib),纳入=sum(v['文献组']!='未纳入'for v in lib.values()),原始研究=len(set(t['编号']for t in results)),试验与配方=len(read_csv(TABLE/'04_实验组.csv')),指标条目=len(results),图中数据=len(plot),图中数据来源=dict(Counter(x['取值方式']for x in plot)),页数=npage,图表页码=labels,文献条数=len(refs),已核对内部引文跳转=len(links),外部DOI条数=len(doi),设计矩阵=load(WORK/'设计核对.json'))
print(checks)
save(WORK/'本次校验.json',checks)
if '--publish' in sys.argv:
    bk='FCDI除铵及材料机理文献数据.xlsx'
    assert (WORK/bk).is_file()
    for a,b in [(WORK/'body.docx',DOC/'第一章与第二章_含图表.docx'),(WORK/'body.pdf',DOC/'第一章与第二章_排版预览.pdf'),(WORK/bk,DATA/bk),(WORK/'本次校验.json',HERE/'本次校验.json')]:
        t=b.with_suffix(b.suffix+'.part')
        shutil.copyfile(a,t)
        assert sha(t)==sha(a)
        t.replace(b)
    print('已输出',DOC,DATA)
