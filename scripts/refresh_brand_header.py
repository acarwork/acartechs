"""Apply the shared editorial header to magazine pages without changing content."""
from pathlib import Path
from html import escape
import re
from export_live_feed import parse_article

PUBLIC=Path(__file__).resolve().parents[1]/'public'
LABELS={'':'Ana Sayfa','yapay-zeka':'Yapay Zekâ','mobil':'Mobil','bilgisayar':'Bilgisayar','yazilim':'Yazılım','teknoloji':'Teknoloji','oyun':'Oyun','sinema-dizi':'Sinema & Dizi','uygulamalar':'Uygulamalar','rehberler':'Rehberler'}
TOOLS={'pdf-birlestirici','pdf-word-excel-donusturucu','format-donusturucu','gorsel-sikistirici','gorselden-metne-ocr','kelime-karakter-sayici'}
items=[x for p in PUBLIC.glob('*/index.html') if (x:=parse_article(p))]
items.sort(key=lambda x:(-x['_sort'],x['id']))

def header(active,category):
 nav=''.join(f'<a href="/{slug+"/" if slug else ""}"'+(' class="active" aria-current="page"' if active==slug else '')+f'>{label}</a>' for slug,label in LABELS.items())
 headlines=[x for x in items if not category or x['category']==category][:2]
 pulse=''.join(f'<a href="{x["url"]}">{escape(x["title"])}</a>' for x in headlines)
 return f'''<div class="utility"><div class="wrap"><span>Teknoloji, yazılım ve dijital kültür</span><span><a href="/hakkimizda/">Hakkımızda</a><a href="/iletisim/">İletişim</a></span></div></div>
<div class="masthead-shell"><header class="masthead wrap"><a class="brand" href="/" aria-label="Acartechs ana sayfa">acar<span>techs.</span><small>TEKNOLOJİYE YAKINDAN BAK.</small></a><label class="header-search"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="10" cy="10" r="6"/><path d="m15 15 6 6"/></svg><input type="search" placeholder="Haber, rehber veya konu ara…" aria-label="Tüm haber ve rehberlerde ara" data-search></label><nav class="header-actions" aria-label="Hızlı erişim"><a href="/rehberler/">Rehberler</a><a class="tools-link" href="/uygulamalar/">Araçlar <span aria-hidden="true">↗</span></a></nav></header></div>
<div class="nav-shell"><nav class="nav wrap" aria-label="Ana kategoriler">{nav}</nav></div>
<section class="news-pulse" aria-label="Gündemden başlıklar"><div class="wrap"><span class="pulse-label">GÜNDEM</span><div class="pulse-links">{pulse}</div><a class="pulse-all" href="/haberler/">Tüm haberler <span aria-hidden="true">→</span></a></div></section>'''

count=0
for p in [*PUBLIC.rglob('index.html'),PUBLIC/'404.html']:
 s=p.read_text('utf-8')
 if '/assets/magazine/site.css' not in s:continue
 main=s.index('<main');prefix=s[:main];rest=s[main:]
 if 'tabindex=' not in rest[:rest.index('>')]:rest=rest.replace('<main','<main tabindex="-1"',1)
 # Everything between the skip link and main is the shared site header.
 skip=re.search(r'<a class="skip".*?</a>',prefix,re.S)
 if not skip:continue
 route='' if p.parent==PUBLIC else p.parent.name
 own=next((x for x in items if x['id']==route),None)
 active=own['category'] if own else 'uygulamalar' if route in TOOLS else route if route in LABELS else None
 category=own['category'] if own else route if route in LABELS and route not in ('uygulamalar','rehberler') else None
 prefix=prefix[:skip.end()]+header(active,category)
 if '/assets/magazine/edition.css' not in prefix:
  prefix=prefix.replace('</head>','<link rel="stylesheet" href="/assets/magazine/edition.css"></head>')
 p.write_text(prefix+rest,'utf-8');count+=1
print('Applied editorial header:',count,'pages')
