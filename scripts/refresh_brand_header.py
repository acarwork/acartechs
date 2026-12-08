"""Apply the shared editorial header to magazine pages without changing content."""
from pathlib import Path
from html import escape
import re
from datetime import datetime, timezone, timedelta
from export_live_feed import parse_article

PUBLIC=Path(__file__).resolve().parents[1]/'public'
LABELS={'':'Ana Sayfa','yapay-zeka':'Yapay Zekâ','mobil':'Mobil','bilgisayar':'Bilgisayar','yazilim':'Yazılım','teknoloji':'Teknoloji','oyun':'Oyun','sinema-dizi':'Sinema & Dizi','uygulamalar':'Araçlar','rehberler':'Rehberler'}
ICONS=["M3 10 12 3l9 7M5 9v12h5v-7h4v7h5V9", "M12 3v18M3 12h18M5 5l14 14M5 19 19 5M8 3h8v18H8z", "M7 2h10v20H7zM10 18h4", "M3 4h18v13H3zM8 21h8M12 17v4", "m8 6-6 6 6 6m8-12 6 6-6 6m-3-14-2 16", "M8 3h8v5h5v8h-5v5H8v-5H3V8h5zM9 9h6v6H9z", "M7 8h10c3 0 5 11 2 11l-4-4H9l-4 4C2 19 4 8 7 8ZM7 10v4m-2-2h4m6-1h.1m3 2h.1", "M3 7h18v14H3zM3 7l3-5h5L8 7m6 0 3-5h4l-3 5", "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z", "M12 5C8 2 4 3 2 4v16c3-2 7-2 10 0 3-2 7-2 10 0V4c-3-1-7-2-10 1Zm0 0v15"]
ACCENTS=['#087dd1','#7953d4','#008b83','#3472c8','#b45a20','#087d9e','#a442a9','#c24563','#277c54','#906626']
def nav_icon(slug):
 i=list(LABELS).index(slug)
 return f'<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICONS[i]}"/></svg>'
TOOLS={'pdf-birlestirici','pdf-word-excel-donusturucu','format-donusturucu','gorsel-sikistirici','gorselden-metne-ocr','kelime-karakter-sayici'}
items=[x for p in PUBLIC.glob('*/index.html') if (x:=parse_article(p))]
items.sort(key=lambda x:(-x['_sort'],x['id']))

def header(active,category):
 nav=''.join(f'<a href="/{slug+"/" if slug else ""}"'+(' class="active" aria-current="page"' if active==slug else '')+f' style="--category-color:{ACCENTS[list(LABELS).index(slug)]}">{nav_icon(slug)}<span>{label}</span></a>' for slug,label in LABELS.items())
 # A category archive must not promote months-old articles as current news.
 cutoff=(datetime.now(timezone.utc)-timedelta(days=3)).date().isoformat()
 headlines=[x for x in items if cutoff<=x.get('date','')<=datetime.now(timezone.utc).date().isoformat()][:2]
 pulse=''.join(f'<a href="{x["url"]}">{escape(x["title"])}</a>' for x in headlines)
 pulse_section=f'<section class="news-pulse" aria-label="Gündemden başlıklar"><div class="wrap"><span class="pulse-label">GÜNDEM</span><div class="pulse-links">{pulse}</div><a class="pulse-all" href="/haberler/">Tüm haberler <span aria-hidden="true">→</span></a></div></section>' if headlines else ''
 return f'''<div class="utility"><div class="wrap"><span>Teknoloji, yazılım ve dijital kültür</span><span><a href="/hakkimizda/">Hakkımızda</a><a href="/iletisim/">İletişim</a></span></div></div>
<div class="masthead-shell"><header class="masthead wrap"><a class="brand" href="/" aria-label="Acartechs ana sayfa">acar<span>techs.</span><small>TEKNOLOJİYE YAKINDAN BAK.</small></a><label class="header-search"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="10" cy="10" r="6"/><path d="m15 15 6 6"/></svg><input type="search" placeholder="Haber, rehber veya konu ara…" aria-label="Haber, rehber ve araçlarda ara" data-search></label><nav class="header-actions" aria-label="Hızlı erişim"><a href="/haberler/">Haber arşivi</a><a class="tools-link" href="/uygulamalar/">Araçlar</a></nav></header></div>
<div class="nav-shell"><nav class="nav wrap" aria-label="Ana kategoriler">{nav}</nav></div>
{pulse_section}'''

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
 shared=header(active,category)
 if route in {"kunye","yayin-ilkeleri","hakkimizda","iletisim","gizlilik-politikasi","cerez-politikasi","kullanim-sartlari"}:
  shared=re.sub(r'<section class="news-pulse".*?</section>',"",shared,flags=re.S)
 prefix=prefix[:skip.end()]+shared
 if '/assets/magazine/edition.css' not in prefix:
  prefix=prefix.replace('</head>','<link rel="stylesheet" href="/assets/magazine/edition.css"></head>')
 months=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık']
 def readable_date(m):
  year,month,day=map(int,m.group(2).split('-'))
  return m.group(1)+f'{day} {months[month-1]} {year}</time>'
 rest=re.sub(r'(<time\b[^>]*datetime="(\d{4}-\d{2}-\d{2})"[^>]*>).*?</time>',readable_date,rest)
 p.write_text(prefix+rest,'utf-8');count+=1
print('Applied editorial header:',count,'pages')
