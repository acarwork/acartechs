"""Publish an OPPO Pad 6 regional-specs story for Dec. 28, 2026."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re
import requests

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2026-12-28T22:20:00+03:00"
DAY = "28 Aralık 2026"
IMAGE = "/assets/magazine/oppo-pad-6-opd2620-official.png"
IMAGE_URL = "https://www.oppo.com/content/dam/oppo_com/common/mkt/v2-2/oppo-pad-6-f-series-en/oppo-pad-6/specs/blue.png"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLE = {
    "slug": "oppo-pad-6-kuresel-ozellikler-opd2620-tayland-on-siparis",
    "category": "mobil",
    "label": "Mobil",
    "title": "OPPO Pad 6’nın küresel özellikleri açıklandı: OPD2620 ve Tayland ön sipariş notu",
    "description": "OPPO’nun küresel sayfası Pad 6’yı OPD2620 model koduyla listeliyor. Tayland’daki 99 bahtlık kuponlu ön sipariş ise tabletin satış fiyatı değil.",
    "image": IMAGE,
    "width": 826,
    "height": 720,
    "alt": "OPPO Pad 6 tabletin mavi renkli ürün görseli",
    "caption": 'Ürün görseli: <a href="https://www.oppo.com/en/accessories/oppo-pad-6/specs/" target="_blank" rel="noopener">OPPO küresel ürün sayfası</a>.',
    "aside": [("OPD2620 teknik özellikleri", "#specs"), ("Tayland’daki kupon ne anlama geliyor?", "#thailand"), ("Türkiye için açıklananlar", "#turkey"), ("Satın alırken model kodu", "#model-code")],
    "sources": [
        ("OPPO Global — Pad 6 teknik özellikleri (OPD2620)", "https://www.oppo.com/en/accessories/oppo-pad-6/specs/"),
        ("OPPO Global — Pad 6 ürün sayfası", "https://www.oppo.com/en/accessories/oppo-pad-6/"),
        ("OPPO Thailand — Pad 6 Series ön sipariş kuponu", "https://www.oppo.com/th/product/oppo-pad-6-series-pre-order.P.P1101492"),
    ],
    "body": '''
<p><strong>OPPO’nun küresel ürün sayfası, Pad 6’yı OPD2620 model koduyla ve 12,1 inç 120 Hz LCD ekran, MediaTek Dimensity 7360 Super işlemci ve 10.050 mAh tipik pil kapasitesiyle listeliyor. Tayland mağazasında ayrıca 99 baht karşılığında alınan, belirli Pad 6 varyantlarında indirim sağlayan bir ön sipariş kuponu bulunuyor. Bu tutar tabletin satış fiyatı değil; OPPO’nun incelenen sayfalarında Türkiye fiyatı veya Türkiye çıkış tarihi de açıklanmıyor.</strong></p>
<p>Bu haberin pratik noktası, ürün adına tek başına güvenmemek. OPPO’nun küresel teknik sayfası belirli bir donanımı OPD2620 koduyla tanımlıyor; Tayland mağazası ise aynı seri adı altında 5G ve LTE gibi bölgesel varyantları ayrı kupon koşullarıyla listeliyor. Farklı ülkelerdeki katalog ve kampanya sayfaları aynı ürün ailesini gösterse bile donanım, bağlantı ve paket içeriği her pazarda aynı olmayabilir.</p>
<h2 id="specs">OPD2620 için listelenen teknik özellikler</h2>
<p>OPPO’nun küresel teknik sayfasındaki OPD2620 kaydında 12,1 inç LCD panel, 2800 × 1980 piksel çözünürlük ve 30, 60, 90 ya da 120 Hz yenileme seçenekleri yer alıyor. Üretici 8 GB RAM ve 256 GB depolama, MediaTek Dimensity 7360 Super işlemci ve Arm Mali-G615 MC2 grafik birimi listeliyor. Bunlar OPPO’nun açıkladığı donanım özellikleri; bağımsız performans ölçümü veya oyun testi anlamına gelmiyor.</p>
<p>Pil kapasitesi sayfada 10.050 mAh tipik, 9.800 mAh nominal değer olarak ayrılmış. Şarj bölümünde uyumlu protokollere göre en fazla 33 W desteği belirtiliyor. Tipik ve nominal kapasiteyi tek bir rakam gibi yazmamak önemli: OPPO aynı cihaz için iki ölçüm değerini ayrı veriyor. Gerçek pil süresi; ekran ayarı, bağlantı ve uygulama kullanımına göre değişir, dolayısıyla saat veya gün cinsinden kullanım süresi iddiası eklemiyoruz.</p>
<p>Ürün yaklaşık 266,01 × 192,77 × 6,89 mm ölçülerinde ve yaklaşık 603 gram ağırlığında listelenmiş. Ön ve arka kamera için 8 MP bilgisi veriliyor. Ekran parlaklığı, kamera ve pil süresi gibi başlıklardaki üretici verileri, cihazı bağımsız biçimde test ettiğimiz anlamına gelmez.</p>
<h2 id="thailand">99 bahtlık ön sipariş kuponu tablet fiyatı değil</h2>
<p>OPPO Thailand’ın mağaza sayfasında “Pad 6 Series” ön sipariş ürünü 99 baht olarak gösteriliyor. Aynı sayfa, kuponla OPPO Pad 6 5G’nin 8 GB/256 GB varyantında 2.000 baht, Pad 6 F LTE’nin 6 GB/128 GB varyantında 1.500 baht indirim listeliyor. Sayfada ayrıca farklı varyant ve koşullara ait başka bir kupon satırı da bulunduğundan, tutarları tüm seri için tek tip indirim gibi değerlendirmemek gerekir.</p>
<p>Buradaki 99 baht, mağazada ön sipariş kuponu için ödenen bedel; tabletin liste fiyatı değil. Kuponların kapsamı Tayland mağazasına ve sayfada belirtilen modele bağlı. Türkiye fiyatı, garanti kapsamı, satış tarihi ve bu kampanyanın Türkiye’de geçerli olup olmadığı konusunda bu sayfadan sonuç çıkarılamaz.</p>
<h2 id="model-code">Aynı ürün adını görünce model kodunu da kontrol edin</h2>
<p>OPPO’nun küresel teknik listesi burada OPD2620 kodunu açıkça veriyor. Haberlerde veya mağazalarda yalnızca “Pad 6” adına bakarak farklı ülke sürümlerinin işlemci, ekran ya da bağlantı seçeneklerini birbirine aktarmak yanlış karşılaştırmaya yol açabilir. İnceleme veya satın alma araştırmasında model kodunu, bağlantı türünü ve bellek/depolama seçeneğini ürün sayfasında ayrı ayrı kontrol edin.</p>
<p>Bu nedenle başka bir ülkenin Pad 6 ya da Pad Air6 başlıklı duyurusundaki özellikleri OPD2620’ye otomatik olarak taşımıyoruz. İsim benzerliği tek başına iki cihazın aynı donanım paketi olduğunu kanıtlamaz. OPPO’nun ülkeye özel ürün sayfası ve model kodu, karşılaştırmanın güvenilir başlangıç noktasıdır.</p>
<h2 id="turkey">Türkiye için henüz fiyat ve takvim yok</h2>
<p>OPPO’nun küresel ürün ve teknik özellik sayfaları cihazın donanımını gösteriyor; Türkiye’ye özel fiyat veya çıkış tarihi vermiyor. Tayland kuponunu güncel kurla çevirip Türkiye fiyatı gibi sunmak da doğru olmaz. Türkiye’de satış kararı açıklanırsa yerel garanti, varyant, aksesuar paketi ve fiyat ayrıca doğrulanmalı.</p>
<section class="quick-answer"><strong>Kısa cevap: OPPO’nun küresel teknik sayfasında Pad 6, OPD2620 koduyla listeleniyor.</strong><p>Sayfada 12,1 inç 120 Hz ekran, Dimensity 7360 Super, 8/256 GB ve 10.050 mAh tipik pil kapasitesi belirtiliyor. Tayland’daki 99 bahtlık ürün ise indirim kuponu için ön sipariş; tabletin satış fiyatı değil.</p></section>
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


image_path = PUBLIC / IMAGE.lstrip("/")
image_path.parent.mkdir(parents=True, exist_ok=True)
if not image_path.exists():
    response = requests.get(IMAGE_URL, timeout=30)
    response.raise_for_status()
    if response.headers.get("content-type", "").split(";")[0] != "image/png":
        raise RuntimeError(f"Unexpected image content type: {response.headers.get('content-type')}")
    image_path.write_bytes(response.content)

home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
target = PUBLIC / ARTICLE["slug"] / "index.html"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(make_page(ARTICLE, home), "utf-8")

for rel in ("index.html", "haberler/index.html", "mobil/index.html"):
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
print(f"Published {url} and downloaded the official OPPO product image.")
