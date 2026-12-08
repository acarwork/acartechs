"""Compare every published canonical page and core assets with this checkout."""
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import Request,urlopen,build_opener,HTTPRedirectHandler
from urllib.error import HTTPError
from urllib.parse import urlsplit
import json,re,hashlib,xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1];PUBLIC=ROOT/'public';BASE='https://acartechs.com'
class Page(HTMLParser):
 def __init__(self,s):super().__init__();self.h1=[];self.title=[];self.images=[];self.descriptions=[];self.body_text=[];self.body_links=[];self.body_depth=0;self.in_h1=False;self.in_title=False;self.noindex=False;self.feed(s)
 def handle_starttag(self,t,a):
  d=dict(a)
  if t=='div' and (self.body_depth or d.get('class')=='article-text'):self.body_depth+=1
  if self.body_depth and t=='a':self.body_links.append(d.get('href',''))
  if t=='h1':self.in_h1=True
  if t=='title':self.in_title=True
  if t=='img':self.images.append(d.get('src',''))
  if t=='meta' and d.get('name')=='description':self.descriptions.append(d.get('content',''))
  if t=='meta' and d.get('name')=='robots':self.noindex='noindex' in d.get('content','')
 def handle_endtag(self,t):
  if t=='div' and self.body_depth:self.body_depth-=1
  if t=='h1':self.in_h1=False
  if t=='title':self.in_title=False
 def handle_data(self,s):
  if self.body_depth:self.body_text.append(s)
  if self.in_h1:self.h1.append(s)
  if self.in_title:self.title.append(s)
def request(url):return Request(url,headers={'User-Agent':'Mozilla/5.0','Cache-Control':'no-cache'})
def fetch(url):
 with urlopen(request(url),timeout=25) as response:return response.status,response.read()
def check(url):
 status,data=fetch(url);assert status==200,(url,status)
 path=PUBLIC/urlsplit(url).path.lstrip('/')/'index.html';local=Page(path.read_text('utf-8'));live=Page(data.decode('utf-8'))
 assert live.h1==local.h1,(url,'heading drift');assert live.title==local.title,(url,'title drift');assert live.descriptions==local.descriptions,(url,'summary drift');assert live.images==local.images,(url,'image drift');assert not live.noindex,(url,'noindex')
 assert ' '.join(' '.join(live.body_text).split())==' '.join(' '.join(local.body_text).split()),(url,'article body drift')
 assert live.body_links==local.body_links,(url,'article source or section link drift')
 return url
class NoRedirect(HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):return None
def main():
 urls=[node.text for node in ET.parse(PUBLIC/'wp-sitemap.xml').getroot().iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
 games=[BASE+'/'+p.parent.name+'/' for p in PUBLIC.glob('*/index.html') if '<canvas id="game"' in p.read_text('utf-8')]
 errors=[];checked=[]
 with ThreadPoolExecutor(max_workers=4) as pool:
  tasks={pool.submit(check,url):url for url in urls+games}
  for task in as_completed(tasks):
   try:checked.append(task.result())
   except Exception as e:errors.append({'url':tasks[task],'error':str(e)})
 assets=['assets/magazine/edition.css','assets/magazine/site.js','assets/magazine/site.css','assets/magazine/tools.js','assets/magazine/tools.css','assets/magazine/office-export.js','assets/magazine/chrome-ram-guide.webp','assets/magazine/windows-storage-guide.webp']
 for asset in assets:
  try:
   status,data=fetch(BASE+'/'+asset);expected=(PUBLIC/asset).read_bytes()
   # Git uses CRLF in this Windows checkout and LF in Cloudflare's Linux build.
   if Path(asset).suffix in {'.js','.css'}:
    data=data.replace(b'\r\n',b'\n');expected=expected.replace(b'\r\n',b'\n')
   assert hashlib.sha256(data).digest()==hashlib.sha256(expected).digest(),(asset,'deployed content differs')
  except Exception as e:errors.append({'asset':asset,'error':str(e)})
 try:
  _,data=fetch(BASE+'/data/live-feed.json');assert all(json.loads(data).get(key)==json.loads((PUBLIC/'data/live-feed.json').read_text('utf-8')).get(key) for key in ['items','tools']),'live search index drift'
 except Exception as e:errors.append({'index':str(e)})
 redirects=dict(re.findall(r"\['(/[^']+)', '(/[^']+)'\]",(ROOT/'src/worker.js').read_text('utf-8')));opener=build_opener(NoRedirect)
 for source,target in redirects.items():
  while target in redirects:target=redirects[target]
  try:
   try:response=opener.open(request(BASE+source),timeout=20)
   except HTTPError as e:response=e
   assert response.status==301 and response.headers.get('Location')==BASE+target,(source,response.status,response.headers.get('Location'))
  except Exception as e:errors.append({'redirect':source,'error':str(e)})
 try:
  try:response=urlopen(request(BASE+'/acartechs-audit-missing-page/'),timeout=20)
  except HTTPError as e:response=e
  missing=Page(response.read().decode('utf-8'));assert response.status==404 and missing.noindex and missing.h1==['Sayfa bulunamadı'],'404 page mismatch'
 except Exception as e:errors.append({'404':str(e)})
 out=ROOT/'.test-results/live-audit.json';out.parent.mkdir(exist_ok=True);report={'canonicalPages':len(urls),'games':len(games),'checkedPages':len(checked),'coreAssets':len(assets),'redirects':len(redirects),'errors':errors};out.write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf-8');print(json.dumps(report,ensure_ascii=True,indent=2))
 if errors:raise SystemExit(1)
if __name__=='__main__':main()
