"""Refresh social metadata, article schema and canonical sitemap."""
from pathlib import Path
from html import escape,unescape
from urllib.parse import urljoin
import re,json
from export_live_feed import parse_article, REDIRECT_PATHS
PUBLIC=Path(__file__).resolve().parents[1]/'public';origin='https://acartechs.com';urls=[]
SEO_COPY={
 '/':('Teknoloji haberleri, analizler ve rehberler · Acartechs','Yapay zekâ, mobil, bilgisayar, yazılım ve oyun dünyasından güncel haberler, anlaşılır analizler ve uygulamalı teknoloji rehberleri.'),
 '/haberler/':('Teknoloji haberleri arşivi · Acartechs','Acartechs teknoloji haberleri arşivinde yapay zekâ, mobil, bilgisayar, yazılım ve oyun dünyasındaki haberleri keşfedin.'),
 '/yapay-zeka/':('Yapay zekâ haberleri ve rehberleri · Acartechs','Yapay zekâ modelleri, ürün duyuruları, güvenlik ve gerçek kullanım senaryoları hakkında güncel haberler ve açıklayıcı rehberler.'),
 '/mobil/':('Mobil haberleri ve telefon rehberleri · Acartechs','Android ve iPhone güncellemeleri, uygulamalar, mobil güvenlik ve telefon özellikleri hakkında güncel haberler ve pratik rehberler.'),
 '/bilgisayar/':('Bilgisayar haberleri ve rehberleri · Acartechs','Bilgisayar donanımı, Windows, performans, depolama ve çevre birimleri hakkında güncel gelişmeler ve uygulanabilir rehberler.'),
 '/yazilim/':('Yazılım ve geliştirici haberleri · Acartechs','Yazılım araçları, geliştirici platformları, açık kaynak projeler ve güvenlik güncellemeleri hakkında haberler ve teknik açıklamalar.'),
 '/teknoloji/':('Teknoloji haberleri ve gelişmeler · Acartechs','Şirketler, ürünler, internet güvenliği ve dijital yaşam alanlarındaki önemli teknoloji gelişmelerini anlaşılır biçimde takip edin.'),
 '/oyun/':('Oyun haberleri, çıkışlar ve platformlar · Acartechs','Oyun duyuruları, güncellemeler, platformlar ve sektördeki gelişmeler hakkında güncel haberler ve açıklayıcı içerikler.'),
 '/sinema-dizi/':('Sinema ve dizi haberleri · Acartechs','Bilim kurgu, teknoloji temalı yapımlar, fragmanlar ve dijital yayın platformlarından seçilmiş sinema ve dizi haberleri.'),
 '/rehberler/':('Teknoloji rehberleri ve nasıl yapılır içerikleri · Acartechs','Telefon, sosyal medya, bilgisayar ve dijital hesaplar için adım adım teknoloji rehberleri; işlem öncesi etkiler ve resmi bağlantılar.'),
 '/uygulamalar/':('Ücretsiz çevrimiçi teknoloji araçları · Acartechs','Tarayıcıda çalışan PDF, görsel, metin ve dosya araçlarını keşfedin. Desteklenen dosya türleri, sınırlar ve kullanım adımları açıkça belirtilir.'),
}
for p in PUBLIC.rglob('index.html'):
 s=p.read_text('utf-8')
 if '/assets/magazine/site.css' not in s:continue
 if re.search(r'<meta\s+name="robots"\s+content="[^"]*\bnoindex\b',s,re.I):continue
 route='/'+p.parent.relative_to(PUBLIC).as_posix().strip('.')+'/' if p.parent!=PUBLIC else '/';route=route.replace('//','/')
 if route in REDIRECT_PATHS:
  continue
 title_match=re.search(r'<title>(.*?)</title>',s,re.S|re.I);desc_match=re.search(r'<meta name="description" content="([^"]*)"',s,re.I)
 if not title_match or not desc_match:continue
 title=unescape(title_match.group(1));desc=desc_match.group(1)
 if route in SEO_COPY:
  title,desc=SEO_COPY[route]
  s=re.sub(r'<title>.*?</title>','<title>'+escape(title)+'</title>',s,count=1,flags=re.S|re.I)
  s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+escape(desc,quote=True)+'">',s,count=1,flags=re.I)
 article=parse_article(p) if p.parent!=PUBLIC else None
 image_path=article['image'] if article and article['image'] else '/assets/magazine/brand-cover.png'
 if image_path.endswith('.svg'):
  raster=image_path[:-4]+'.png'
  image_path=raster if (PUBLIC/raster.lstrip('/')).exists() else '/assets/magazine/brand-cover.png'
 image=urljoin(origin,image_path)
 s=re.sub(r'<meta (?:property="og:[^"]+"|name="twitter:[^"]+")[^>]*>','',s)
 s=re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>','',s,flags=re.S)
 s=re.sub(r'<script type="application/ld\+json" data-magazine-site-schema>.*?</script>','',s,flags=re.S)
 s=re.sub(r'<meta name="google-adsense-account"[^>]*>','',s)
 s=s.replace('</head>','<meta name="google-adsense-account" content="ca-pub-4367344438750629"></head>')
 tags=f'<meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Acartechs"><meta property="og:type" content="{"article" if article else "website"}"><meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{origin+route}"><meta property="og:image" content="{escape(image,quote=True)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(title,quote=True)}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{escape(image,quote=True)}">'
 if article:
  schema={'@context':'https://schema.org','@type':'Article','headline':article['title'],'description':article['excerpt'],'mainEntityOfPage':origin+route,'image':image,'inLanguage':'tr-TR','author':{'@type':'Organization','name':'Acartechs Editör','url':origin+'/yazar/acartechs-editor/'},'publisher':{'@type':'Organization','name':'Acartechs','url':origin}}
  if not article['image']:schema.pop('image',None)
  if article['date']:schema['datePublished']=article['date']
  reviewed=re.search(r'data-reviewed="(\d{4}-\d{2}-\d{2})"',s)
  if reviewed:schema['dateModified']=reviewed[1]
  tags+='<script type="application/ld+json" data-magazine-schema>'+json.dumps(schema,ensure_ascii=False).replace('</','<\\/')+'</script>'
 elif route=='/':
  schema={'@context':'https://schema.org','@graph':[{'@type':'WebSite','@id':origin+'/#website','name':'Acartechs','alternateName':['acartechs.com'],'url':origin+'/','inLanguage':'tr-TR','description':desc},{'@type':'Organization','@id':origin+'/#organization','name':'Acartechs','alternateName':['acartechs.com'],'url':origin+'/'}]}
  tags+='<script type="application/ld+json" data-magazine-site-schema>'+json.dumps(schema,ensure_ascii=False).replace('</','<\\/')+'</script>'
 s=s.replace('</head>',tags+'</head>');p.write_text(s,'utf-8');urls.append(origin+route)
xml='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+escape(u)+'</loc></url>\n' for u in sorted(set(urls)))+'</urlset>\n'
(PUBLIC/'wp-sitemap.xml').write_text(xml,'utf-8')
(PUBLIC/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><sitemap><loc>https://acartechs.com/wp-sitemap.xml</loc></sitemap><sitemap><loc>https://acartechs.com/sitemap-download.xml</loc></sitemap></sitemapindex>\n','utf-8')
print('Social metadata and canonical sitemap:',len(urls),'pages')
home=(PUBLIC/'index.html').read_text('utf-8');head=home[:home.index('<main')];foot=home[home.index('<footer'):]
head=re.sub(r'<title>.*?</title>','<title>Sayfa bulunamadı · Acartechs</title>',head)
head=re.sub(r'<meta (?:property="og:[^"]+"|name="twitter:[^"]+")[^>]*>|<link rel="canonical"[^>]*>','',head)
head=head.replace('content="index,follow"','content="noindex,follow"').replace(' class="active"','')
(PUBLIC/'404.html').write_text(head+'<main id="main"><div class="wrap"><section class="body-width"><h1>Sayfa bulunamadı</h1><p>Bu adres değişmiş veya kaldırılmış olabilir. Üstteki aramayı kullanabilir ya da haber arşivine göz atabilirsiniz.</p><a class="more-link" href="/">Ana sayfaya dön →</a><a class="more-link" href="/haberler/">Haber arşivini aç →</a></section></div></main>'+foot,'utf-8')
