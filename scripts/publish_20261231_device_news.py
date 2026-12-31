"""Publish two sourced device stories for 31 December 2026."""
from __future__ import annotations

from pathlib import Path
from html import escape
import ast
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
DAY = "31 Aralık 2026"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "samsung-galaxy-buds-isitme-ozellikleri-abdde-kullanima-acildi",
        "category": "mobil",
        "label": "Mobil",
        "title": "Samsung’un Galaxy Buds işitme özellikleri ABD’de kullanıma açıldı",
        "description": "Galaxy Buds4 Pro ve Buds3 Pro’ya işitme desteği, işitme testi ve yüksek ses koruması geldi. Samsung’un duyurusu şimdilik ABD ile sınırlı; ilk kullanımda ayrıca Hearing Care uygulaması gerekiyor.",
        "image": "/assets/magazine/galaxy-buds-hearing-features-2026.jpg",
        "width": 800,
        "height": 533,
        "alt": "Beyaz Samsung Galaxy Buds4 Pro kulaklıkları, Samsung Mobile Press ürün görseli",
        "caption": 'Görsel: <a href="https://www.samsungmobilepress.com/media-assets/galaxy-buds4-pro" target="_blank" rel="noopener">Samsung Mobile Press</a>.',
        "stamp": "2026-12-31T22:56:00+03:00",
        "aside": [("Hangi modeller destekleniyor?", "#models"), ("Üç özellik ne yapıyor?", "#features"), ("Türkiye’de kullanılabiliyor mu?", "#availability")],
        "sources": [
            ("Samsung Mobile Press — Galaxy Buds işitme özellikleri", "https://www.samsungmobilepress.com/articles/galaxy-buds-hearing-health-features-us"),
            ("Samsung Newsroom US — duyuru ve erişim ayrıntıları", "https://news.samsung.com/us/samsung-introduces-fda-cleared-hearing-aid-additional-features-galaxy-buds/"),
        ],
        "body": '''<p><strong>Samsung, Galaxy Buds4 Pro ve Galaxy Buds3 Pro için işitme desteği, işitme testi ve yüksek ses koruma özelliklerini 29 Aralık’ta ABD’de kullanıma açtı. Şirket, işitme desteği özelliğinin 18 yaş ve üzerindeki, hafif ya da orta düzeyde işitme kaybı yaşayan yetişkinlere yönelik olduğunu belirtiyor. Türkiye ve diğer ülkeler için henüz bir dağıtım tarihi açıklanmadı.</strong></p>
<p>Üç işlev, Samsung’un Galaxy Buds ayarlarında “Hearing Health” başlığı altında toplanıyor. Bu, uyumlu kulaklıkları tek başına tıbbi bir cihaza dönüştürmüyor: özelliklerin kapsamı model, telefon, yazılım ve ülke desteğine bağlı. Samsung’un duyurusu da erişimi ABD ile sınırlı tarif ediyor.</p>
<h2 id="models">Hangi kulaklık ve telefonlar gerekiyor?</h2>
<p>Yeni özellikler Galaxy Buds4 Pro ve Galaxy Buds3 Pro için duyuruldu. Samsung, işitme desteği özelliği için Android 17 veya daha yeni sürüm kullanan uyumlu bir Samsung Galaxy telefon gerektiğini söylüyor. İşitme testi ile işitme desteğinin ilk kullanımında Galaxy Store’dan Hearing Care uygulamasını ayrıca indirip kurmak da gerekiyor; ayarlar menüsünde görünmesi uygulamanın önceden yüklü olduğu anlamına gelmiyor.</p>
<p>Bu nedenle yalnızca kulaklık modeline bakarak uyumluluk sonucu çıkarmak yeterli değil. Telefon modeli, işletim sistemi sürümü ve uygulamanın ilgili ülkedeki kullanılabilirliği birlikte kontrol edilmeli. Samsung, duyuruda başka Android telefonlar için destek sözü vermiyor.</p>
<h2 id="features">Üç özellik birbirinden nasıl ayrılıyor?</h2>
<p><strong>Hearing Aid</strong>, Samsung’un ABD Gıda ve İlaç Dairesi (FDA) onaylı tezgâh üstü işitme desteği olarak tanımladığı işlev. Şirket, uygun yetişkin kullanıcıların işitme profiline göre ses yükseltmesini kişiselleştirebildiğini belirtiyor. Bu iddia tüm işitme kaybı türlerinin kulaklıkla çözülebileceği anlamına gelmiyor; Samsung kapsamı hafif ve orta düzeyde kayıp yaşayan yetişkinlerle sınırlıyor.</p>
<p><strong>Hearing Test</strong>, uyumlu kulaklık ve Galaxy telefonla yapılan, Samsung’un yaklaşık beş dakika sürdüğünü söylediği bir öz değerlendirme. Şirket, testin farklı frekanslarda duyulabilen en düşük sesleri ölçerek odyogram ürettiğini ve sonuçların profesyonel değerlendirmeye benzer doğrulukta olduğunu iddia ediyor. Bu, üreticinin test için verdiği bilgidir; klinik muayene veya uzman değerlendirmesi yerine geçecek bir tanı olarak sunulmamalı.</p>
<p><strong>Hearing Protection</strong> ise ortam sesini yönetmeye odaklanıyor. Samsung’a göre kulaklık Ambient Mode’dayken çevredeki ses 80 desibeli aşarsa özellik düzeyi otomatik düşürebiliyor. Bu, gürültülü ortamda maruziyeti sınırlamaya yardımcı olmayı amaçlıyor; kullanıcının işitme güvenliğini her koşulda garanti ettiği anlamına gelmiyor.</p>
<h2 id="availability">Türkiye’de ne zaman açılacak?</h2>
<p>Samsung’un 29 Aralık tarihli açıklaması ABD’deki başlangıç tarihini veriyor; Türkiye için takvim, yerel mevzuat veya desteklenen telefon listesi paylaşmıyor. Dolayısıyla özelliğin Türkiye’de bugün kullanılabildiğini ya da belirli bir tarihte geleceğini söylemek için dayanak yok. Galaxy Buds kullanıcısı, özelliği arıyorsa Galaxy Wearable ve telefon yazılımını güncel tutabilir; menüde görememesi tek başına kulaklığın bozuk olduğu anlamına gelmez.</p>
<section class="quick-answer"><strong>Kısa cevap: Samsung, üç işitme özelliğini Buds4 Pro ve Buds3 Pro için ABD’de açtı.</strong><p>İşitme desteği Android 17 veya üstü uyumlu Galaxy telefon gerektiriyor; ilk kullanımda Hearing Care uygulaması ayrıca indiriliyor. Türkiye desteği henüz duyurulmadı.</p></section>''',
    },
    {
        "slug": "honor-tablet-x10-note-cinde-satisa-cikti-75-inc-5g",
        "category": "mobil",
        "label": "Mobil",
        "title": "HONOR Tablet X10 Note Çin’de satışa çıktı: 7,5 inç ekran ve 5G",
        "description": "Telefon boyutlarına yaklaşan HONOR Tablet X10 Note, 7,5 inç 120 Hz ekranı ve 9.000 mAh tipik pil kapasitesiyle Çin’de satışa çıktı. Üretici, Türkiye veya küresel satış takvimi açıklamadı.",
        "image": "/assets/magazine/honor-tablet-x10-note-detail-a.jpg",
        "width": 1920,
        "height": 1080,
        "alt": "HONOR Tablet X10 Note’un arka yüzü ve renk seçeneklerini gösteren resmî ürün görseli",
        "caption": 'Görsel: <a href="https://www.honor.com/cn/tablets/honor-pad-x10-note/" target="_blank" rel="noopener">HONOR</a>.',
        "stamp": "2026-12-31T22:58:00+03:00",
        "aside": [("Telefon mu, küçük tablet mi?", "#form"), ("Ekran ve pil özellikleri", "#specs"), ("Dayanıklılık iddiasının sınırı", "#durability"), ("Fiyat ve erişim", "#availability")],
        "sources": [
            ("HONOR — Tablet X10 Note ürün sayfası ve teknik bilgiler", "https://www.honor.com/cn/tablets/honor-pad-x10-note/"),
            ("HONOR çevrim içi mağazası — satış ve ürün listesi", "https://www.honor.com/cn/shop/product/10086867113668.html"),
            ("GSMArena — Çin’de satış başlangıcı ve fiyat", "https://www.gsmarena.com/honor_tablet_x10_note_is_official_with_a_75_inch_display_and_a_9000_mah_battery-news-76109.php"),
        ],
        "body": '''<p><strong>HONOR Tablet X10 Note, 30 Aralık’ta Çin’de satışa çıktı. 7,5 inçlik 16:9 ekranı, 5G bağlantısı ve çift SIM desteğiyle klasik büyük tabletlerden çok büyük ekranlı bir telefona yakın bir kullanım hedefliyor. Üreticinin Çin ürün sayfasında 9.000 mAh tipik pil kapasitesi ve 120 Hz’e kadar yenileme hızı da yer alıyor; Türkiye için satış veya fiyat bilgisi bulunmuyor.</strong></p>
<p>“Tablet” adındaki cihaz, yatay geniş ekran ve hücresel bağlantıyı küçük bir kasada birleştiriyor. Bu form; telefonda video izlerken alanı dar bulan, ancak 11–13 inçlik tablet taşımak istemeyen kullanıcıya hitap edebilir. Öte yandan 16:9 oranı, dikey kullanımda güncel uzun ekranlı telefonlara göre daha geniş bir gövde hissi verecek. Bu, cihazın pratikliği için önemli; teknik özellik listesinden tek başına anlaşılmıyor.</p>
<h2 id="form">Küçük tablet, büyük telefon yaklaşımı</h2>
<p>HONOR cihazı Çin’de “küçük tablet, daha büyük telefon” çizgisinde konumlandırıyor. Çift SIM 5G desteği, Wi-Fi olmayan yerde hücresel veri kullanabilmesi ve telefon görüşmesi senaryoları açısından onu yalnızca Wi-Fi tabletlerden ayırıyor. Ancak 7,5 inç ekran, tek elle telefon kullanımından belirgin biçimde daha büyük. Bu nedenle ürünü standart bir akıllı telefonun yerine geçecekmiş gibi değerlendirmek doğru olmaz.</p>
<p>Üreticinin sayfasında kolay kullanım modu, yaşlı kullanıcılar için arayüz düzenlemeleri ve uzaktan dolandırıcılık koruma özellikleri de anlatılıyor. Bunlar yazılım ve servis özellikleri; Türkiye’deki kullanıcı için aynı biçimde çalışacağına dair yerel destek bilgisi yayımlanmış değil. Özelliklerin Çin pazarındaki sürüm ve servislerle sınırlı olabileceği hesaba katılmalı.</p>
<h2 id="specs">Ekran ve pilde üreticinin açıkladıkları</h2>
<p>Resmî HONOR sayfası ekranı 7,5 inç olarak veriyor; yenileme hızı 120 Hz’e kadar çıkabiliyor. Marka, parlaklığı 750 nit olarak listeliyor. Pil kapasitesi 9.000 mAh tipik değer. HONOR’un laboratuvar verisi olarak verdiği 25 saat video oynatma ve 13 saat görüntülü görüşme süreleri, bağımsız test sonucu değil; gerçek kullanım uygulamalara, ağ koşullarına, parlaklığa ve yazılıma göre değişir.</p>
<p>Model Çin’de Snapdragon 4 Gen 4 platformu, 6/8 GB bellek ve farklı depolama seçenekleriyle listeleniyor. Bu orta sınıfa dönük donanım, ekran ölçüsünden bağımsız olarak oyun ve yoğun uygulama performansını amiral gemisi seviyesine taşımıyor. Kullanım amacı video, gezinme, arama ve temel uygulamalarsa form faktörü daha belirleyici olabilir; ağır oyun veya üretkenlik içinse işlemci, bellek ve uygulama uyumluluğu ayrıca incelenmeli.</p>
<h2 id="durability">IP69K ve dayanıklılık ifadesi ne anlama geliyor?</h2>
<p>HONOR, ürünün profesyonel bir su geçirmez tablet olmadığını açıkça belirtiyor. Şirket, kontrollü laboratuvar koşullarında belirli test standartlarına göre IP69K ve Çin standardında IP66, IP68 ile IP69 seviyelerine ulaşıldığını söylüyor. Bu sertifikalar, her türlü su temasında hasar olmayacağı veya cihazın günlük kullanımda suya sokulabileceği anlamına gelmez. Üretici de korumanın zamanla aşınabileceğini ve ıslakken şarj edilmemesi gerektiğini not ediyor.</p>
<p>HONOR ayrıca SGS dayanıklılık sertifikasından söz ediyor; bu da üreticinin belirttiği test ve kapsamla okunmalı. İnce cihazlarda düşme veya sıvı teması riskinin ortadan kalktığını varsaymak yerine kullanım kılavuzu ve garanti şartlarına bakmak gerekir.</p>
<h2 id="availability">Çin fiyatı ve Türkiye’de satış durumu</h2>
<p>Çin’de başlangıç konfigürasyonu olan 6 GB RAM ve 128 GB depolama için açıklanan fiyat 1.899 yuan. Bu tutar Türkiye satış fiyatı değildir; yerel vergi, kur, garanti ve ürünün ülkeye gelip gelmemesi hakkında çıkarım yapmak için kullanılamaz. HONOR’un Türkiye kanallarında bir çıkış tarihi veya yerel model sayfası bulunmadığı için cihazın Türkiye’de satılacağını şu an doğrulayamıyoruz.</p>
<section class="quick-answer"><strong>Kısa cevap: HONOR Tablet X10 Note, 7,5 inç ekranlı ve çift SIM 5G destekli küçük tablet/telefon hibriti olarak Çin’de satışta.</strong><p>9.000 mAh pil ve 120 Hz ekran üreticinin açıkladığı bilgiler; Türkiye fiyatı ve satış tarihi henüz belli değil. Suya dayanıklılık iddiası da kontrollü test sınırları içinde değerlendirilmelidir.</p></section>''',
    },
]

# Reuse the established article template without maintaining a second copy.
template = ast.parse((ROOT / "scripts/publish_20261228_gemini_five_news.py").read_text("utf-8"))
helpers = [n for n in template.body if isinstance(n, ast.FunctionDef) and n.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())

for article in ARTICLES:
    if not (PUBLIC / article["image"].lstrip("/")).is_file():
        raise FileNotFoundError(article["image"])

# Keep reruns idempotent: remove existing cards for these slugs, then reinsert.
paths = [PUBLIC / "index.html", PUBLIC / "haberler" / "index.html", PUBLIC / "mobil" / "index.html"]
for path in paths:
    html = path.read_text("utf-8")
    for article in ARTICLES:
        html = html.replace(card(article), "")
    path.write_text(html, "utf-8")

home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
for article in reversed(ARTICLES):
    (PUBLIC / article["slug"]).mkdir(parents=True, exist_ok=True)
    (PUBLIC / article["slug"] / "index.html").write_text(make_page(article, home), "utf-8")
    for path in paths:
        html, count = re.subn(r"(<div class=\"feed\">)", lambda m: m.group(1) + card(article), path.read_text("utf-8"), count=1)
        if count != 1:
            raise RuntimeError(f"No feed container in {path.relative_to(PUBLIC)}")
        path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track:], re.S))
if len(slides) < len(ARTICLES):
    raise RuntimeError("Expected at least two homepage carousel slides")
for i in reversed(range(len(ARTICLES))):
    match = slides[i]
    start, end = track + match.start(), track + match.end()
    home = home[:start] + card(ARTICLES[i], slide=True, lead=(i == 0)) + home[end:]

ticker = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker:
    links = ticker.group(2)
    for article in reversed(ARTICLES):
        if f'href="/{article["slug"]}/"' not in links:
            links = f'<a href="/{article["slug"]}/">{escape(article["title"])}</a>' + links
    links = re.sub(r' class="is-active"', "", links)
    links = re.sub(rf'(<a href="/{ARTICLES[0]["slug"]}/")', r'\1 class="is-active"', links, count=1)
    home = home[:ticker.start(2)] + links + home[ticker.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
sitemap = sitemap_path.read_text("utf-8")
for article in ARTICLES:
    url = f'https://acartechs.com/{article["slug"]}/'
    if url not in sitemap:
        sitemap = sitemap.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(sitemap, "utf-8")
print("Published two sourced device stories to homepage, archive, mobile category and sitemap.")
