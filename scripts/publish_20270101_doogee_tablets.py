"""Publish the sourced DOOGEE Tab G3 and Tab G4 CES preview."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2027-01-01T21:40:00+03:00"
DAY = "1 Ocak 2027"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLE = {
    "slug": "doogee-tab-g3-g4-ces-2027-7-inc-868-inc-4g",
    "category": "mobil",
    "label": "Mobil",
    "title": "DOOGEE, CES 2027’de 7 ve 8,68 inç Tab G3 ile Tab G4’ü gösterecek",
    "description": "DOOGEE’nin küçük tabletlerinden Tab G3 7 inç, Tab G4 8,68 inç ekran ve şirketin duyurusuna göre bağımsız 4G LTE bağlantısı sunacak. Fiyat ve temel donanım ayrıntıları henüz yok.",
    "image": "/assets/magazine/doogee-tab-g3-g4-ces-2027.jpg",
    "width": 6000,
    "height": 3375,
    "alt": "DOOGEE Tab G3 ve Tab G4 kompakt tabletlerinin resmî tanıtım görseli",
    "caption": 'Görsel: DOOGEE.',
    "aside": [("İki tabletin boyut farkı", "#models"), ("4G LTE ne kazandırabilir?", "#lte"), ("Satın almadan önce bilinmesi gerekenler", "#unknowns")],
    "sources": [
        ("DOOGEE — CES 2027 tablet duyurusu", "https://www.doogee.com/blogs/news/how-big-should-a-small-tablet-be-doogee-brings-the-7-inch-tab-g3-and-8-68-inch-tab-g4-to-ces-2027"),
        ("DOOGEE — CES 2027 ürün ailesi duyurusu", "https://www.doogee.com/blogs/news/ces-2027-is-almost-here-doogee-brings-a-broad-lineup-to-las-vegas-with-new-members-joining-the-wide-family"),
    ],
    "body": '''
<p><strong>DOOGEE, 6–9 Ocak’ta Las Vegas’ta düzenlenecek CES 2027’de iki küçük tabletini gösterecek. Şirketin duyurusuna göre Tab G3 7 inç, Tab G4 ise 8,68 inç ekran taşıyor; her ikisi de telefondan hotspot açmadan kullanılabilecek bağımsız 4G LTE bağlantısı sunacak. Ancak işlemci, bellek, depolama, ekran çözünürlüğü, pil ve satış fiyatı henüz açıklanmadı.</strong></p>
<p>Yeni modellerin boyutları, onları aynı işi yapan iki ürün gibi değil, farklı kullanım senaryolarına dönük seçenekler olarak konumlandırıyor. DOOGEE, Tab G3’ü çocuklarla kitap okuma ve aile etkinlikleri için; daha büyük Tab G4’ü ise yolculukta video ve oyun gibi kullanımlar için tanıtıyor. Bunlar üreticinin tarif ettiği hedefler; bağımsız kullanım testi veya performans sonucu değil.</p>
<h2 id="models">7 inç Tab G3 ile 8,68 inç Tab G4 arasındaki fark</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">Model</th><th scope="col">Açıklanan ekran boyutu</th><th scope="col">DOOGEE’nin tarif ettiği kullanım</th><th scope="col">Bağlantı</th></tr></thead><tbody>
<tr><td>Tab G3</td><td>7 inç</td><td>Çocuklarla okuma ve aile içi öğrenme etkinlikleri</td><td>Bağımsız 4G LTE desteği duyuruldu</td></tr>
<tr><td>Tab G4</td><td>8,68 inç</td><td>Taşınabilir eğlence ve oyun</td><td>Bağımsız 4G LTE desteği duyuruldu</td></tr>
</tbody></table></div>
<p>Bu ölçüler yalnızca ekranın köşegenini anlatıyor; cihazların dış boyutlarını, ağırlığını ya da elde ne kadar rahat tutulacağını tek başına göstermiyor. Üretici Tab G3’te metal gövdeden söz ediyor, fakat iki modelin de ağırlık ve ölçülerini paylaşmıyor. Bu nedenle “çantaya kolay sığar” gibi pratik bir sonuç için fiziksel ölçüleri görmek gerekecek.</p>
<h2 id="lte">Hotspot gerektirmeyen 4G bağlantı ne anlama geliyor?</h2>
<p>DOOGEE, iki tablette de bağımsız 4G LTE bağlantısı bulunduğunu belirtiyor. Uyumlu bir hücresel bağlantı ve etkin veri paketiyle kullanıcı, dışarıdayken internete erişmek için telefonundan ayrıca erişim noktası açmak zorunda kalmayabilir. Bu, özellikle telefonunu pil veya veri paylaşımı için kullanmak istemeyenler açısından işe yarayabilecek bir özellik.</p>
<p>Yine de duyuru, Türkiye’deki operatörlerle uyumlu LTE bantlarını, SIM biçimini, eSIM desteğini veya hangi ülkelerde satış yapılacağını açıklamıyor. Dolayısıyla “Türkiye’deki her hatla çalışır” demek için dayanak yok. Türkiye satışı gündeme gelirse satın almadan önce model numarası, LTE bantları ve operatör uyumluluğunun ayrıca doğrulanması gerekecek.</p>
<h2 id="unknowns">Satın alma kararı için hangi bilgiler eksik?</h2>
<p>Tabletlerde ekran büyüklüğü ve hücresel bağlantı kullanımı anlatılmış olsa da gündelik deneyimi belirleyen başlıca teknik ayrıntılar paylaşılmadı. İşlemci ve RAM, uygulamaların çalışma kapasitesini; depolama alanı, indirilen içerik ve dosyalar için ayrılabilecek yeri etkiler. Ekran çözünürlüğü ve yenileme hızı da görüntü keskinliği ile hareket akıcılığı hakkında fikir verir. Bunlar açıklanmadan Tab G4’ün oyun performansı veya iki modelin video kalitesi hakkında hüküm vermek mümkün değil.</p>
<ul><li><strong>Performans:</strong> İşlemci modeli, RAM ve depolama kapasitesi açıklanmadı.</li><li><strong>Ekran:</strong> Boyut dışında çözünürlük, panel türü ve yenileme hızı paylaşılmadı.</li><li><strong>Günlük kullanım:</strong> Pil kapasitesi, şarj hızı, kamera ve yazılım sürümü bilinmiyor.</li><li><strong>Satış:</strong> Fiyat, çıkış tarihi ve Türkiye’de bulunabilirlik duyurulmadı.</li></ul>
<p>DOOGEE, cihazları CES 2027’de sergileyeceğini ve standında ziyaretçilere deneme olanağı sunacağını söylüyor. Fuar ön gösterimi, ürünlerin aynı gün satışa çıktığı anlamına gelmiyor. Sonraki duyurularda fiyat, teknik tablo ve bölgesel satış planı gelmeden bu modelleri mevcut tabletlerle fiyat-performans açısından karşılaştırmak da erken olur.</p>
<section class="quick-answer"><strong>Kısa cevap: Tab G3 7 inç, Tab G4 8,68 inç ekranlı iki kompakt tablet olarak CES 2027’de gösterilecek.</strong><p>DOOGEE her iki model için bağımsız 4G LTE bağlantısı duyurdu; işlemci, RAM, pil, fiyat ve Türkiye satış bilgisi henüz yok. Açıklanan özellikler üretici beyanıdır; bağımsız inceleme sonucu değildir.</p></section>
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
print(f"Prepared {url}")
