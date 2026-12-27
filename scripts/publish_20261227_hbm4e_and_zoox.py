"""Publish two researched, sourced December 27 technology stories."""
from __future__ import annotations
from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2026-12-27T20:57:14+03:00"
DAY = "27 Aralık 2026"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "sk-hynix-hbm4e-seri-uretime-basladi-32-gb", "category": "yapay-zeka", "label": "Yapay Zekâ",
        "title": "SK hynix, 32 GB HBM4E belleğin seri üretimine başladı",
        "description": "Şirket, sekiz katmanlı HBM4E’nin erken seri üretimini duyurdu. 16 Gbps üzeri hız ve yüzde 20’yi aşan güç verimliliği SK hynix’in kendi karşılaştırması; müşteri yeterlilik testleri sürüyor.",
        "image": "/assets/magazine/sk-hynix-hbm4e-newsroom.png", "width": 1600, "height": 900,
        "alt": "SK hynix’in HBM4E bellek duyurusunda yayımladığı ürün görseli",
        "caption": 'Görsel: <a href="https://news.skhynix.com/en/mass-production-hbm4e/" target="_blank" rel="noopener">SK hynix Newsroom</a>. Teknik değerler şirketin duyurusunda aktarıldığı şekliyle verilmiştir.',
        "aside": [("HBM ne işe yarıyor?", "#hbm"), ("8 katman ve 32 GB", "#capacity"), ("Şirketin performans iddiaları", "#claims"), ("Üretim duyurusu neyi kanıtlamıyor?", "#limits")],
        "sources": [("SK hynix Newsroom — HBM4E seri üretim duyurusu (27 Aralık 2026)", "https://news.skhynix.com/en/mass-production-hbm4e/")],
        "body": '''
<p><strong>SK hynix, 27 Aralık’ta sekiz katmanlı ve paket başına 32 GB kapasite sunan HBM4E belleğin erken seri üretimine başladığını açıkladı. Şirket, pin başına 16 Gbps’yi aşan veri hızı ve önceki HBM4’e göre yüzde 20’den fazla güç verimliliği bildiriyor; bunlar üreticinin kendi duyurusundaki değerler. Açıklamada küresel müşteriler için yeterlilik çalışmalarının sürdüğü belirtiliyor.</strong></p>
<p>Bu haber, yeni belleğin son kullanıcı ekran kartlarında veya belirli bir yapay zekâ hızlandırıcısında satışa çıktığı anlamına gelmiyor. HBM, veri merkezlerindeki hızlandırıcıların yanında kullanılan yüksek bant genişlikli bellek ailesi. Bir üründe seri üretim başlangıcı, tedarik zincirinde önemli bir aşama olsa da müşterinin sisteminde doğrulama, ürün tasarımı ve teslim takvimi ayrı basamaklar.</p>
<h2 id="hbm">HBM neden yapay zekâ sistemlerinde önemli?</h2>
<p>Yapay zekâ hızlandırıcısı yalnızca hesaplama birimlerinden oluşmuyor: model ağırlıkları ve ara veriler de belleğe taşınıp okunuyor. Bellek bu veriyi yeterince hızlı sağlayamazsa işlemci kaynaklarının bir bölümü bekleyebilir. HBM, DRAM yongalarını dikey olarak üst üste paketleyerek bellek ile hızlandırıcı arasındaki veri aktarımını geniş bir bağlantı üzerinden yürütmeyi hedefliyor. Bu nedenle kapasite, bant genişliği, güç tüketimi ve paketleme güvenilirliği birlikte değerlendiriliyor.</p>
<p>“Daha hızlı bellek” tek başına bir yapay zekâ modelinin aynı oranda hızlanacağını göstermez. Gerçek sonuç; hızlandırıcının mimarisi, bellek denetleyicisi, yazılım, iş yükü, sistem soğutması ve birden çok bileşenin birlikte çalışmasına bağlıdır. SK hynix bu duyuruda kendi HBM4E ürününün özelliklerini açıklıyor; bağımsız sistem karşılaştırması yayımlamıyor.</p>
<h2 id="capacity">32 GB ve sekiz katman ne anlatıyor?</h2>
<p>Şirketin açıkladığı 8-High sürüm, sekiz DRAM katmanından oluşuyor ve paket kapasitesi 32 GB. Duyuruda kullanılan 32 Gb ifadesi tek DRAM yongasının bit cinsinden kapasitesini anlatırken, 32 GB paket için verilen bayt cinsinden toplam kapasite. Bu iki birimi karıştırmamak gerekir. HBM paketi kapasitesi de hızlandırıcı kartındaki toplam bellek miktarıyla aynı şey değildir; kartta kaç paket bulunacağı sistem tasarımına bağlıdır.</p>
<p>SK hynix, 12 katmanlı 48 GB HBM4E örneklerini Haziran ayında müşterilere gönderdiğini, sekiz katmanlı 32 GB sürümü ise talepteki değişime yanıt vermek için seri üretime aldığını söylüyor. İki konfigürasyon farklı kapasite ve katman sayıları sunuyor. Duyuru, belirli bir müşterinin hangi konfigürasyonu kullanacağını veya nihai ürünün ne zaman piyasaya çıkacağını açıklamıyor.</p>
<h2 id="claims">16 Gbps ve güç verimliliği iddiası nasıl okunmalı?</h2>
<p>SK hynix, 8-High HBM4E için pin başına 16 Gbps’nin üzerinde veri hızı ve önceki nesil HBM4’e kıyasla yüzde 20’den fazla daha iyi güç verimliliği bildiriyor. “Pin başına” hız, bellek arayüzündeki her veri bağlantısının aktarım hızıdır; bunu tek başına tüm paketin bant genişliği ya da gerçek yapay zekâ iş yükündeki performans artışı gibi okumamak gerekir. Şirket duyurusunda bu iki rakamın test koşulları ve bağımsız ölçümü için ayrıntılı bir kıyas tablosu bulunmuyor.</p>
<p>Üretici ayrıca 32 Gb 1c DRAM, 12 nm taban kalıbı ve Advanced MR-MUF paketleme sürecini bileşimin parçaları olarak sayıyor. Bu teknik yapı, hız ve üretilebilirlik hedefleriyle ilişkilendiriliyor; fakat bir tüketici incelemesi veya üçüncü taraf doğrulaması yerine geçmiyor. Duyurunun kendi uyarısı da bilgilerin bağımsız doğrulamadan geçmediğini ve ileriye dönük ifadelerin garanti olmadığını söylüyor.</p>
<h2 id="limits">Seri üretim duyurusu neyi kanıtlamıyor?</h2>
<ul><li><strong>Müşteri yeterliliğinin bittiğini göstermiyor.</strong> SK hynix, üretim sınıfı örnekleri birden çok küresel müşterinin yeterlilik ve sistem optimizasyonu için kullanacağını belirtiyor.</li><li><strong>Belirli bir hızlandırıcıda kullanılacağını doğrulamıyor.</strong> Duyuruda müşteri adı veya HBM4E kullanan ticari ürün açıklanmıyor.</li><li><strong>Son kullanıcıya satış tarihini ve fiyatı vermiyor.</strong> Hacmi gelecekteki müşteri talebine göre büyütme planı açıklanmış; kesin teslimat takvimi yok.</li><li><strong>Bağımsız performans testi sunmuyor.</strong> Pin hızı ve verimlilik kıyasları şirket beyanı olarak değerlendirilmelidir.</li></ul>
<p>Okur ve sektör açısından asıl izlenecek gelişme, müşterilerin sistem doğrulamasını ne zaman tamamlayacağı ve hangi hızlandırıcı ürünlerin bu belleği kullanacağını açıklaması olacak. O aşamaya kadar seri üretim, üretim hazırlığının ilerlediğini gösterir; nihai sistem performansı veya bulunabilirlik hakkında tek başına hüküm vermez.</p>
<section class="quick-answer"><strong>Kısa cevap: SK hynix, paket başına 32 GB kapasiteye sahip 8 katmanlı HBM4E’nin erken seri üretimine geçtiğini açıkladı.</strong><p>16 Gbps üzeri pin hızı ve yüzde 20’den fazla güç verimliliği şirketin HBM4 kıyasına dayanıyor. Müşteri yeterlilik süreci sürüyor; bu duyuru belirli bir hızlandırıcının çıkış tarihini veya bağımsız performans sonucunu doğrulamıyor.</p></section>
''',
    },
    {
        "slug": "zoox-san-francisco-ucretli-surucusuz-robotaksi-izin-basvurusu", "category": "teknoloji", "label": "Teknoloji",
        "title": "Zoox, San Francisco’da ücretli sürücüsüz robotaksi için izin istedi",
        "description": "Amazon’un robotaksi şirketi, California CPUC’ye şehir genelinde ücretli sürücüsüz yolcu hizmeti için başvurdu. Başvuru henüz onay değil; itiraz ve yanıtlar için son gün 7 Ocak 2027.",
        "image": "/assets/magazine/zoox-san-francisco-press-optimized.jpg", "width": 1545, "height": 1000,
        "alt": "Zoox’un San Francisco için basın materyallerinde yayımladığı robotaksi fotoğrafı",
        "caption": 'Fotoğraf: Zoox, Inc. / <a href="https://zoox.com/press-room" target="_blank" rel="noopener">Zoox basın odası</a>. Zoox, basın materyallerinin atıfla basın ve eğitim amaçlı kullanılmasına izin veriyor.',
        "aside": [("Başvuru ne istiyor?", "#request"), ("İzinler nasıl ayrılıyor?", "#regulators"), ("San Francisco’da bugün ne sunuluyor?", "#current"), ("Süreçte sırada ne var?", "#next")],
        "sources": [("California CPUC — Zoox Advice Letter 001 başvurusu", "https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/consumer-protection-and-enforcement-division/documents/tlab/av-programs/zoox-advice-letter-001---driverless-deployment-application.pdf"), ("California CPUC — başvuru durumu ve 7 Ocak 2027 yanıt tarihi", "https://webproda.cpuc.ca.gov/regulatory-services/licensing/transportation-licensing-and-analysis-branch/autonomous-vehicle-programs/phase-i-driverless-autonomous-vehicle-deployment-program-advice-letter-status"), ("Zoox — San Francisco’da hizmet genişlemesi ve ücretsiz Explorers programı (1 Aralık 2026)", "https://zoox.com/journal/zoox-robotaxi-in-san-francisco"), ("Zoox — basın görselleri kullanım koşulları", "https://zoox.com/press-room")],
        "body": '''
<p><strong>Amazon’a ait Zoox, California Kamu Hizmetleri Komisyonu’na (CPUC) San Francisco’da sürücüsüz araçlarla ücretli yolcu hizmeti sunabilmek için başvurdu. Komisyonun 18 Aralık tarihli kayıtlarında başvuru açık durumda; itiraz ve yanıtlar için son tarih 7 Ocak 2027. Bu, ticari hizmetin başladığı ya da iznin verildiği anlamına gelmiyor.</strong></p>
<p>Başvuru, robotaksilerin yalnızca teknik olarak yola çıkabilmesiyle yolculardan ücret alınabilmesini birbirinden ayıran California izin sürecinin bir parçası. Zoox dosyasında araç dağıtım yetkisine ilişkin DMV belgeleri ve ücretli sürücüsüz yolcu hizmeti için CPUC’den istenen ayrı yetki yer alıyor. Bir kurumun araçla ilgili izni, diğer kurumun ücretli yolcu taşıma kararını otomatik olarak vermiyor.</p>
<h2 id="request">Zoox CPUC’den tam olarak ne istiyor?</h2>
<p>Zoox’un Advice Letter 001 dosyası, şirketin California’daki Phase I Driverless AV Deployment programına katılmasına ve San Francisco’da kamuya açık ücretli sürücüsüz yolcu hizmeti sunmasına izin verilmesini talep ediyor. Başvuruda işletme, yolcu güvenliği, acil müdahale ekipleriyle iletişim, uzaktan destek ve yolcu bilgilendirmesine ilişkin ekler bulunuyor. Bunlar başvuruda sunulan plan ve taahhütler; onay kararı veya hizmet performansının bağımsız değerlendirmesi değil.</p>
<p>Şirket, başvuru belgesinde ücretli hizmet için bir başlangıç tarihi ya da yolcu tarifesi duyurmuyor. CPUC’nin izin vermesi de tek başına uygulamanın her kullanıcıya açılacağı anlamına gelmez; hizmet alanı, çalışma koşulları, filo kapasitesi ve şirketin uygulama planı ayrıca önem taşır.</p>
<h2 id="regulators">DMV ve CPUC izinleri neden ayrı?</h2>
<p>California DMV, kamu yollarında otonom aracın test ve dağıtımına ilişkin araç ve işletme yetkilerini düzenliyor. CPUC ise belirli yolcu taşımacılığı programlarında hizmetin nasıl sunulacağına ve yolculardan ücret alınıp alınamayacağına karar veriyor. Zoox’un dosyası, DMV’nin araç dağıtım izninden sonra CPUC’nin ücretli sürücüsüz yolcu programı için ayrıca başvuru yapıldığını gösteriyor.</p>
<p>Bu ayrım haber başlığında da kritik: “Zoox San Francisco’da ücretli robotaksi başlatıyor” demek, başvuru ile onayı aynı şeymiş gibi gösterir. Doğru ifade, şirketin ücretli sürücüsüz hizmet için izin istediği ve düzenleyici kararın beklendiğidir. CPUC’nin güncel durum sayfasında Zoox’un 1 numaralı başvurusu 18 Aralık tarihli açık kayıt olarak yer alıyor.</p>
<h2 id="current">San Francisco’da bugün yolcular neye erişebiliyor?</h2>
<p>Zoox’un 1 Aralık tarihli şirket duyurusuna göre San Francisco için bekleme listesi açıldı; Explorers programına kabul edilen katılımcılar ücretsiz erken erişim yolculuklarına davet ediliyor. Şirket bu programı, hizmeti ölçeklemeden önce deneyim hakkında geri bildirim toplama aşaması olarak tanımlıyor. Bekleme listesinde olmak, hemen yolculuk yapabileceğiniz veya ücretli hizmetin açıldığı anlamına gelmiyor.</p>
<p>Bu nedenle iki farklı faaliyeti birbirine karıştırmamak gerekiyor: davetli/erken katılımcı programındaki ücretsiz sürüşler ile başvuruda istenen, genel halka ücret karşılığı sunulacak sürücüsüz hizmet. İkinci faaliyet için düzenleyici onay süreci devam ediyor. Zoox’un sayfası da erişimin şehir ve kullanıcı hesabına göre değişebileceğini belirtiyor.</p>
<h2 id="next">Takvimde sırada ne var?</h2>
<p>CPUC’nin Advice Letter Status sayfası, Zoox başvurusu için protesto ve yanıtların 7 Ocak 2027’ye kadar sunulabileceğini listeliyor. Bu tarih hizmetin başlayacağı gün değil; tarafların başvuruya ilişkin görüşlerini iletmesi için son tarih. Ardından komisyonun değerlendirmesi ve yayımlayacağı karar izlenmeli. Kurumun kayıt sayfası, yeni başvuru ve durum değişikliklerini belirli aralıklarla güncellediğini de söylüyor.</p>
<p>Okur açısından takip edilecek sorular somut: CPUC hangi hizmet alanını ve koşulları onaylayacak, yolcu güvenliği ve acil durum planları nasıl değerlendirilecek, ücretli yolculuklara ne zaman başlanabilecek ve uygulamada kimler erişebilecek? Başvuru belgesi bu sorular için şirketin önerdiği çerçeveyi sunuyor; nihai cevaplar komisyon kararında ve sonraki hizmet duyurularında belli olacak.</p>
<section class="quick-answer"><strong>Kısa cevap: Zoox San Francisco’da ücretli sürücüsüz robotaksi hizmeti için CPUC’den izin istiyor; henüz onay verilmiş değil.</strong><p>Bugünkü Explorers programı bekleme listesine katılanlara sunulan ücretsiz erken erişim olarak tanımlanıyor. İtiraz ve yanıt süreci 7 Ocak 2027’ye kadar açık; bu tarih bir hizmet lansmanı değil.</p></section>
''',
    },
]


def article_page(a: dict, home: str) -> str:
    title, desc = escape(a["title"], quote=True), escape(a["description"], quote=True)
    url, image_url = f'https://acartechs.com/{a["slug"]}/', f'https://acartechs.com{a["image"]}'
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
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
    schema = {"@context":"https://schema.org", "@type":"Article", "headline":a["title"], "description":a["description"], "mainEntityOfPage":url, "image":image_url, "inLanguage":"tr-TR", "author":{"@type":"Organization","name":"Acartechs Editör","url":"https://acartechs.com/yazar/acartechs-editor/"}, "publisher":{"@type":"Organization","name":"Acartechs","url":"https://acartechs.com"}, "datePublished":STAMP}
    head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>'+json.dumps(schema, ensure_ascii=False)+"</script></head>")
    nav = "".join(f'<a class="side-link" href="{href}">{escape(label)}</a>' for label, href in a["aside"])
    sources = "".join(f'<li><a href="{escape(href, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a></li>' for label, href in a["sources"])
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/{a['category']}/">{escape(a['label'])}</a></nav><article><header class="article-intro"><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{STAMP}">{DAY}</time></div><h1>{escape(a['title'])}</h1><p>{escape(a['description'])}</p><div class="meta">{AUTHOR}<span>6 dk okuma</span><span>Haber · {escape(a['label'])}</span></div></header><figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{a['image']}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{a['image']}" width="{a['width']}" height="{a['height']}" fetchpriority="high" alt="{escape(a['alt'], quote=True)}"></div><figcaption>{a['caption']}</figcaption></figure><div class="article-layout"><div class="article-text">{a['body']}<section class="source-note"><h2>Kaynaklar</h2><ul>{sources}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{nav}</section><section class="side-panel"><h2>{escape(a['label'])}</h2><a class="side-link" href="/{a['category']}/">{escape(a['label'])} haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    return head + body + home[home.index("<footer"):]


def card(a: dict, *, slide: bool = False, lead: bool = False) -> str:
    cls = "front-slide front-slide-lead" if slide and lead else ("front-slide" if slide else "card")
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ""
    heading = "h2" if slide else "h3"
    loading = 'loading="eager" fetchpriority="high"' if lead else 'loading="lazy"'
    return f'''<article class="{cls}"{role} data-post data-category="{a['category']}"><a class="photo" href="/{a['slug']}/" aria-hidden="true" tabindex="-1"><img src="{a['image']}" alt="" width="800" height="500" {loading}></a><div><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{STAMP}">{DAY}</time></div><{heading}><a href="/{a['slug']}/">{escape(a['title'])}</a></{heading}><p>{escape(a['description'])}</p></div></article>'''


home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
for a in ARTICLES:
    target = PUBLIC / a["slug"] / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(article_page(a, home), "utf-8")
    for rel in ("index.html", "haberler/index.html", f"{a['category']}/index.html"):
        path = PUBLIC / rel
        html = path.read_text("utf-8")
        if f'href="/{a["slug"]}/"' not in html:
            html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(a), html, count=1)
            if count != 1:
                raise RuntimeError(f"No feed insertion point in {rel}")
            path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track_start = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track_start:], re.S))
if len(slides) < 2:
    raise RuntimeError("Expected two existing homepage carousel slots")
for a, match in reversed(list(zip(ARTICLES, slides[:2]))):
    start, end = track_start + match.start(), track_start + match.end()
    home = home[:start] + card(a, slide=True, lead=(a is ARTICLES[0])) + home[end:]
ticker_match = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker_match:
    links = ticker_match.group(2)
    for i, a in reversed(list(enumerate(ARTICLES))):
        if f'href="/{a["slug"]}/"' not in links:
            links = f'<a href="/{a["slug"]}/"' + (' class="is-active"' if i == 0 else '') + f'>{escape(a["title"])}</a>' + links
    links = re.sub(r' class="is-active"', "", links)
    links = re.sub(rf'(<a href="/{ARTICLES[0]["slug"]}/")', r'\1 class="is-active"', links, count=1)
    home = home[:ticker_match.start(2)] + links + home[ticker_match.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
xml = sitemap_path.read_text("utf-8")
for a in ARTICLES:
    url = f'https://acartechs.com/{a["slug"]}/'
    if url not in xml:
        xml = xml.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(xml, "utf-8")
print("Published two sourced article pages and inserted their homepage, archive, category and sitemap entries.")
