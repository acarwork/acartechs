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
 loading='loading="eager" fetchpriority="high"' if 'feature-main' in cls else 'loading="eager"' if cls=='feature' else 'loading="lazy"'
 photo=f'<a class="photo" href="{x["url"]}" aria-hidden="true" tabindex="-1"><img src="{escape(image,quote=True)}" alt="" width="800" height="500" {loading}></a>' if image else ''
 return f'<article class="{cls}{" no-cover" if not image else ""}" data-post data-category="{x["category"]}">'+photo+f'<div>{meta(x)}<{heading}><a href="{x["url"]}">{escape(x["title"])}</a></{heading}>'+ (f'<p>{escape(x["excerpt"])}</p>' if excerpt else '')+'</div></article>'
p=PUBLIC/'index.html';s=p.read_text('utf-8')
featured=[by_id[x] for x in ['samsung-modexus-veri-merkezi-sogutma-satin-alma-2026','google-aralik-2026-spam-guncellemesi-basladi','android-17-aralik-2026-guncellemesi']]
guide_ids={'windows-11-depolama-alani-temizleme-rehberi','chrome-bellek-kullanimi-performans-rehberi','ofis-bilgisayari-alirken-nelere-dikkat-edilmeli'}
briefs=[x for x in items if x['id'] not in guide_ids and x['id'] not in {y['id'] for y in featured}][:3]
front=card(featured[0],'feature feature-main','h2')+'<div class="front-side">'+''.join(card(x,'feature','h2',False) for x in featured[1:])+'</div><aside class="front-right"><h2>Editörün seçtikleri</h2>'+''.join(f'<article class="brief">{meta(x)}<h3><a href="{x["url"]}">{escape(x["title"])}</a></h3></article>' for x in briefs)+'</aside>'
s=re.sub(r'(<div class="front-grid">).*?(</section>)',lambda m:m.group(1)+front+'</div>'+m.group(2),s,count=1,flags=re.S)
s=s.replace('Siteden seçtiklerimiz','Gündem')
lead_ids={x['id'] for x in featured+briefs}|guide_ids
feed_items=[x for x in items if x['id'] not in lead_ids][:10]
s=re.sub(r'<div class="feed">.*?</section>',lambda m:'<div class="feed">'+''.join(card(x) for x in feed_items)+'</div><a class="more-link" href="/haberler/">Tüm haberleri gör →</a></section>',s,count=1,flags=re.S)
labels={'yapay-zeka':'Yapay Zekâ','mobil':'Mobil','bilgisayar':'Bilgisayar','yazilim':'Yazılım','teknoloji':'Teknoloji','oyun':'Oyun','sinema-dizi':'Sinema & Dizi'}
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
s=re.sub(r'<div class="category-grid wrap".*?</main>',lambda m:'<div class="category-grid wrap">'+''.join(sections)+'</div></main>',s,flags=re.S)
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
head=re.sub(r'<title>.*?</title>','<title>Rehberler · Acartechs</title>',head)
head=head.replace('https://acartechs.com/haberler/','https://acartechs.com/rehberler/')
head=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Windows ve Chrome için adım adım kullanım rehberleri.">',head)
body='<main id="main"><section class="wrap category-results"><div class="section-label"><h1>Rehberler</h1></div><div class="feed">'+''.join(card(x) for x in guides)+'</div></section></main>'
(PUBLIC/'rehberler/index.html').write_text(head+body+foot,'utf-8')
print('Refreshed homepage and archive:',len(items),'articles')
