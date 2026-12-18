"""修正 docx-js 生成的内部编号，用独立字体目录渲染 PDF。不会修改系统字体或 Office 配置。"""
from paths_local import *
import subprocess,sys,shutil
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as ET
from xml.sax.saxutils import escape

W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
WP='{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}'
PIC='{http://schemas.openxmlformats.org/drawingml/2006/picture}'
def xml(x):
    return ET.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)
def normalize_word():
    with ZipFile(WORK/'body.docx') as z: parts={i:z.read(i) for i in z.namelist()}
    doc=ET.fromstring(parts['word/document.xml'])
    # docx-js 9.6.1 为每段书签和各插图重复给出相同 ID。按文档顺序重新分配。
    starts=list(doc.iter(W+'bookmarkStart'));ends=list(doc.iter(W+'bookmarkEnd'))
    assert len(starts)==len(ends)==len(load(WORK/'draft.json')['books'])
    for i,(u,v) in enumerate(zip(starts,ends),1):
        assert u.getparent()==v.getparent() and u.get(W+'name')=='Ref'+str(i)
        u.set(W+'id',str(i));v.set(W+'id',str(i))
    for tag in [WP+'docPr',PIC+'cNvPr']:
        for i,node in enumerate(doc.iter(tag),1):node.set('id',str(i))
    settings=ET.fromstring(parts['word/settings.xml'])
    if settings.find(W+'doNotAutoCompressPictures') is None:
        settings.insert(next(i for i,x in enumerate(settings)if x.tag==W+'compat'),ET.Element(W+'doNotAutoCompressPictures'))
    parts['word/settings.xml']=xml(settings)
    parts['word/document.xml']=xml(doc)
    with ZipFile(WORK/'clean.docx','w',compression=ZIP_DEFLATED)as z:
        for n,v in parts.items():z.writestr(n,v)
    (WORK/'clean.docx').replace(WORK/'body.docx')
def render():
    exe=os.environ.get('SOFFICE_BIN') or shutil.which('soffice') or '/Applications/LibreOffice.app/Contents/MacOS/soffice'
    profile=WORK/'office_profile'; profile.mkdir(exist_ok=True)
    env=os.environ.copy()
    if sys.platform=='darwin':
        fonts=Path('/System/Library/Fonts')
        root=WORK/'fonts';cache=WORK/'font_cache';lofonts=profile/'user/fonts'
        for d in (root,cache,lofonts):d.mkdir(parents=True,exist_ok=True)
        for f in [fonts/'Supplemental/Songti.ttc',*fonts.glob('STHeiti*.ttc'),*fonts.glob('Supplemental/Times New Roman*.ttf')]:
            assert f.exists(),f
            for d in (root,lofonts):
                dst=d/f.name
                if not dst.exists():dst.symlink_to(f)
        mapping={'SimSun':'Songti SC','宋体':'Songti SC','SimHei':'Heiti SC','黑体':'Heiti SC'}
        aliases=''.join(f'<alias binding="strong"><family>{k}</family><prefer><family>{v}</family></prefer></alias>' for k,v in mapping.items())
        cfg=WORK/'font.conf'
        cfg.write_text(f'<?xml version="1.0"?>\n<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">\n<fontconfig><dir>{escape(str(root))}</dir><cachedir>{escape(str(cache))}</cachedir>{aliases}</fontconfig>')
        env.update(FONTCONFIG_FILE=str(cfg),FONTCONFIG_PATH=str(WORK))
    fmt='pdf:writer_pdf_Export:{"UseLosslessCompression":{"type":"boolean","value":"true"},"ReduceImageResolution":{"type":"boolean","value":"false"},"ExportBookmarks":{"type":"boolean","value":"true"}}'
    with tempfile.TemporaryDirectory(dir=WORK) as out:
        subprocess.run([exe,'-env:UserInstallation='+profile.resolve().as_uri(),'--headless','--convert-to',fmt,'--outdir',out,str(WORK/'body.docx')],check=True,env=env,timeout=120)
        (Path(out)/'body.pdf').replace(WORK/'body.pdf')
if __name__=='__main__':
    normalize_word()
    render()
    import pymupdf
    with pymupdf.open(WORK/'body.pdf') as pdf:
        assert len([h for h in pdf.get_toc() if h[0]==1])==6
        pages=[h[2] for h in pdf.get_toc()]
    subprocess.run([os.environ.get('FCDI_NODE','node'),str(HERE/'10_thesis.cjs')],check=True,
                   env=dict(os.environ,FCDI_TOC_PAGES=json.dumps(pages)))
    normalize_word()
    render()
    with pymupdf.open(WORK/'body.pdf') as pdf:
        assert pages==[h[2] for h in pdf.get_toc()]
        print('PDF',len(pdf),'页')
