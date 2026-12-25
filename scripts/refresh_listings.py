"""Update the homepage and full archive from current article metadata."""
from pathlib import Path
from html import escape
import re
from export_live_feed import parse_article
PUBLIC=Path(__file__).resolve().parents[1]/'public'
items=[x for p in PUBLIC.glob('*/index.html') if (x:=parse_article(p))];items.sort(key=lambda x:(-x['_sort'],x['id']))
by_id={x['id']:x for x in items}
def meta(x):return f'<div class="meta"><a class="category" href="/{x["category"]}/">{escape(x["categoryLabel"])}</a>'+ (f'<time datetime="{x["date"]}">{x["date"]}</time>' if x['date'] else '<span>Arşiv</span>')+'</div>'
def card(x,cls='card',heading='h3',excerpt=True):
 image=x['image']
 loading='loading="eager" fetchpriority="high"' if 'front-slide-lead' in cls else 'loading="lazy"'
 photo=f'<a class="photo" href="{x["url"]}" aria-hidden="true" tabindex="-1"><img src="{escape(image,quote=True)}" alt="" width="800" height="500" {loading}></a>' if image else ''
 slide=' role="group" data-carousel-slide aria-roledescription="slide"' if 'front-slide' in cls else ''
 return f'<article class="{cls}{" no-cover" if not image else ""}"{slide} data-post data-category="{x["category"]}">'+photo+f'<div>{meta(x)}<{heading}><a href="{x["url"]}">{escape(x["title"])}</a></{heading}>'+ (f'<p>{escape(x["excerpt"])}</p>' if excerpt else '')+'</div></article>'
p=PUBLIC/'index.html';s=p.read_text('utf-8')
featured=items[:8]
guide_ids={'windows-11-depolama-alani-temizleme-rehberi','chrome-bellek-kullanimi-performans-rehberi','ofis-bilgisayari-alirken-nelere-dikkat-edilmeli'}
# Put the newest four items in the first viewport: the lead and next story
# occupy the carousel, while the second and fourth appear in the side rail.
# This keeps fresh stories findable on narrow phone layouts as well as desktop.
side_items=[featured[1],featured[3]]
slide_items=[featured[0],featured[2],*featured[4:8]]
front_cards=''.join(card(x,'front-slide front-slide-lead' if i==0 else 'front-slide','h2') for i,x in enumerate(slide_items))
front_side=''.join(card(x,'front-side-card','h2') for x in side_items)
dots=''.join(f'<button type="button" data-carousel-to="{i}" aria-label="{i+1}. haberi göster"'+(' aria-current="true"' if i==0 else '')+'></button>' for i in range(len(slide_items)))
front='<div class="front-feature-layout"><div class="front-carousel" data-front-carousel><div class="front-carousel-viewport" data-carousel-viewport role="region" aria-roledescription="carousel" aria-label="Öne çıkan haberler"><div class="front-carousel-track" id="latest-news-track" data-carousel-track>'+front_cards+'</div></div><div class="front-carousel-controls" data-carousel-controls hidden><div class="front-carousel-dots" aria-label="Haber slaytları">'+dots+'</div><span data-carousel-status aria-live="off">1 / '+str(len(slide_items))+'</span></div></div><aside class="front-side" aria-label="Son haberler">'+front_side+'</aside></div>'
# Replace the entire feature area on each build. Matching only the first
# carousel div left nested wrappers behind every time this script ran.
s=re.sub(r'(<section class="front wrap"[^>]*>.*?<div class="section-label">.*?</div>).*?</section>',lambda m:m.group(1)+front+'</section>',s,count=1,flags=re.S)
s=s.replace('<h2>Gündem</h2><a href="/haberler/">Tüm içerikler</a>','<h2>Öne çıkanlar</h2>')
s=s.replace('</section><div class="wrap"><div class="content-layout">','</section><div class="wrap home-content-wrap"><div class="content-layout">')
# Keep the news cards in a familiar homepage list without the custom feed/filter/archive panel.
s=re.sub(r'<div class="section-label"><h2>Yayın akışı</h2><a href="/haberler/">Arşivi keşfet</a></div><div class="filters".*?</div><p class="search-info"[^>]*></p>', '<div class="section-label"><h2>Son haberler</h2></div>', s, count=1, flags=re.S)
lead_ids={x['id'] for x in featured}|guide_ids
# Keep the two newest stories at the top of the latest-news list even when
# they also appear in the lead carousel or side rail. Readers who skip the
# rotating feature still get the current headlines in the normal feed.
feed_items=items[:2]+[x for x in items if x['id'] not in lead_ids][:8]
s=re.sub(r'<div class="feed">.*?</section>',lambda m:'<div class="feed">'+''.join(card(x) for x in feed_items)+'</div><a class="more-link" href="/haberler/">Tüm haberleri gör →</a></section>',s,count=1,flags=re.S)
# Rebuild the ticker from article metadata so repeated hand-added links do not
# linger in the static fallback and the newest stories appear first.
ticker_items=items[:9]
ticker_links=''.join(f'<a href="{x["url"]}"'+(' class="is-active"' if i==0 else '')+'>'+escape(x['title'])+'</a>' for i,x in enumerate(ticker_items))
s=re.sub(r'(<div class="pulse-links" data-news-ticker[^>]*>).*?</div>',lambda m:m.group(1)+ticker_links+'</div>',s,count=1,flags=re.S)
labels={'yapay-zeka':'Yapay Zekâ','mobil':'Mobil','bilgisayar':'Bilgisayar','yazilim':'Yazılım','teknoloji':'Teknoloji','oyun':'Oyun','sinema-dizi':'Sinema & Dizi','rehberler':'Rehberler'}
sections=[]
used_ids=lead_ids|{x['id'] for x in feed_items}
for cat,label in labels.items():
 group=[x for x in items if x['category']==cat and x['id'] not in used_ids][:2]
 used_ids.update(x['id'] for x in group)
 minis=''
 for x in group:
  thumb=f'<a href="{x["url"]}" aria-hidden="true" tabindex="-1"><img src="{escape(x["image"],quote=True)}" alt="" width="90" height="67" loading="lazy"></a>' if x['image'] else ''
  minis+=f'<article class="mini-story">{thumb}<div><h3><a href="{x["url"]}">{escape(x["title"])}</a></h3><time datetime="{x["date"]}">{x["date"]}</time></div></article>'
 sections.append(f'<section class="category-section"><h2><a href="/{cat}/">{label}<span>Tümünü gör</span></a></h2>{minis}</section>')
# Keep categories in navigation and their own landing pages. The homepage
# category blocks duplicated older stories below the latest-news feed.
s=re.sub(r'<div class="category-grid wrap">[\s\S]*?</main>', '</main>', s, count=1, flags=re.S)
guides=[by_id[x] for x in ['windows-11-depolama-alani-temizleme-rehberi','chrome-bellek-kullanimi-performans-rehberi']]
guide_cards=''.join(card(x,'guide-card','h3') for x in guides)
s=re.sub(r'<section class="guide-band".*?</section>',lambda m:'<section class="guide-band"><div class="wrap"><div class="section-label"><h2>Rehberler</h2><a href="/rehberler/">Tüm rehberler →</a></div><div class="guide-grid">'+guide_cards+'</div></div></section>',s,flags=re.S)
# Practical guides are already present in the sidebar; avoid a second guide band.
s=re.sub(r'<section class="guide-band".*?</section>','',s,flags=re.S)
s=re.sub(r'<section class="side-panel"><h2>İlgi alanını seç</h2>.*?</section>','',s,flags=re.S)
s=s.replace('Bilgisayar · Haber','Bilgisayar · Rehber')
p.write_text(s,'utf-8')
head=s[:s.index('<main')];foot=s[s.index('<footer'):]
head=re.sub(r'<title>.*?</title>','<title>Haber arşivi · Acartechs</title>',head)
head=re.sub(r'<link rel="canonical"[^>]+>','<link rel="canonical" href="https://acartechs.com/haberler/">',head)
body='<main id="main"><section class="wrap category-results"><div class="section-label"><h1>Haber arşivi</h1></div><div class="feed">'+''.join(card(x) for x in items)+'</div></section></main>'
(PUBLIC/'haberler/index.html').write_text(head+body+foot,'utf-8')
from build_marketpos_page import build_marketpos_page
build_marketpos_page(PUBLIC)
print('Refreshed homepage and archive:',len(items),'articles')
