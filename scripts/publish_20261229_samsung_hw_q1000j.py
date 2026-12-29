"""Publish a source-led Acartechs story on Samsung's 2027 soundbar lineup."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re
import requests

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2026-12-29T18:00:00+03:00"
DAY = "29 Aralık 2026"
SLUG = "samsung-hw-q1000j-2027-soundbar-13-2-4-kanal"
IMAGE = "/assets/magazine/samsung-hw-q1000j-official.jpg"
IMAGE_URL = "https://img.global.news.samsung.com/uk/wp-content/uploads/2026/12/22094638/Q1000J_KV_261217_1800px-1000x550.jpg"
SOURCE = "https://news.samsung.com/uk/samsung-unveils-new-soundbar-lineup-ahead-of-ces-2027-led-by-flagship-hw-q1000j"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'
ARTICLE = {
    "category": "teknoloji",
    "label": "Teknoloji",
    "title": "Samsung HW-Q1000J’yi duyurdu: 13.2.4 kanal ve çift subwoofer ne getiriyor?",
    "description": "Samsung’un 2027 soundbar serisinin amiral gemisi HW-Q1000J, alt yönlü kanallar ve iki subwoofer ekliyor. Modüler bağlantının kapsamı, duyurudaki sınırlar ve Türkiye için açıklanmayanlar.",
    "alt": "Samsung’un HW-Q1000J amiral gemisini ve 2027 soundbar serisini gösteren resmî ürün görseli",
    "caption": f'Kaynak: <a href="{SOURCE}" target="_blank" rel="noopener">Samsung Newsroom UK</a>.',
    "body": '''
<p><strong>Samsung, 2027 soundbar serisini CES öncesinde duyurdu. Ailenin amiral gemisi HW-Q1000J, şirketin 13.2.4 kanal olarak tanımladığı yapı, iki subwoofer ve zemine yönelen ek ses kanallarıyla geliyor. Samsung, bu kanalların geleneksel içerikteki ayak sesi ve darbe gibi sesleri ayırıp subwoofer’lardaki tam aralıklı sürücülerden verdiğini söylüyor. Ürünlerin ilk yarı 2027’de piyasaya çıkması planlanıyor; duyuruda Türkiye fiyatı veya Türkiye’ye özel satış tarihi yer almıyor.</strong></p>
<p>Bu, bağımsız dinleme testi değil, üreticinin ürün duyurusu. Dolayısıyla “salonu sinemaya çeviriyor” gibi denenmiş performans hükümleri yerine, açıklanan donanımın ne olduğunu ve sistem kurulumuna hangi sınırları getirdiğini ayırmak daha yararlı. Yeni modelin asıl farkı yalnızca daha büyük bir kanal sayısı değil: Samsung, sahneye aşağı yönlü ses katmanı eklediğini ve uyumlu parçaların soundbar merkezli modüler biçimde bağlanabileceğini belirtiyor.</p>
<h2 id="channels">13.2.4 kanal ifadesi tek başına ne anlatmıyor?</h2>
<p>Samsung HW-Q1000J’yi 13.2.4 olarak adlandırıyor ve iki subwoofer bulunduğunu açıklıyor. Ancak basın duyurusu, bu sayımın kanal kanal ayrıntılı bir yerleşim şemasını veya her kanalı oluşturan fiziksel sürücülerin tam haritasını vermiyor. Bu nedenle etiketi, odada 19 ayrı hoparlör varmış ya da her içerik bu düzende kaydedilmiş gibi okumamak gerekir. Soundbar sistemlerinde üretici kanal düzeni; işleme, sürücü ve subwoofer bileşimini birlikte anlatabilir.</p>
<p>Duyuruda somutlaştırılan yenilik, subwoofer’lardaki 2,6 inç tam aralıklı sürücülerin aşağı yönlü kanallar için kullanılması. Samsung bunların sıradan içerikteki adım ve çarpma seslerini seçip dinleyiciye daha alt bir ses katmanı olarak iletmeyi hedeflediğini söylüyor. Etkinin ne kadar belirgin olacağı; kaynak sesin içeriğine, odanın akustiğine, cihazların yerleşimine ve dinleme konumuna bağlı. Şirket henüz bağımsız test sonucu sunmadı.</p>
<h2 id="subwoofers">İki subwoofer ve bas kontrolü</h2>
<p>Samsung, iki subwoofer’ın her birinde çift 8 inç aktif sürücü bulunduğunu belirtiyor. Şirketin AI Dynamic Bass Control adını verdiği işleme, sürücü titreşiminden kaynaklanan bozulmayı azaltmak üzere önceden eğitilmiş bir makine öğrenmesi algoritması kullanıyor. Bu ifade üreticinin çalışma tanımıdır; haberde bunu ölçülmüş bozulma oranı veya tüm ses seviyelerinde garantili sonuç gibi sunmuyoruz.</p>
<p>İki subwoofer, tek bir kutuya göre odanın farklı noktalarında konumlandırma seçeneği sunabilir; fakat kablosuz bağlantı tek başına her odada eşit bas dağılımı anlamına gelmez. Duvarlar, mobilyalar ve dinleyici koltuğunun yeri düşük frekansların algısını değiştirebilir. Samsung’un duyurusu ürünün teknik bileşenlerini açıklıyor, gerçek evlerde yapılmış bir karşılaştırma testi vermiyor.</p>
<h2 id="modular">Modüler sistem: esnek, ama uyumluluğu kontrol etmek gerekiyor</h2>
<p>Samsung’un ses sistemi soundbar’ı merkeze alıp uyumlu Wi-Fi hoparlör ve subwoofer’ları sonradan eklemeye izin verecek biçimde tasarlanıyor. Şirket bunun yalnızca Samsung televizyonları kullananlarla sınırlı olmadığını söylüyor. Modüler destek HW-Q1000J’nin yanında HW-Q990H, HW-Q930H, HW-QS90H, HW-Q800H ve 2027 lifestyle soundbar’lara da geliyor; Samsung, uyumlu cihazların, özelliklerin ve bulunabilirliğin modele göre değişebileceği uyarısını ekliyor.</p>
<p>Bu yüzden eski bir Samsung hoparlörün veya başka markanın Wi-Fi ses cihazının sistemle otomatik çalışacağı sonucunu çıkarmayın. Satın alma öncesinde tam model kodunu ve bölgenizdeki uyumluluk listesini kontrol etmek gerekir. Duyuru ayrıca HW-QS90H’de SWA-W800 subwoofer bağlantısının yazılım güncellemesiyle sunulmasının planlandığını belirtiyor; bu da her özelliğin ilk günden hazır olmayabileceğini gösteren bir örnek.</p>
<h2 id="lineup">Serinin diğer yenilikleri</h2>
<p>Amiral gemisinin dışındaki değişiklikler de aynı duyuruda yer alıyor. Samsung, HW-B650J modeline Dolby Atmos ekleyeceğini; uyumlu bir Samsung TV ile soundbar hoparlörlerini birlikte kullanmaya yarayan Q-Symphony’yi HW-B450J ve HW-B400J’ye getireceğini belirtiyor. HW-Q1000J, HW-S800J ve HW-S60J’de Spotify Tap ile soundbar üzerindeki düğmeye iki kez basarak Spotify’dan oynatım başlatmak mümkün olacak.</p>
<p>HW-S60J, HW-S61J ve HW-QS90H’nin uyumlu SWA-W800 Wi-Fi subwoofer’a bağlanması da planlanan değişiklikler arasında. One Remote Control+ ise uyumlu Samsung TV kumandasıyla soundbar’ın gücünü, sesini ve bazı ayarlarını yönetmeyi hedefliyor. Bunların kullanılabilirliği model, yazılım ve pazar kapsamına bağlı; bir özelliğin duyurulmuş olması her ülkede hemen sunulduğu anlamına gelmiyor.</p>
<h2 id="availability">CES gösterimi ve Türkiye durumu</h2>
<p>Samsung, HW-Q1000J’yi ve modüler ses sistemini 5–7 Ocak 2027 tarihlerinde Las Vegas’taki The First Look alanında sergilemeyi planlıyor. Şirket ürünlerin çıkışını 2027’nin ilk yarısı için takvimlendiriyor; kesin gün, fiyat ve ülke bazında model listesi açıklamıyor. Duyuru Samsung’un Birleşik Krallık newsroom’unda yayımlandığından burada yer alan özellik ve planları Türkiye’de satış garantisi olarak yorumlamamak gerekiyor.</p>
<p>Ev sineması sistemi araştıranlar için beklenmesi gereken temel bilgiler; Türkiye’ye gelecek tam model kodları, fiyat, kutu içeriği, uyumlu ek hoparlör listesi ve bağımsız dinleme testleri. Şimdilik HW-Q1000J’nin kâğıt üzerindeki farkı, iki subwoofer’a eklenen aşağı yönlü ses katmanı ve genişletilebilir sistem yaklaşımı. Odanın içinde nasıl sonuç vereceğini ise cihazlar satışa çıktığında yapılacak ölçüm ve dinleme testleri gösterecek.</p>
<section class="quick-answer"><strong>Kısa cevap: Samsung’un HW-Q1000J’si iki subwoofer ve zemine yönelen ses kanallarıyla 13.2.4 olarak tanımlanıyor.</strong><p>Modüler bağlantı yalnızca üreticinin uyumlu saydığı modellere bağlı. Samsung çıkışı 2027’nin ilk yarısı için planlıyor; Türkiye fiyatı ve yerel satış takvimi henüz açıklanmadı.</p></section>
''',
}


def make_page(home: str) -> str:
    title, desc = escape(ARTICLE["title"], quote=True), escape(ARTICLE["description"], quote=True)
    url, image_url = f"https://acartechs.com/{SLUG}/", f"https://acartechs.com{IMAGE}"
    head = home[:home.index("<main")]
    for pattern, replacement in [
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
    ]:
        head = re.sub(pattern, replacement, head, count=1, flags=re.S)
    schema = {"@context":"https://schema.org","@type":"Article","headline":ARTICLE["title"],"description":ARTICLE["description"],"mainEntityOfPage":url,"image":image_url,"inLanguage":"tr-TR","author":{"@type":"Organization","name":"Acartechs Editör","url":"https://acartechs.com/yazar/acartechs-editor/"},"publisher":{"@type":"Organization","name":"Acartechs","url":"https://acartechs.com"},"datePublished":STAMP}
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
    head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>'+json.dumps(schema, ensure_ascii=False)+"</script></head>")
    source = f'<li><a href="{SOURCE}" target="_blank" rel="noopener">Samsung Newsroom UK — 2027 soundbar serisi</a></li>'
    anchors = ''.join(f'<a class="side-link" href="#{i}">{label}</a>' for i,label in [("channels","13.2.4 kanal düzeni"),("subwoofers","Çift subwoofer"),("modular","Modüler sistem"),("availability","Çıkış planı")])
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/teknoloji/">Teknoloji</a></nav><article><header class="article-intro"><div class="meta"><a class="category" href="/teknoloji/">Teknoloji</a><time datetime="{STAMP}">{DAY}</time></div><h1>{escape(ARTICLE["title"])}</h1><p>{escape(ARTICLE["description"])}</p><div class="meta">{AUTHOR}<span>6 dk okuma</span><span>Haber · Teknoloji</span></div></header><figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{IMAGE}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{IMAGE}" width="1000" height="550" fetchpriority="high" alt="{escape(ARTICLE["alt"],quote=True)}"></div><figcaption>{ARTICLE["caption"]}</figcaption></figure><div class="article-layout"><div class="article-text">{ARTICLE["body"]}<section class="source-note"><h2>Kaynaklar</h2><ul>{source}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{anchors}</section><section class="side-panel"><h2>Teknoloji</h2><a class="side-link" href="/teknoloji/">Teknoloji haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    return head + body + home[home.index("<footer"):]


def card(*, slide: bool = False, lead: bool = False) -> str:
    cls = "front-slide front-slide-lead" if slide and lead else ("front-slide" if slide else "card")
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ""
    heading = "h2" if slide else "h3"
    loading = 'loading="eager" fetchpriority="high"' if lead else 'loading="lazy"'
    return f'''<article class="{cls}"{role} data-post data-category="teknoloji"><a class="photo" href="/{SLUG}/" aria-hidden="true" tabindex="-1"><img src="{IMAGE}" alt="" width="800" height="500" {loading}></a><div><div class="meta"><a class="category" href="/teknoloji/">Teknoloji</a><time datetime="{STAMP}">{DAY}</time></div><{heading}><a href="/{SLUG}/">{escape(ARTICLE["title"])}</a></{heading}><p>{escape(ARTICLE["description"])}</p></div></article>'''


image_path = PUBLIC / IMAGE.lstrip("/")
image_path.parent.mkdir(parents=True, exist_ok=True)
if not image_path.exists():
    response = requests.get(IMAGE_URL, timeout=30)
    response.raise_for_status()
    if not response.headers.get("content-type", "").lower().startswith("image/"):
        raise RuntimeError("Samsung Newsroom image URL did not return an image")
    image_path.write_bytes(response.content)

home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
target = PUBLIC / SLUG / "index.html"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(make_page(home), "utf-8")
for rel in ("index.html", "haberler/index.html", "teknoloji/index.html"):
    path = PUBLIC / rel
    html = path.read_text("utf-8")
    html = html.replace(card(), "")
    if f'href="/{SLUG}/"' not in html:
        html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1)+card(), html, count=1)
        if count != 1:
            raise RuntimeError(f"No feed insertion point in {rel}")
    path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track:], re.S))
if slides:
    first = slides[0]
    home = home[:track+first.start()] + card(slide=True, lead=True) + home[track+first.end():]
ticker = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker and f'href="/{SLUG}/"' not in ticker.group(2):
    links = re.sub(r' class="is-active"', "", ticker.group(2))
    home = home[:ticker.start(2)] + f'<a href="/{SLUG}/" class="is-active">{escape(ARTICLE["title"])}</a>' + links + home[ticker.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
xml = sitemap_path.read_text("utf-8")
url = f"https://acartechs.com/{SLUG}/"
if url not in xml:
    xml = xml.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(xml, "utf-8")
print(f"Published {url} with an official Samsung Newsroom image.")
