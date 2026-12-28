"""Publish a sourced Nothing Phone (4c) launch story for Dec. 28, 2026."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2026-12-28T18:27:00+03:00"
DAY = "28 Aralık 2026"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLE = {
    "slug": "nothing-phone-4c-hindistanda-tanitildi",
    "category": "mobil",
    "label": "Mobil",
    "title": "Nothing Phone (4c) tanıtıldı: 120 Hz LCD, 4 GB RAM ve microSD desteği",
    "description": "Nothing’in Hindistan’da tanıttığı Phone (4c), HD+ LCD ve 4 GB RAM ile daha erişilebilir bir segmente giriyor. 3,5 mm kulaklık girişi ve microSD desteği de sunuyor; Türkiye satışı açıklanmadı.",
    "image": "/assets/magazine/nothing-phone-4c-official.jpg",
    "width": 1080,
    "height": 608,
    "alt": "Nothing Phone (4c) modelinin mavi, beyaz ve siyah renklerde arka kamera modüllerini gösteren resmî ürün görseli",
    "caption": 'Ürün görseli: <a href="https://in.nothing.tech/products/phone-4c?Color=Blue" target="_blank" rel="noopener">Nothing</a>.',
    "aside": [("Hindistan’da ne zaman satışta?", "#sale"), ("Ekran ve donanım", "#hardware"), ("Dikkat çeken tercihleri", "#tradeoffs"), ("Türkiye’de satılacak mı?", "#turkey")],
    "sources": [
        ("Nothing — Phone (4c) teknik özellikleri", "https://in.nothing.tech/products/phone-4c?Color=Blue"),
        ("Nothing India — Phone (4c) satış duyurusu (28 Aralık 2026)", "https://x.com/nothingindia/status/2135998705090298009"),
        ("Digit — Hindistan fiyatı ve satış noktaları", "https://www.digit.in/news/mobile-phones/nothing-phone-4c-with-mediatek-dimensity-6300-chip-launched-in-india-check-price-specs-and-more-details.html"),
    ],
    "body": '''
<p><strong>Nothing, Phone (4c) modelini Hindistan’da tanıttı. Şirketin ürün sayfasında 6,67 inç 120 Hz HD+ LCD, MediaTek Dimensity 6300, 4 GB RAM ve 128 GB depolama yer alıyor. Model; 3,5 mm kulaklık girişi ve microSD kart desteğini korurken Türkiye’de satışa çıkıp çıkmayacağına ilişkin bir açıklama yapılmadı.</strong></p>
<p>Phone (4c), Nothing’in ürün ailesinde daha uygun fiyatlı bir basamak oluşturuyor. Bunun karşılığında kâğıt üzerindeki bazı tercihler farklı: ekran AMOLED değil LCD, çözünürlük 720 × 1600 piksel ve temel bellek seçeneği 4 GB. Öte yandan kablolu kulaklık kullananlar için 3,5 mm giriş ile ikinci SIM yuvası yerine 2 TB’a kadar microSD takabilme olanağı sunuluyor. Bu farklar cihazı “herkes için en iyi telefon” yapmıyor; hangi özelliklerin önemli olduğuna göre değerlendirilmesi gereken bir seçenek hâline getiriyor.</p>
<h2 id="sale">Hindistan’da satış 8 Ocak’ta başlayacak</h2>
<p>Nothing India’nın 28 Aralık tarihli duyurusu satış başlangıcını 8 Ocak 2027 olarak veriyor. Digit’in haberinde tek 4 GB RAM ve 128 GB depolama seçeneği için liste fiyatı 23.999 rupi; belirli banka teklifleriyle 21.999 rupi bilgisi aktarılıyor. Bunlar Hindistan pazarı ve kampanya koşulları için açıklanan rakamlar. Kur çevirisi, vergi ve dağıtım maliyetleri farklı olduğundan bu tutarlar Türkiye’deki olası satış fiyatını göstermez.</p>
<p>Ürün Hindistan mağazasında mavi, siyah ve beyaz renklerle listeleniyor. Satış kanalları için şirketin duyurusunda Flipkart ve çevrim içi/perakende iş ortakları işaret ediliyor. Kampanyalı fiyatın hangi banka kartları ve hangi tarihlerde geçerli olduğu satın alma anında satıcıdan kontrol edilmeli.</p>
<h2 id="hardware">Ekran ve donanımda neler var?</h2>
<p>Nothing’in teknik sayfasına göre 6,67 inç ekran 120 Hz yenileme hızı ve 720 × 1600 çözünürlük sunuyor. 120 Hz, arayüz ve uyumlu içeriklerde ekranın daha sık güncellenmesini ifade eder; tek başına oyunların daha yüksek kare hızında çalışacağını veya ekranın AMOLED kadar kontrast vereceğini kanıtlamaz. Dış mekân parlaklığı üretici tarafından 550 nit, tipik parlaklık 440 nit olarak belirtilmiş.</p>
<p>MediaTek Dimensity 6300 işlemciye 4 GB RAM ve 128 GB depolama eşlik ediyor. Kart yuvası 2 TB’a kadar microSD desteği sunuyor; ancak telefon çift SIM ve microSD kullanımını aynı anda değil, ikinci nano-SIM yuvasını paylaşarak destekliyor. Bu nedenle iki hat ile hafıza kartını birlikte kullanmak isteyenlerin yuva düzenini hesaba katması gerekiyor.</p>
<p>Arka ana kamera 50 MP, ön kamera 8 MP olarak listelenmiş. Ultra geniş kameranın görüş açısı 115 derece; Nothing’in ürün sayfasında bu kamera için çözünürlük belirtilmediği için burada megapiksel değeri vermiyoruz. Pil kapasitesi 5.200 mAh. Üretici teknik sayfasındaki şarj değeri 18 W kablolu ve 7,5 W ters kablolu şarj.</p>
<h2 id="tradeoffs">Daha erişilebilir modelin tercihleri</h2>
<p>Bu modelde pratik görünen iki ayrıntı, yeni telefonlarda giderek daha az rastlanan kulaklık jakı ve hafıza kartı yuvası. Buna karşılık HD+ çözünürlük, 4 GB fiziksel RAM ve 18 W şarj, satın alma kararında yalnızca işlemci adına bakmamak gerektiğini hatırlatıyor. Ekran netliği, aynı anda açık uygulama sayısı, depolama ihtiyacı ve şarj alışkanlığı kişiden kişiye değişeceği için bu özelliklerin günlük kullanımdaki etkisini bağımsız test olmadan kesin performans hükmüne çevirmek doğru olmaz.</p>
<p>Nothing, Android 16 tabanlı Nothing OS 4.1c kullandığını, iki yıl Android güncellemesi ve dört yıl güvenlik yaması sağlayacağını belirtiyor. Şirketin destek süresi, ürün sayfasına göre cihaz nothing.tech’te ilk satışa sunulduğu tarihten itibaren hesaplanıyor. Türkiye’deki garanti ve yazılım desteğinin hangi satıcı tarafından sağlanacağı ise yerel satış duyurusu olmadan net değil.</p>
<p>Teknik bilgilerde bir tutarsızlığa da dikkat: bazı lansman haberleri 33 W şarj desteği yazarken Nothing’ın kendi ürün sayfası 18 W veriyor. Bu haberde üreticinin teknik sayfasındaki 18 W değerini esas aldık; satın alma öncesinde ürünün son teknik dökümünü ve kutu içeriğini kontrol etmekte fayda var.</p>
<h2 id="turkey">Türkiye’de satış bilgisi var mı?</h2>
<p>Nothing’in incelenen duyurusu Hindistan lansmanına ve oradaki satış tarihine odaklanıyor. Şirket Türkiye’de satış, fiyat veya distribütör bilgisi açıklamadı. Bu nedenle Phone (4c)’nin Türkiye’ye geleceğini ya da Hindistan etiketinin burada uygulanacağını söylemek için doğrulanmış dayanak bulunmuyor.</p>
<section class="quick-answer"><strong>Kısa cevap: Nothing Phone (4c), 120 Hz HD+ LCD ve 4 GB RAM’li tek konfigürasyonla Hindistan’da tanıtıldı.</strong><p>Satış 8 Ocak 2027’de başlayacak. Şirketin Türkiye için fiyat veya satış duyurusu yok; teknik sayfadaki şarj değeri 18 W ve bazı haberlerdeki 33 W bilgisiyle çelişiyor.</p></section>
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
if len(slides) < 1:
    raise RuntimeError("No homepage carousel slide found")
first = slides[0]
start, end = track_pos + first.start(), track_pos + first.end()
home = home[:start] + card(ARTICLE, slide=True, lead=True) + home[end:]
strip = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if strip and f'href="/{ARTICLE["slug"]}/"' not in strip.group(2):
    links = strip.group(2)
    links = re.sub(r' class="is-active"', "", links)
    links = f'<a href="/{ARTICLE["slug"]}/" class="is-active">{escape(ARTICLE["title"])}</a>' + links
    home = home[:strip.start(2)] + links + home[strip.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
xml = sitemap_path.read_text("utf-8")
url = f'https://acartechs.com/{ARTICLE["slug"]}/'
if url not in xml:
    xml = xml.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(xml, "utf-8")
print("Published the Nothing Phone (4c) story to its page, homepage, Mobile and news listings, ticker and sitemap.")
