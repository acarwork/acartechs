"""Publish the sourced January 2027 PlayStation Plus monthly-games story."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2027-01-01T21:24:00+03:00"
DAY = "1 Ocak 2027"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLE = {
    "slug": "playstation-plus-ocak-2027-oyunlari-ghost-yotei-legends-ayri-deneyim",
    "category": "oyun",
    "label": "Oyun",
    "title": "PS Plus Ocak 2027 oyunları açıklandı: Ghost of Yōtei Legends ana oyun değil",
    "description": "Sony, Ocak 2027 PlayStation Plus seçkisine dört oyun ekliyor. Ghost of Yōtei Legends’ın ana oyundan ayrı olduğu, platformlar ve son tarihlerle birlikte.",
    "image": "/assets/magazine/playstation-plus-january-2027-games.jpg",
    "width": 1200,
    "height": 675,
    "alt": "PlayStation Plus Ocak 2027 oyun seçkisinin tanıtım görseli",
    "caption": 'Görsel: <a href="https://blog.playstation.com/2026/12/30/playstation-plus-monthly-games-for-january-ghost-of-yotei-legends-kena-bridge-of-spirits-party-animals-tails-of-iron-2-whiskers-of-winter/" target="_blank" rel="noopener">PlayStation Blog</a>.',
    "aside": [("Ocak seçkisindeki oyunlar", "#games"), ("Ghost of Yōtei Legends ayrımı", "#yotei"), ("Ne zamana kadar eklenebilir?", "#dates"), ("Türkiye mağazası notu", "#region")],
    "sources": [
        ("PlayStation Blog — January 2027 Monthly Games (30 Aralık 2026)", "https://blog.playstation.com/2026/12/30/playstation-plus-monthly-games-for-january-ghost-of-yotei-legends-kena-bridge-of-spirits-party-animals-tails-of-iron-2-whiskers-of-winter/"),
    ],
    "body": '''
<p><strong>Sony’nin duyurduğu Ocak 2027 PlayStation Plus Aylık Oyunları seçkisinde dört yapım var: Ghost of Yōtei Legends, Kena: Bridge of Spirits, Party Animals ve Tails of Iron 2: Whiskers of Winter. Oyunlar 5 Ocak–1 Şubat arasında PlayStation Plus üyelerinin kütüphaneye eklemesine açılacak; seçkideki her oyunun desteklediği konsol aynı değil.</strong></p>
<p>Bu ayın en kolay karıştırılabilecek başlığı Ghost of Yōtei Legends. Adında Ghost of Yōtei geçse de Sony, Legends’ı ana oyunun tek oyunculu hikâyesine dahil bir sürüm olarak tanıtmıyor: bağımsız, çevrim içi çok oyunculu bir deneyim. Dolayısıyla aylık seçki, Ghost of Yōtei’nin ana oyununu içermiyor.</p>
<h2 id="games">Ocak seçkisinde hangi oyunlar var?</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">Oyun</th><th scope="col">Platform</th><th scope="col">Öne çıkan içerik</th></tr></thead><tbody>
<tr><td>Ghost of Yōtei Legends</td><td>PS5</td><td>Bağımsız çevrim içi çok oyunculu deneyim</td></tr>
<tr><td>Kena: Bridge of Spirits</td><td>PS5, PS4</td><td>Aksiyon-macera</td></tr>
<tr><td>Party Animals</td><td>PS5</td><td>Fizik tabanlı, çok oyunculu parti oyunu</td></tr>
<tr><td>Tails of Iron 2: Whiskers of Winter</td><td>PS5, PS4</td><td>Yan kaydırmalı aksiyon rol yapma oyunu</td></tr>
</tbody></table></div>
<p>Bu platform ayrımı özellikle PS4 kullananlar için önemli: Sony’nin listesinde Kena ve Tails of Iron 2 iki nesilde de yer alıyor; Ghost of Yōtei Legends ile Party Animals ise PS5 olarak belirtilmiş. Mağazada oyunun kendi sayfasındaki sürüm ve bölge bilgisini, kütüphaneye eklemeden önce kontrol edin.</p>
<h2 id="yotei">Ghost of Yōtei Legends, ana oyunun kendisi değil</h2>
<p>Legends, Ghost of Yōtei evreninde geçen ve çevrim içi eşli oynanışa odaklanan ayrı bir mod/deneyim olarak duyuruldu. Ana oyunun tek oyunculu hikâyesini veya tüm içeriğini bu adla bekleyenler için ayrım belirleyici: Sony’nin Ocak aylık oyun duyurusu, ana Ghost of Yōtei oyununu listesine almıyor.</p>
<p>Bu nedenle seçkiyi değerlendirirken yalnızca başlığa değil, hangi oyunun ve hangi sürümün sunulduğuna bakın. Legends’ı kütüphaneye eklemek, ana oyuna sahip olduğunuz anlamına gelmez.</p>
<h2 id="dates">Oyunları hangi tarihe kadar eklemek gerekiyor?</h2>
<p>Sony’ye göre Ocak oyunları 5 Ocak’tan 1 Şubat’a kadar aylık seçkide bulunacak. Üyeler bu aralıkta oyunları hesaplarına ekleyebilir. Aylık oyunlara erişim PlayStation Plus üyeliğine bağlıdır; “ek ücret ödemeden” ifadesi, üyelik gerekmediği anlamına gelmez.</p>
<p>Aralık 2026 seçkisindeki Tony Hawk’s Pro Skater 3+4, Dragon Ball Xenoverse 2 ve Amnesia: The Bunker için son gün 4 Ocak. Bu oyunları almak isteyen üyelerin, Ocak seçkisi başlamadan önce mağazada hesaplarına ekleme işlemini tamamlaması gerekiyor.</p>
<h2 id="region">Türkiye mağazasında son listeyi kontrol edin</h2>
<p>PlayStation, aylık oyun seçkisinin bölgeye göre değişebileceğini belirtiyor. Bu yüzden ABD blogundaki duyuruyu Türkiye mağazasında bire bir aynı katalog garantisi olarak okumamak gerekir. Türkiye hesabınızla PlayStation Store’daki PlayStation Plus bölümünü açıp oyun adlarını ve erişim tarihlerini doğrulayın.</p>
<section class="quick-answer"><strong>Kısa cevap: Ocak 2027 PS Plus seçkisi 5 Ocak’ta başlayıp 1 Şubat’ta sona eriyor ve dört oyundan oluşuyor.</strong><p>Ghost of Yōtei Legends ana Ghost of Yōtei oyunu değil. Kena ile Tails of Iron 2 PS4 ve PS5’te; Party Animals ile Legends PS5’te listeleniyor. Türkiye mağazasında bölgesel listeyi ayrıca kontrol edin.</p></section>
''',
}


def make_page(a: dict, home: str) -> str:
    title, desc = escape(a["title"], quote=True), escape(a["description"], quote=True)
    url, image_url = f'https://acartechs.com/{a["slug"]}/', f'https://acartechs.com{a["image"]}'
    head = home[:home.index("<main")]
    substitutions = [
        (r"<title>.*?</title>", f"<title>{title} · Acartechs</title>"),
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">'),
        (r'<link rel="canonical"[^>]+>', f'<link rel="canonical" href="{url}">'),
        (r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="article">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title} · Acartechs">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">'),
        (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{image_url}">'),
        (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{title} · Acartechs">'),
        (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{desc}">'),
        (r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{image_url}">'),
    ]
    for pattern, replacement in substitutions:
        head = re.sub(pattern, replacement, head, count=1, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["description"], "mainEntityOfPage": url, "image": image_url, "inLanguage": "tr-TR", "author": {"@type": "Organization", "name": "Acartechs Editör", "url": "https://acartechs.com/yazar/acartechs-editor/"}, "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"}, "datePublished": STAMP}
    head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")
    anchors = "".join(f'<a class="side-link" href="{href}">{escape(label)}</a>' for label, href in a["aside"])
    sources = "".join(f'<li><a href="{escape(href, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a></li>' for label, href in a["sources"])
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/{a['category']}/">{escape(a['label'])}</a></nav><article><header class="article-intro"><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{STAMP}">{DAY}</time></div><h1>{escape(a['title'])}</h1><p>{escape(a['description'])}</p><div class="meta">{AUTHOR}<span>5 dk okuma</span><span>Haber · {escape(a['label'])}</span></div></header><figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{a['image']}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{a['image']}" width="{a['width']}" height="{a['height']}" fetchpriority="high" alt="{escape(a['alt'], quote=True)}"></div><figcaption>{a['caption']}</figcaption></figure><div class="article-layout"><div class="article-text">{a['body']}<section class="source-note"><h2>Kaynaklar</h2><ul>{sources}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{anchors}</section><section class="side-panel"><h2>{escape(a['label'])}</h2><a class="side-link" href="/{a['category']}/">{escape(a['label'])} haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    return head + body + home[home.index("<footer"):]


def card(a: dict, *, slide: bool = False, lead: bool = False) -> str:
    cls = "front-slide front-slide-lead" if slide and lead else ("front-slide" if slide else "card")
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ""
    tag, loading = ("h2", 'loading="eager" fetchpriority="high"') if lead else ("h2" if slide else "h3", 'loading="lazy"')
    return f'''<article class="{cls}"{role} data-post data-category="{a['category']}"><a class="photo" href="/{a['slug']}/" aria-hidden="true" tabindex="-1"><img src="{a['image']}" alt="" width="800" height="500" {loading}></a><div><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{STAMP}">{DAY}</time></div><{tag}><a href="/{a['slug']}/">{escape(a['title'])}</a></{tag}><p>{escape(a['description'])}</p></div></article>'''


image_path = PUBLIC / ARTICLE["image"].lstrip("/")
if not image_path.is_file():
    raise FileNotFoundError(image_path)
home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
target = PUBLIC / ARTICLE["slug"] / "index.html"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(make_page(ARTICLE, home), "utf-8")

for rel in ("index.html", "haberler/index.html", "oyun/index.html"):
    path = PUBLIC / rel
    html = path.read_text("utf-8")
    if f'href="/{ARTICLE["slug"]}/"' not in html:
        html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(ARTICLE), html, count=1)
        if count != 1:
            raise RuntimeError(f"No feed insertion point in {rel}")
        path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track_pos = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track_pos:], re.S))
if not slides:
    raise RuntimeError("No homepage carousel slide found")
first = slides[0]
start, end = track_pos + first.start(), track_pos + first.end()
home = home[:start] + card(ARTICLE, slide=True, lead=True) + home[end:]
strip = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if strip and f'href="/{ARTICLE["slug"]}/"' not in strip.group(2):
    links = re.sub(r' class="is-active"', "", strip.group(2))
    links = f'<a href="/{ARTICLE["slug"]}/" class="is-active">{escape(ARTICLE["title"])}</a>' + links
    home = home[:strip.start(2)] + links + home[strip.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
xml = sitemap_path.read_text("utf-8")
url = f'https://acartechs.com/{ARTICLE["slug"]}/'
if url not in xml:
    xml = xml.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(xml, "utf-8")
print(f"Prepared {url}")

