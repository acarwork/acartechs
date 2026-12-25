"""Apply the shared editorial header and normalize magazine article covers."""
from pathlib import Path
from html import escape
import re
from export_live_feed import parse_article

PUBLIC=Path(__file__).resolve().parents[1]/'public'
LABELS={'':'Ana Sayfa','yapay-zeka':'Yapay Zekâ','mobil':'Mobil','bilgisayar':'Bilgisayar','yazilim':'Yazılım','teknoloji':'Teknoloji','oyun':'Oyun','sinema-dizi':'Sinema & Dizi','rehberler':'Rehberler','uygulamalar':'Araçlar','marketpos':'MarketPOS'}
ICONS=["M3 10 12 3l9 7M5 9v12h5v-7h4v7h5V9", "M12 3v18M3 12h18M5 5l14 14M5 19 19 5M8 3h8v18H8z", "M7 2h10v20H7zM10 18h4", "M3 4h18v13H3zM8 21h8M12 17v4", "m8 6-6 6 6 6m8-12 6 6-6 6m-3-14-2 16", "M8 3h8v5h5v8h-5v5H8v-5H3V8h5zM9 9h6v6H9z", "M7 8h10c3 0 5 11 2 11l-4-4H9l-4 4C2 19 4 8 7 8ZM7 10v4m-2-2h4m6-1h.1m3 2h.1", "M3 7h18v14H3zM3 7l3-5h5L8 7m6 0 3-5h4l-3 5", "M4 4h16v16H4zM8 8h8M8 12h8M8 16h5", "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z", "M3 8h18v13H3zM2 8l2-5h16l2 5M8 8v13m8-13v13M2 12h20"]
ACCENTS=['#087dd1','#7953d4','#008b83','#3472c8','#b45a20','#087d9e','#a442a9','#c24563','#b45a20','#277c54','#10b981']
def nav_icon(slug):
 i=list(LABELS).index(slug)
 return f'<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICONS[i]}"/></svg>'
TOOLS={'pdf-birlestirici','pdf-word-excel-donusturucu','format-donusturucu','gorsel-sikistirici','gorselden-metne-ocr','kelime-karakter-sayici'}

def normalize_article_covers(source):
    """Wrap one hero cover per article in an idempotent blurred-fill frame."""
    figure_pattern = re.compile(
        r'(<figure\b[^>]*\bclass=["\'][^"\']*\barticle-visual\b[^"\']*["\'][^>]*>)'
        r'([\s\S]*?)(</figure>)', re.I)
    cover_pattern = re.compile(
        r'<img\b(?=[^>]*\bclass=["\'][^"\']*\barticle-cover\b[^"\']*["\'])[^>]*>', re.I)

    def normalize(match):
        opening, inner, closing = match.groups()
        if 'article-cover-frame' in inner:
            return match.group(0)
        covers = list(cover_pattern.finditer(inner))
        # Multi-image figures are intentional comparison layouts, not single covers.
        if len(covers) != 1:
            return match.group(0)
        cover = covers[0]
        src = re.search(r'\bsrc=["\']([^"\']+)["\']', cover.group(0), re.I)
        if not src:
            return match.group(0)
        image_url = src.group(1)
        decorative = (f'<img class="article-cover-backdrop" src="{image_url}" '
                      'alt="" aria-hidden="true" loading="lazy" decoding="async">')
        clean_opening = re.sub(r'\sstyle=["\'][^"\']*["\']', '', opening, flags=re.I)
        foreground = re.sub(r'\sstyle=["\'][^"\']*["\']', '', cover.group(0), flags=re.I)
        framed = '<div class="article-cover-frame">' + decorative + foreground + '</div>'
        inner = inner[:cover.start()] + framed + inner[cover.end():]
        return clean_opening + inner + closing

    return figure_pattern.sub(normalize, source)

items=[x for p in PUBLIC.glob('*/index.html') if (x:=parse_article(p))]
items.sort(key=lambda x:(-x['_sort'],x['id']))

def header(active,category):
 nav=''.join(f'<a href="/{slug+"/" if slug else ""}"'+(' class="active" aria-current="page"' if active==slug else '')+f' style="--category-color:{ACCENTS[list(LABELS).index(slug)]}">{nav_icon(slug)}<span>{label}</span></a>' for slug,label in LABELS.items())
 headlines=items[:6]
 pulse=''.join(f'<a href="{x["url"]}"'+(' class="is-active"' if i==0 else '')+'>'+escape(x["title"])+'</a>' for i,x in enumerate(headlines))
 pulse_section=f'<section class="news-pulse" aria-label="Son haberlerden başlıklar"><div class="wrap"><span class="pulse-label">SON HABERLER</span><div class="pulse-links" data-news-ticker aria-live="off">{pulse}</div></div></section>' if headlines else ''
 return f'''<div class="utility"><div class="wrap"><span>Teknoloji, yazılım ve dijital kültür</span><span><a href="/hakkimizda/">Hakkımızda</a><a href="/iletisim/">İletişim</a></span></div></div>
<div class="masthead-shell"><header class="masthead wrap"><a class="brand" href="/" aria-label="Acartechs ana sayfa">acar<span>techs.</span><small>TEKNOLOJİYE YAKINDAN BAK.</small></a><label class="header-search"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="10" cy="10" r="6"/><path d="m15 15 6 6"/></svg><input type="search" placeholder="Haber, konu veya araç ara…" aria-label="Haber, konu ve araçlarda ara" data-search></label></header></div>
<div class="nav-shell"><nav class="nav wrap" aria-label="Ana kategoriler">{nav}</nav></div>
{pulse_section}'''

count=0
for p in [*PUBLIC.rglob('index.html'),PUBLIC/'404.html']:
 s=p.read_text('utf-8')
 if '/assets/magazine/site.css' not in s:continue
 s=normalize_article_covers(s)
 main=s.index('<main');prefix=s[:main];rest=s[main:]
 if 'tabindex=' not in rest[:rest.index('>')]:rest=rest.replace('<main','<main tabindex="-1"',1)
 # Everything between the skip link and main is the shared site header.
 skip=re.search(r'<a class="skip".*?</a>',prefix,re.S)
 if not skip:continue
 route='' if p.parent==PUBLIC else p.parent.name
 if route=='marketpos':
  continue
 own=next((x for x in items if x['id']==route),None)
 active=own['category'] if own else 'uygulamalar' if route in TOOLS else route if route in LABELS else None
 category=own['category'] if own else route if route in LABELS and route not in ('uygulamalar','marketpos') else None
 shared=header(active,category)
 if route in {"kunye","yayin-ilkeleri","hakkimizda","iletisim","gizlilik-politikasi","cerez-politikasi","kullanim-sartlari"}:
  shared=re.sub(r'<section class="news-pulse".*?</section>',"",shared,flags=re.S)
 prefix=prefix[:skip.end()]+shared
 if '/assets/magazine/edition.css' not in prefix:
  prefix=prefix.replace('</head>','<link rel="stylesheet" href="/assets/magazine/edition.css"></head>')
 months=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık']
 def readable_date(m):
  year,month,day=map(int,m.group(2)[:10].split('-'))
  return m.group(1)+f'{day} {months[month-1]} {year}</time>'
 rest=re.sub(r'(<time\b[^>]*datetime="(\d{4}-\d{2}-\d{2}(?:T[^"]*)?)"[^>]*>).*?</time>',readable_date,rest)
 p.write_text(prefix+rest,'utf-8');count+=1
print('Applied editorial header:',count,'pages')
