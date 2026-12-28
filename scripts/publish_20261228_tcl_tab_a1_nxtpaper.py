"""Publish a sourced TCL TAB A1 NXTPAPER launch story for Dec. 28, 2026."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2026-12-28T20:10:00+03:00"
DAY = "28 Aralık 2026"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLE = {
    "slug": "tcl-tab-a1-nxtpaper-guney-korede-satisa-cikiyor",
    "category": "mobil",
    "label": "Mobil",
    "title": "TCL TAB A1 NXTPAPER Güney Kore’de satışa çıkıyor: 11 inç ekran ve ayrı satılan kalem",
    "description": "TCL’in 11 inç NXTPAPER tableti 31 Aralık’ta Güney Kore’de satışa çıkacak. 90 Hz ekran ve 426 gramlık gövde okuma ile taşınabilirliği öne çıkarırken T-Pen 2 ayrı satılıyor.",
    "image": "/assets/magazine/tcl-tab-a1-nxtpaper-official.jpg",
    "width": 3840,
    "height": 1613,
    "alt": "TCL TAB A1 NXTPAPER tabletin ekranını ve arka yüzünü gösteren TCL ürün görseli",
    "caption": 'Ürün görseli: <a href="https://www.tcl.com/global/en/tablets/tcl-tab-a1-nxtpaper" target="_blank" rel="noopener">TCL</a>.',
    "aside": [("Güney Kore’de çıkış tarihi", "#availability"), ("Ekran ve teknik özellikler", "#specs"), ("Okuma tableti olarak ne sunuyor?", "#reading"), ("Kalem ve aksesuarlar", "#accessories"), ("Türkiye’de satış", "#turkey")],
    "sources": [
        ("TCL — TAB A1 NXTPAPER ürün bilgileri", "https://www.tcl.com/global/en/tablets/tcl-tab-a1-nxtpaper"),
        ("TCL — TAB A1 NXTPAPER kullanım kılavuzu ve teknik özellikler", "https://static-obg.tcl.com/content/dam/brandsite/tct-documents/tablets/user-manual/tcl-tab-a1-nxtpaper/Athena%2011%20WIFI_9425X5_UM_EN_20260818.pdf"),
        ("BizWorld — Güney Kore ön sipariş ve lansman bilgileri", "https://www.bizwnews.com/news/articleView.html?idxno=156525"),
        ("S List — TCL TAB A1 NXTPAPER ön sipariş ayrıntıları", "https://www.slist.kr/news/articleView.html?idxno=792215"),
    ],
    "body": '''
<p><strong>TCL TAB A1 NXTPAPER, Güney Kore’de 31 Aralık’ta satışa çıkacak. Üreticinin 11 inçlik tableti 90 Hz NXTPAPER ekran ve 426 gramlık gövdeyle okuma, ders çalışma ve günlük medya kullanımını hedefliyor. T-Pen 2 kalem ise ayrı satılıyor; ürünün Türkiye için satış tarihi açıklanmış değil.</strong></p>
<p>Bu modelin ayrımı, daha büyük ekrana veya üst seviye işlemciye yönelmek yerine tableti daha kolay taşımaya ve uzun metin okumaya odaklanması. TCL; NXTPAPER’ı parlama ve mavi ışık yönetimi sunan, kâğıt hissini taklit eden ekran yaklaşımı olarak tanıtıyor. Bu anlatım üreticinin ürün iddiası; bağımsız ölçüm veya kullanıcı denemesi olmadan “gözü yormaz” gibi kesin bir sağlık sonucu çıkarmak doğru değil.</p>
<h2 id="availability">Güney Kore’de satış takvimi ve fiyat</h2>
<p>Güney Kore basınındaki lansman bilgilerine göre ön sipariş 30 Aralık’a kadar Coupang üzerinden sürüyor; resmi satışın 31 Aralık’ta başlaması planlanıyor. Haberlere göre liste fiyatı 329.000 won. Ön sipariş döneminde ilk 100 ürün için yaklaşık yüzde 10 indirim duyuruldu; indirimli tutar ve stok şartları satıcı ekranında değişebileceğinden sipariş anında kontrol edilmeli.</p>
<p>Bu takvim ve fiyat Güney Kore pazarına ait. TCL’in incelenen kaynaklarında Türkiye’ye özel satış tarihi veya fiyatı yer almıyor. Won üzerinden yapılacak basit kur çevirisi Türkiye fiyatı anlamına gelmez; vergi, dağıtım, garanti ve yerel kampanyalar ayrı belirlenir.</p>
<h2 id="specs">11 inç ekran ve günlük donanım</h2>
<p>TCL’in ürün sayfası 11 inç, 2112 × 1320 çözünürlüklü ve 90 Hz’e kadar yenilenen ekranı listeliyor. Kullanım kılavuzunda MediaTek Helio G100 işlemci, 6 GB fiziksel RAM, 128 GB depolama ve 8.000 mAh pil bilgileri bulunuyor. MicroSD yuvası destekleniyor; TCL’in ürün sayfası kart kapasitesini 2 TB’a kadar veriyor. Şirketin teknik dökümanları donanım özelliklerini gösterir, tek başına hız veya pil ömrü testi değildir.</p>
<p>Gövde ölçüleri 251,28 × 163,2 × 6,2 mm, ağırlığı 426 gram olarak kullanım kılavuzunda yer alıyor. Bu değerler cihazı çantada taşıma ve elde okuma bakımından anlamlı; ancak ekran boyutu nedeniyle uzun süre tek elle tutmak herkese uygun olmayabilir. Ön kamera 5 MP, arka kamera 8 MP olarak listelenmiş. Görüntülü görüşme ve belge kaydı için temel donanım bilgisi sunuyor; fotoğraf kalitesine ilişkin bağımsız test bulunmadan daha ileri bir yargı kurmuyoruz.</p>
<h2 id="reading">Kâğıt benzeri mod, e-kitap okuyucu olduğu anlamına gelmiyor</h2>
<p>NXTPAPER ekran üç görünüm modu sunuyor: standart renkli görünüm, Color Paper ve Ink Paper. TCL, bu seçeneklerin parlama ve renk sunumunu farklı kullanım biçimlerine göre ayarladığını söylüyor. “Ink Paper” adı ürünü E-Ink e-kitap okuyucuyla aynı teknolojiye sahip yapmaz; burada hâlâ uygulama, video ve renkli içerik çalıştıran bir Android tablet var. Parlaklık, yansıma ve göz konforu gerçek ortamda ekranı deneyerek değerlendirilmesi gereken başlıklar.</p>
<p>Bu nedenle cihazı yalnızca “kâğıt ekranlı” ifadesiyle seçmek yerine, okunacak uygulamaların Android’de bulunup bulunmadığına, ekran modlarının kişisel tercihe uyup uymadığına ve 11 inç boyutun günlük taşıma alışkanlığına uygunluğuna bakmak gerekir. TCL’in küresel ürün sayfası ülkeye göre ürün özelliklerinin ve paket içeriğinin değişebileceği uyarısını da veriyor.</p>
<h2 id="accessories">T-Pen 2 kutudan çıkmıyor</h2>
<p>TCL’in küresel ürün bilgisi T-Pen 2 için 4.096 basınç seviyesi ve değiştirilebilir yumuşak/sert uçları belirtiyor; aksesuar sayfası kalemin ayrıca satılabileceği uyarısını yapıyor. Güney Kore haberlerinde de kalemin ayrı ürün olduğu aktarılıyor. Bu nedenle cihazın liste fiyatını kalemle birlikte gelen paket gibi okumamak gerekir. Ön sipariş veya satıcı paketinde kalem dahil mi diye kutu içeriğini ayrıca kontrol edin.</p>
<p>Aynı serideki 12,2 inç TAB A1 Plus NXTPAPER ile adlar birbirine yakın. Plus modeli daha büyük ekranlı ve farklı donanım sınıfında; bu haberdeki 11 inç TAB A1 NXTPAPER’ın Helio G100, 6 GB RAM ve 8.000 mAh pil değerleri Plus modelin özellikleriyle karıştırılmamalı.</p>
<h2 id="turkey">Türkiye’de satış açıklaması yok</h2>
<p>Şu an doğrulanabilen lansman bilgisi Güney Kore’ye ait. TCL’in Türkiye sayfasında bu model için yerel fiyat veya çıkış tarihi bulunmadığından Türkiye’ye gelişini kesinleştiren bir ifade kullanmıyoruz. Türkiye’de satışa sunulursa ürün adı, garanti sağlayıcısı, aksesuar paketi ve güncelleme koşulları yerel satıcı veya TCL Türkiye açıklamasıyla ayrıca doğrulanmalı.</p>
<section class="quick-answer"><strong>Kısa cevap: TCL TAB A1 NXTPAPER, 11 inç 90 Hz ekranlı ve 426 gram ağırlığında bir Android tablet olarak Güney Kore’de 31 Aralık’ta satışa çıkacak.</strong><p>TCL’in teknik belgeleri 6 GB RAM, 128 GB depolama ve 8.000 mAh pil gösteriyor. T-Pen 2 ayrı satılıyor; Türkiye fiyatı ve çıkış tarihi açıklanmadı.</p></section>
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
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/{a['category']}/">{escape(a['label'])}</a></nav><article><header class="article-intro"><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{STAMP}">{DAY}</time></div><h1>{escape(a['title'])}</h1><p>{escape(a['description'])}</p><div class="meta">{AUTHOR}<span>6 dk okuma</span><span>Haber · {escape(a['label'])}</span></div></header><figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{a['image']}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{a['image']}" width="{a['width']}" height="{a['height']}" fetchpriority="high" alt="{escape(a['alt'], quote=True)}"></div><figcaption>{a['caption']}</figcaption></figure><div class="article-layout"><div class="article-text">{a['body']}<section class="source-note"><h2>Kaynaklar</h2><ul>{sources}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{anchors}</section><section class="side-panel"><h2>{escape(a['label'])}</h2><a class="side-link" href="/{a['category']}/">{escape(a['label'])} haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    return head + body + home[home.index("<footer"):]


def card(a: dict, *, slide: bool = False, lead: bool = False) -> str:
    cls = "front-slide front-slide-lead" if slide and lead else ("front-slide" if slide else "card")
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ""
    tag, loading = ("h2", 'loading="eager" fetchpriority="high"') if lead else ("h2" if slide else "h3", 'loading="lazy"')
    return f'''<article class="{cls}"{role} data-post data-category="{a['category']}"><a class="photo" href="/{a['slug']}/" aria-hidden="true" tabindex="-1"><img src="{a['image']}" alt="" width="800" height="500" {loading}></a><div><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{STAMP}">{DAY}</time></div><{tag}><a href="/{a['slug']}/">{escape(a['title'])}</a></{tag}><p>{escape(a['description'])}</p></div></article>'''


home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
target = PUBLIC / ARTICLE["slug"] / "index.html"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(make_page(ARTICLE, home), "utf-8")

for rel in ("index.html", "haberler/index.html", "mobil/index.html"):
    path = PUBLIC / rel
    html = path.read_text("utf-8")
    if f'href="/{ARTICLE["slug"]}/"' not in html:
        html, count = re.subn(r'(<div class="feed">)', lambda match: match.group(1) + card(ARTICLE), html, count=1)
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
print("Published the TCL tablet story to article, homepage, Mobile and news listings, ticker and sitemap.")
