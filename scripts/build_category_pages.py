"""Rebuild category lists from published articles, preserving their own content."""
from pathlib import Path
from html import escape
import re
from export_live_feed import parse_article
PUBLIC=Path(__file__).resolve().parents[1]/'public'
LABELS={'yapay-zeka':'Yapay Zekâ','mobil':'Mobil','bilgisayar':'Bilgisayar','yazilim':'Yazılım','teknoloji':'Teknoloji','oyun':'Oyun','sinema-dizi':'Sinema & Dizi','rehberler':'Rehberler'}
home=(PUBLIC/'index.html').read_text('utf-8');head=home[:home.index('<main')];footer=home[home.index('<footer'):]
items=[x for p in PUBLIC.glob('*/index.html') if (x:=parse_article(p))]
items.sort(key=lambda x:(-x['_sort'],x['id']))
def card(x,i):
 image=x['image']
 meta=f'<div class="meta"><a class="category" href="/{x["category"]}/">{escape(x["categoryLabel"])}</a><time datetime="{x["date"]}">{x["date"]}</time></div>' if x['date'] else ''
 cls='feature feature-main' if i==0 else 'feature' if i<3 else 'card'
 loading='loading="eager" fetchpriority="high"' if i==0 else 'loading="eager"' if i<3 else 'loading="lazy"'
 photo=f'<a class="photo" href="{x["url"]}" aria-hidden="true" tabindex="-1"><img src="{escape(image,quote=True)}" alt="" width="800" height="500" {loading}></a>' if image else ''
 return f'<article class="{cls}{" no-cover" if not image else ""}" data-post data-category="{x["category"]}">'+photo+f'<div>{meta}<h3><a href="{x["url"]}">{escape(x["title"])}</a></h3><p>{escape(x["excerpt"])}</p></div></article>'
for category,label in LABELS.items():
 group=[x for x in items if x['category']==category]
 h=re.sub(r'<title>.*?</title>',f'<title>{escape(label)} · Acartechs</title>',head)
 h=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{escape(label)} haberleri, gelişmeler ve kullanım rehberleri.">',h)
 h=re.sub(r'<link rel="canonical"[^>]+>',f'<link rel="canonical" href="https://acartechs.com/{category}/">',h)
 h=h.replace(' class="active"','').replace(f'href="/{category}/"',f'href="/{category}/" class="active"')
 top=''.join(card(x,i) for i,x in enumerate(group[:3]));rest=''.join(card(x,i+3) for i,x in enumerate(group[3:]))
 body=f'<main id="main"><h1 class="sr-only">{escape(label)}</h1><section class="front wrap"><div class="section-label"><h2>{escape(label)}</h2><a href="/haberler/">Tüm haberler →</a></div><div class="front-grid">{top}</div></section>{f'<section class="wrap category-results"><div class="section-label"><h2>Diğer içerikler</h2></div><div class="feed">{rest}</div></section>' if rest else ''}</main>'
 (PUBLIC/category/'index.html').write_text(h+body+footer,'utf-8')
 print(category,len(group))
