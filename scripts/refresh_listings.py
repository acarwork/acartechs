"""Update the homepage and full archive from current article metadata."""
from pathlib import Path
from html import escape
import re
from export_live_feed import parse_article
PUBLIC=Path(__file__).resolve().parents[1]/'public'
items=[x for p in PUBLIC.glob('*/index.html') if (x:=parse_article(p))];items.sort(key=lambda x:x['_sort'],reverse=True)
by_id={x['id']:x for x in items}
def meta(x):return f'<div class="meta"><a class="category" href="/{x["category"]}/">{escape(x["categoryLabel"])}</a>'+ (f'<time datetime="{x["date"]}">{x["date"]}</time>' if x['date'] else '<span>Arşiv</span>')+'</div>'
def card(x,cls='card',heading='h3',excerpt=True):
 image=x['image'] or '/assets/magazine/'+x['category']+'.svg'
 return f'<article class="{cls}" data-post data-category="{x["category"]}"><a class="photo" href="{x["url"]}" aria-hidden="true" tabindex="-1"><img src="{escape(image,quote=True)}" alt="" width="800" height="500" loading="lazy"></a><div>{meta(x)}<{heading}><a href="{x["url"]}">{escape(x["title"])}</a></{heading}>'+ (f'<p>{escape(x["excerpt"])}</p>' if excerpt else '')+'</div></article>'
p=PUBLIC/'index.html';s=p.read_text('utf-8')
featured=[by_id[x] for x in ['android-17-aralik-2026-guncellemesi','github-copilot-vs-code-kasim-2026-yenilikleri','xbox-game-pass-aralik-2026-takvimi']]
briefs=[by_id[x] for x in ['windows-11-depolama-alani-temizleme-rehberi','chrome-bellek-kullanimi-performans-rehberi','openai-bilim-icin-yapay-zeka-hamlesini-buyuttu-2-bin-arastirmaciya-codex-destegi']]
front=card(featured[0],'feature feature-main','h2')+'<div class="front-side">'+''.join(card(x,'feature','h2',False) for x in featured[1:])+'</div><aside class="front-right"><h2>Editörün seçtikleri</h2>'+''.join(f'<article class="brief">{meta(x)}<h3><a href="{x["url"]}">{escape(x["title"])}</a></h3></article>' for x in briefs)+'</aside>'
s=re.sub(r'(<div class="front-grid">).*?(</section>)',lambda m:m.group(1)+front+'</div>'+m.group(2),s,count=1,flags=re.S)
s=s.replace('Siteden seçtiklerimiz','Gündem')
s=re.sub(r'<div class="feed">.*?</section>',lambda m:'<div class="feed">'+''.join(card(x) for x in items[:10])+'</div><a class="more-link" href="/haberler/">Tüm haberleri gör →</a></section>',s,count=1,flags=re.S)
p.write_text(s,'utf-8')
head=s[:s.index('<main')];foot=s[s.index('<footer'):]
head=re.sub(r'<title>.*?</title>','<title>Haber arşivi · Acartechs</title>',head)
head=re.sub(r'<link rel="canonical"[^>]+>','<link rel="canonical" href="https://acartechs.com/haberler/">',head)
body='<main id="main"><section class="wrap category-results"><div class="section-label"><h1>Haber arşivi</h1></div><div class="feed">'+''.join(card(x) for x in items)+'</div></section></main>'
(PUBLIC/'haberler/index.html').write_text(head+body+foot,'utf-8')
print('Refreshed homepage and archive:',len(items),'articles')
