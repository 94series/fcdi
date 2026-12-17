"""可选联网步骤，只用公开 DOI 查书目信息。离线重绘不依赖此步骤。"""
from paths_local import *
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
import time,requests,html
cache=WORK/'crossref'
cache.mkdir(exist_ok=True)
def get(r):
    doi=r['DOI'];key=r['编号'];target=cache/(key+'.json')
    if not doi:return
    if target.exists() and load(target)['DOI'].lower()==doi.lower():return
    for j in range(2):
        try:
            resp=requests.get('https://api.crossref.org/works/'+doi,headers={'User-Agent':'LocalBibliographyCheck/1.0'},timeout=(6,16))
            if resp.status_code==404:return
            resp.raise_for_status()
            ans=resp.json()['message']
            few={k:ans.get(k) for k in ('DOI','title','author','volume','issue','page','article-number','published-print','published-online','published','container-title','type')}
            assert few['DOI'].lower()==doi.lower()
            save(target,few)
            return
        except Exception:
            if j: print('未取回',doi)
            else: time.sleep(3)
        finally:time.sleep(0.6)
def slim(s):return re.sub(r'[\W_]+','',unicodedata.normalize('NFKC',re.sub(r'<.*?>','',s or '')).lower())
def summary():
    items=[];out={}
    frozen=load(HERE/'公开书目.json') if (HERE/'公开书目.json').exists() else {}
    for k,r in library().items():
        p=cache/(k+'.json')
        if not r['DOI']:continue
        a=load(p) if p.exists() else frozen.get(k)
        if not a or a['DOI'].lower()!=r['DOI'].lower():continue
        out[k]=a
        t0=r['题名'];t1=html.unescape(a['title'][0])
        sim=SequenceMatcher(None,slim(t0),slim(t1)).ratio()
        author=a['author'][0].get('family','') if a['author'] else ''
        if sim<0.95 or slim(author)!=slim(r['首作者']):print('复核',k,round(sim,2),author,t1[:86])
        items.append(dict(编号=k,DOI=a['DOI'],注册题名=t1,第一作者=author,刊名=html.unescape((a['container-title'] or [''])[0]),卷=a['volume'],期=a['issue'],页码或文章号=a['page'] or a['article-number'],卷期年=(a['published-print'] or a['published'] or {'date-parts':[['']]})['date-parts'][0][0],在线年=(a['published-online'] or {'date-parts':[['']]})['date-parts'][0][0]))
    print('Crossref',len(items),'/',sum(bool(r['DOI']) for r in library().values()))
    if items:write_csv(TABLE/'03_DOI书目核对.csv',items)
    if items and '--offline' not in __import__('sys').argv:save(HERE/'公开书目.json',out)
if __name__=='__main__':
    lib=library()
    priority='P07 M14 L08 P16 P23 P17 P26 P09 L51 L87 R01 R02 R05 R06 R04 P31 P32 P36 P18 P21 P20 P33 A05 A07 A04 P13 P02 L86 M02 M11 L56 L27 L75 L65 L79 M06 M07 P10 P25 P35'.split()
    if '--offline' not in __import__('sys').argv:
        with ThreadPoolExecutor(3) as ex:list(ex.map(get,[lib[x] for x in priority]+[y for x,y in lib.items() if x not in priority]))
    summary()
