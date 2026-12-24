"""Check all magazine pages, internal assets, metadata and the search index."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,re,xml.etree.ElementTree as ET
from export_live_feed import REDIRECT_PATHS, parse_article
PUBLIC=Path(__file__).resolve().parents[1]/'public'
class Page(HTMLParser):
 def __init__(self,s):super().__init__();self.h1=0;self.ids=[];self.refs=[];self.canonical=[];self.feed(s)
 def handle_starttag(self,t,a):
  d=dict(a)
  if t=='h1':self.h1+=1
  if 'id' in d:self.ids.append(d['id'])
  if t=='link' and d.get('rel')=='canonical':self.canonical.append(d.get('href'))
  for name in ['src','href']:
   v=d.get(name,'');u=urlsplit(v)
   if v.startswith(('/','#')) or u.netloc=='acartechs.com':self.refs.append(u)
count=0;articles=0
for p in PUBLIC.rglob('index.html'):
 s=p.read_text('utf-8')
 if '/assets/magazine/site.css' not in s:continue
 if '/'+p.parent.name+'/' in REDIRECT_PATHS:continue
 noindex=bool(re.search(r'<meta\s+name="robots"\s+content="[^"]*\bnoindex\b',s,re.I))
 if noindex:continue
 count+=1;x=Page(s);assert x.h1==1,(p,'h1',x.h1);assert len(x.canonical)==1,(p,'canonical');assert len(x.ids)==len(set(x.ids)),(p,'duplicate ids');assert '\ufffd' not in s,p
 assert 'Tasarım önizlemesi' not in s,p
 assert not re.search(r'<img[^>]+src=""',s),(p,'empty image source')
 assert not re.search(r'<img[^>]+src="/assets/magazine/(?:teknoloji|bilgisayar|yazilim|yapay-zeka|mobil|oyun|sinema-dizi|uygulamalar)\.svg"',s),(p,'generic category image')
 for u in x.refs:
  if not u.path:
   assert not u.fragment or u.fragment in x.ids,(p,'anchor',u.fragment)
  else:
   target=PUBLIC/unquote(u.path).lstrip('/')
   assert target.is_file() or (target/'index.html').is_file(),(p,'missing',u.path)
 for data in re.findall(r'<script type="application/ld\+json" data-magazine-schema>(.*?)</script>',s,re.S):
  schema=json.loads(data);assert schema['@type']=='Article';assert schema['headline']
  if parse_article(p) and p.parent.name!="acartechs-editor":articles+=1
feed=json.loads((PUBLIC/'data/live-feed.json').read_text('utf-8'))
assert len(feed['items'])==articles,(len(feed['items']),articles)
assert len({x['id'] for x in feed['items']})==len(feed['items'])
assert not any(x['id'] in ['rehberler','uygulamalar','mini-oyunlar'] for x in feed['items'])
ET.parse(PUBLIC/'sitemap.xml');tree=ET.parse(PUBLIC/'wp-sitemap.xml');assert len(tree.getroot())==count
print(f'PASS {count} pages: headings, unique IDs, metadata, canonical URLs, internal links and assets; {articles} indexed articles; XML sitemaps')
