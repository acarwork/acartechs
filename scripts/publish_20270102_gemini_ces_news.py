"""Publish three Gemini-reviewed CES 2027 technology stories."""
from __future__ import annotations

from pathlib import Path
from html import escape
import ast
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
DAY = "2 Ocak 2027"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "asus-rog-oled-oyun-monitoru-750hz-ces-2027",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "ASUS ROG’un OLED monitörleri 750 Hz’e HD modda ulaşıyor",
        "description": "ASUS’un CES 2027 için duyurduğu XG27AQDNG Gen2, QHD’de 400 Hz, Full HD’de 520 Hz ve HD’de 750 Hz’e kadar çalışacak. Bu değerler üretici verisi; fiyat ve Türkiye çıkış tarihi açıklanmadı.",
        "image": "/assets/magazine/asus-rog-oled-xg27aqdng-gen2-ces-2027.png",
        "width": 1024, "height": 1024,
        "alt": "ASUS ROG Strix OLED XG27AQDNG Gen2 oyuncu monitörünün önden görünüşü",
        "caption": 'Görsel: <a href="https://press.asus.com/news/press-releases/rog-announces-next-oled-gaming-monitors-for-ces-2027/" target="_blank" rel="noopener">ASUS ROG</a>.',
        "aside": [("750 Hz hangi modda?", "#modes"), ("OLED’de parlaklık ve koruma", "#oled"), ("Diğer modeller ve çıkış", "#lineup"), ("Oyuncu için pratik karşılığı", "#meaning")],
        "sources": [("ASUS ROG — CES 2027 OLED monitör duyurusu", "https://press.asus.com/news/press-releases/rog-announces-next-oled-gaming-monitors-for-ces-2027/")],
        "body": '''<p><strong>ASUS’un ROG markası, CES 2027 öncesinde yeni OLED oyun monitörlerini duyurdu. XG27AQDNG Gen2 için açıklanan en yüksek değer 750 Hz; ancak bu hız HD çözünürlüklü Triple Mode’da geçerli. Üreticinin tablosuna göre aynı monitör QHD’de 400 Hz, Full HD’de 520 Hz sunuyor. Fiyat ve bu modelin kesin satış tarihi açıklanmadı.</strong></p>
<p>Bu ayrım başlıkta küçük görünebilir ama ürünün nasıl değerlendirileceğini değiştiriyor. 750 Hz’i tek başına vermek, monitörün QHD’de ya da her çözünürlükte bu hızda çalıştığı izlenimini doğurabilir. ASUS’un duyurusu üç çözünürlük ve üç yenileme hızını bir arada kullanabilen bir ekranı anlatıyor; en yüksek hız için görüntü çözünürlüğünden ödün veriliyor.</p>
<h2 id="modes">750 Hz için görüntü çözünürlüğü düşüyor</h2>
<p>XG27AQDNG Gen2’nin 26,5 inç Tandem RGB QD-OLED paneli, ASUS’un açıklamasına göre QHD’de 400 Hz, Full HD’de 520 Hz ve HD’de 750 Hz’e kadar çıkıyor. Bu, Triple Mode yaklaşımının temel takası: daha ayrıntılı görüntü için daha düşük yenileme hızı, e-spor gibi hareketin öncelik kazandığı senaryolarda ise daha düşük çözünürlükle daha yüksek hız.</p>
<p>Üretici ayrıca 0,03 ms GTG tepki süresi, yüzde 99 DCI-P3 renk kapsamı, gerçek 10 bit renk ve DisplayHDR True Black 600 sertifikası bildiriyor. Bunlar ASUS’un ürün sayfasında verdiği değerler; bağımsız ölçüm sonucu değil. Parlaklık, tepki süresi ve renk performansı gerçek ürün üzerinde farklı test koşullarıyla doğrulanmalı.</p>
<h2 id="oled">OLED özellikleri ve uzun kullanım</h2>
<p>Modelde ASUS’un BlackShield Film yüzeyi ve OLED Care Pro yazılımı bulunuyor. Şirket, kaplamanın önceki nesle kıyasla çizilmeye karşı dayanıklılığı 2,5 kat artırdığını ve algılanan siyah seviyesini yükselttiğini belirtiyor. Bu oran, üreticinin kendi karşılaştırması; duyuruda bağımsız laboratuvar testi veya kullanım süresi paylaşılmıyor.</p>
<p>OLED Care Pro içindeki yakınlık sensörü, kullanıcı masadan uzaklaştığında ekranı karartmayı hedefliyor. Bu, uzun süre sabit görüntü bırakma riskini azaltmaya yönelik bir önlem. Burn-in riskini tamamen ortadan kaldırdığı şeklinde okunmamalı; OLED panelin ömrü parlaklık, kullanım biçimi ve koruma ayarları gibi etkenlere bağlı.</p>
<h2 id="lineup">ROG aynı duyuruda başka ekranlar da tanıttı</h2>
<p>ROG’un CES 2027 ailesi yalnızca 750 Hz’lik modelden oluşmuyor. 31,5 inç PG32UCDN için 4K’da 360 Hz, QHD’de 520 Hz ve Full HD’de 680 Hz değerleri açıklanmış; ASUS bu modelin 2027’nin ilk çeyreğinin başında gelmesini bekliyor. Aynı boyuttaki XG32UCDMG için 4K 240 Hz, QHD 360 Hz ve Full HD 480 Hz belirtiliyor.</p>
<p>26,5 inç PG27AQWPR-W ise QHD’de 540 Hz ve HD’de 720 Hz Dual Mode sunuyor. Yansıma azaltan TrueBlack Glossy 2.0 kaplaması için yüzde 70’lik iyileştirme iddiası da ASUS’a ait. ROG, XG27AQDNG Gen2’nin fiyatını ve pazar bazında satış takvimini duyurmadı; bu nedenle diğer modelin erken Q1 planını bu ekrana da otomatik olarak uygulamak doğru olmaz.</p>
<h2 id="meaning">Oyuncu açısından yüksek Hz tek başına yeterli değil</h2>
<p>Monitörün yenileme hızı, saniyede gösterebildiği kare sayısı için üst sınırdır; oyunun aynı hızda kare üreteceğini garanti etmez. 750 Hz’ten yararlanmak için bilgisayarın, oyunun ve bağlantı zincirinin uygun kare hızını sağlayabilmesi gerekir. Yüksek hızlı modda daha düşük çözünürlük kullanılması da görüntü keskinliği ile akıcılık arasında tercih gerektirir.</p>
<p>Dolayısıyla satın alma kararında yalnızca en yüksek Hz değerine değil, oynanan oyunlara, ekran kartına, desteklenen bağlantıya ve monitörün kullanılacağı çözünürlüğe bakmak gerekir. Türkiye fiyatı ve satış bilgisi netleştiğinde, bu modelin yerel oyuncular için anlamlı olup olmadığını toplam sistem gereksinimi ve alternatiflerle değerlendirmek mümkün olacak.</p>
<section class="quick-answer"><strong>Kısa cevap: ASUS ROG XG27AQDNG Gen2, 750 Hz’e kadar hızı HD modda sunuyor; QHD değeri 400 Hz.</strong><p>Fiyat ve bu modelin çıkış tarihi henüz açıklanmadı. Hız, ASUS’un duyurduğu teknik değer; bağımsız inceleme sonucu değil.</p></section>''',
    },
    {
        "slug": "samsung-display-qd-oled-1100hz-ces-2027",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "Samsung Display, 1.100 Hz QD-OLED panelini CES 2027’de gösterecek",
        "description": "27 inç panelin yüksek çözünürlük modunda 600 Hz, yüksek yenileme modunda 1.100 Hz sunduğu açıklanıyor. Samsung Display panel üreticisi; hangi markanın bunu satışa sunacağı henüz belli değil.",
        "image": "/assets/magazine/samsung-display-qd-oled-ces-2027.jpg",
        "width": 2048, "height": 1247,
        "alt": "Samsung Display’in CES 2027 için duyurduğu QD-OLED monitör paneli tanıtım görseli",
        "caption": 'Görsel: <a href="https://news.samsungdisplay.com/34561?type=main" target="_blank" rel="noopener">Samsung Display</a>.',
        "aside": [("1.100 Hz hangi koşulda?", "#refresh"), ("Panel ile monitör arasındaki fark", "#panel"), ("Diğer boyut ve modlar", "#range"), ("Alıcılar neyi beklemeli?", "#buyer")],
        "sources": [("Samsung Display — CES 2027 QD-OLED duyurusu", "https://news.samsungdisplay.com/34561?type=main")],
        "body": '''<p><strong>Samsung Display, CES 2027’de 27 inç QD-OLED panelini iki farklı çalışma moduyla sergileyeceğini açıkladı: yüksek çözünürlük modunda 600 Hz, yüksek yenileme modunda 1.100 Hz. Bu, satışa çıkmış Samsung markalı bir monitör duyurusu değil; panel üreticisinin fuarda göstereceği teknoloji. Paneli hangi monitör markasının kullanacağı, ürün fiyatı ve satış tarihi paylaşılmadı.</strong></p>
<p>1.100 Hz sayısı kolayca manşete taşınsa da tek başına monitörün tamamını anlatmıyor. Dual Mode, çözünürlük ve yenileme hızını birlikte değiştiren kullanım biçimi. Samsung Display’in duyurusunda iki modun tam çözünürlük tablosu verilmediği için burada “her çözünürlükte 1.100 Hz” gibi bir çıkarım yapmak mümkün değil.</p>
<h2 id="refresh">Yüksek çözünürlük ile yüksek hız aynı mod değil</h2>
<p>Şirket 27 inç panelin yüksek çözünürlükte 600 Hz’e, yüksek yenileme hızında 1.100 Hz’e ulaşacağını söylüyor. Bu değerlerin hangi çözünürlük, bağlantı standardı, renk derinliği ve sinyal koşullarında ölçüldüğüne ilişkin ayrıntılar duyuruda yer almıyor. CES’te sergilenecek örnekte bu teknik tablo açıklanırsa, 1.100 Hz değerinin kullanım koşulları daha anlaşılır hâle gelecek.</p>
<p>Yenileme hızı ekranın saniyede kaç kez yeni görüntü gösterebildiğini ifade eder. Daha yüksek değer, özellikle hızlı kamera dönüşleri ve hareketli sahnelerde daha akıcı görüntü sağlayabilir; fakat oyundaki tepki süresini tek başına belirlemez. Bilgisayarın oyunu aynı kare hızında çalıştırması ve ekranın seçilen modda aldığı sinyali desteklemesi gerekir.</p>
<h2 id="panel">Samsung Display panel üretir, son kullanıcı monitörü değil</h2>
<p>Samsung Display, Samsung Electronics’ten ayrı bir panel üreticisidir. CES duyurusu, QD-OLED panellerin farklı ekran ürünlerine girebileceğini gösteriyor; son kullanıcıya satılacak monitörün markasını, kasasını veya bağlantı seçeneklerini açıklamıyor. Panelin bir üretici tarafından hangi modelde kullanılacağı ve bu modelin hangi ülkede satılacağı da henüz doğrulanmış değil.</p>
<p>Bu nedenle 1.100 Hz paneli “Samsung’un yeni oyuncu monitörü” olarak adlandırmak yanıltıcı olur. Monitör üreticileri paneli tasarım, soğutma, girişler, yazılım, garanti ve fiyat gibi unsurlarla bir araya getirerek nihai ürünü oluşturur. Panelde açıklanan değerler, kutudan çıkacak monitörün gerçek kullanım özellikleriyle birebir aynı olmak zorunda değildir.</p>
<h2 id="range">QD-OLED duyurusu tek bir oyun ekranından ibaret değil</h2>
<p>Samsung Display, 31,5 inç 4K QD-OLED için üç mod açıklıyor: 4K’da 360 Hz, yüksek hız modlarında 520 ve 680 Hz. Aynı boyutta 5K çözünürlüklü bir panel ile 24,5 inç 560 Hz örneği de sergilenecek. Şirket, 31,5 inç 5K panelin 2027’nin ikinci yarısında piyasaya çıkmasını planladığını belirtiyor; panelin hangi markanın ürünüyle geleceği açıklanmış değil.</p>
<p>İş kullanımı için 49 inç DQHD ultra geniş QD-OLED de duyuruda yer alıyor. Samsung Display, panelin 32:9 oranı ve yansıma azaltıcı kaplamayla belge ve veri ekranlarında kullanılmasını hedefliyor. Bunlar üreticinin ürün konumlandırması; ofis ortamında metin netliği ve yansıma performansı bağımsız testlerle görülmeli.</p>
<h2 id="buyer">Monitör alacaklar hangi bilgileri beklemeli?</h2>
<p>Bu aşamada satın alma kararı için yeterli bilgi yok. Son ürün markası, tam çözünürlük-yenileme tabloları, bağlantı gereksinimi, fiyat, garanti koşulları ve satış tarihi açıklanana kadar duyuru bir teknoloji ve tedarik zinciri haberi olarak okunmalı. Panelin CES’te sergilenmesi, mağazalarda hemen bulunacağı anlamına gelmiyor.</p>
<p>Yine de 1.100 Hz panelin varlığı, OLED üreticilerinin yalnızca kontrast ve siyah seviyesi değil, çok yüksek yenileme hızları ve farklı kullanıcı profilleri üzerine de çalıştığını gösteriyor. Hızlı e-spor ekranı ile 5K iş panelinin aynı ürün ailesinde sunulması, üreticilerin tek bir “herkese uyan” monitör yerine kullanım alanlarına göre farklı panel tasarladığını ortaya koyuyor.</p>
<section class="quick-answer"><strong>Kısa cevap: Samsung Display’in 27 inç QD-OLED paneli yüksek hız modunda 1.100 Hz’e, yüksek çözünürlük modunda 600 Hz’e kadar çıkacak.</strong><p>Bu bir panel duyurusu; satışa hazır Samsung monitörü değil. Tam mod çözünürlükleri, son ürün markası, fiyat ve takvim açıklanmadı.</p></section>''',
    },
    {
        "slug": "samsung-c-lab-ces-2027-startuplar-ai-robotik-saglik",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "Samsung C-Lab, CES 2027’de yapay zekâ ve robotik alanından 15 girişimi sergileyecek",
        "description": "Las Vegas’taki C-Lab alanında AI, robotik ve dijital sağlık girişimleri yer alacak. NanoForge AI, Glucofit ve ReboStep örneklerinin CES’te tanıtılması ticari yaygınlık veya klinik kanıt anlamına gelmiyor.",
        "image": "/assets/magazine/samsung-c-lab-ces-2027.jpg",
        "width": 1000, "height": 249,
        "alt": "Samsung C-Lab girişimlerinin CES 2027 sergisi için kullanılan resmî tanıtım görseli",
        "caption": 'Görsel: <a href="https://news.samsung.com/ca/samsung-to-showcase-c-lab-startups-at-ces-2027" target="_blank" rel="noopener">Samsung Newsroom</a>.',
        "aside": [("C-Lab alanında ne var?", "#showcase"), ("NanoForge AI ne geliştiriyor?", "#nanoforge"), ("Glucofit sağlık hizmeti mi?", "#glucofit"), ("ReboStep ve ticarileşme", "#rebostep")],
        "sources": [("Samsung Newsroom — C-Lab girişimleri CES 2027’de", "https://news.samsung.com/ca/samsung-to-showcase-c-lab-startups-at-ces-2027")],
        "body": '''<p><strong>Samsung Electronics, CES 2027’de yapay zekâ, robotik ve dijital sağlık alanlarında çalışan 15 C-Lab girişimini sergileyeceğini açıkladı. Las Vegas’taki Eureka Park’ta kurulacak alan, erken aşama girişimlerin teknolojilerini ve iş modellerini tanıtacağı bir vitrin. Duyuru; ürünlerin yaygın satışa çıktığını, klinik olarak doğrulandığını veya Samsung’un tüm girişimleri satın aldığını göstermiyor.</strong></p>
<p>Listede laboratuvar otomasyonundan kan şekeri verisiyle çalışan dijital sağlık hizmetine ve giyilebilir robotik desteğe uzanan farklı örnekler var. Bu projeleri tek bir “Samsung ürünü” gibi görmek yerine, C-Lab’ın girişimlere fuarda görünürlük ve olası iş bağlantıları sağlayan destek programının parçaları olarak değerlendirmek gerekiyor.</p>
<h2 id="showcase">15 girişim üç ana alanda sergilenecek</h2>
<p>Samsung’a göre sergide 10 C-Lab Outside girişimi, Samsung ile Daegu Center for Creative Economy & Innovation’ın ortak desteklediği bir girişim ve Samsung Financial Networks’ün programından dört girişim bulunacak. Alan CES 2027 boyunca 6–9 Ocak tarihlerinde Venetian Expo’nun Eureka Park bölümünde kurulacak.</p>
<p>Samsung, C-Lab Inside programını 2012’de çalışanların fikirlerini projeye dönüştürmesi için başlattı; daha sonra dış girişimleri destekleyen C-Lab Outside’ı ekledi. Şirket bugüne kadar programların toplamında 1.000 iç girişim ve dış startup desteklediğini bildiriyor. Bu sayı Samsung’un program kapsamı beyanı; girişimlerin bağımsız ticari başarısını ölçen bir sonuç değil.</p>
<h2 id="nanoforge">NanoForge AI, malzeme araştırmasını otomatikleştirmeyi hedefliyor</h2>
<p>NanoForge AI, yapay zekâ tahmin modellerini laboratuvar robotlarıyla birleştirerek malzeme tasarımından senteze kadar araştırma ve geliştirme adımlarını otomatikleştiren bir sistem üzerinde çalışıyor. Samsung, girişimin daha önce yeni malzemelerin geliştirilmesi konusunda bir teknoloji doğrulama projesi yaptığını belirtiyor. CES’teki amaç, sistemi küresel şirketlere tanıtmak ve olası iş birliklerini araştırmak.</p>
<p>Otomasyonun pratik değeri, deneylerin hazırlanmasını ve tekrar edilmesini hızlandırma potansiyelinde olabilir. Ancak duyuruda belirli bir malzemenin geliştirme süresinin ne kadar kısaldığı, sistemin hangi laboratuvar süreçlerinde kullanıldığı veya bağımsız bir karşılaştırma ölçümü paylaşılmıyor. Bu nedenle “yeni malzemeleri kesin daha hızlı üretiyor” gibi bir sonuç çıkarılamaz.</p>
<h2 id="glucofit">Glucofit için sağlık iddialarında sınır önemli</h2>
<p>Lansik adlı girişimin Glucofit hizmeti, sürekli glikoz ölçüm cihazlarından gelen verileri öğün ve fiziksel aktivite gibi günlük bilgilerle birlikte analiz edip kullanıcılara sağlık yönetimi önerileri sunmayı amaçlıyor. Şirket CES’te “GLP-1 companion” özelliğini ilk kez uluslararası kitleye tanıtacağını söylüyor. Açıklama, özelliğin bir ilacı reçete ettiği, kilo verdirdiği veya tıbbi tedavinin yerine geçtiği anlamına gelmiyor.</p>
<p>Samsung’un duyurusu klinik araştırma sonuçlarını, düzenleyici kurum onayını veya bağımsız sağlık değerlendirmesini vermiyor. Bu nedenle Glucofit’i tıbbi cihaz ya da kanıtlanmış tedavi olarak sunmak doğru olmaz. Dijital sağlık araçlarında veri güvenliği, cihaz uyumluluğu, ölçüm doğruluğu ve hizmetin hangi ülkelerde erişilebilir olduğu da kullanıcı açısından temel sorular.</p>
<h2 id="rebostep">ReboStep bir giyilebilir robotik destek örneği</h2>
<p>Rebodis’in ReboStep ürünü, kıyafet altına takılması hedeflenen giyilebilir bir diz destek sistemi. Samsung’un aktarımına göre cihaz, kullanıcının hareketine karşılık dizin açılmasına yardımcı olmak için kablolarla kuvvet iletiyor; aktüatörleri doğrudan dizin üstüne yerleştirmemek daha ince bir tasarım sağlamayı amaçlıyor. CES Innovation Awards 2027’de üç kategoride onur listesine alındığı da duyuruda belirtiliyor.</p>
<p>Ödül veya fuar gösterimi, tıbbi etkinlik kanıtı değildir. Samsung’un metninde klinik çalışma, rehabilitasyon sonucu, düzenleyici onay, pil süresi, ağırlık, fiyat ve satış takvimi bulunmuyor. Bu nedenle ReboStep’in belirli bir hastalığı tedavi ettiği ya da yürüme sorunlarını çözdüğü iddia edilemez; şu an doğrulanabilen, girişimin bu giyilebilir robotik sistemi CES’te tanıtmayı planladığı.</p>
<p>Aynı sergide SconAI, konferans ve toplantılarda gerçek zamanlı konuşma çevirisi sunmayı hedefleyen SconChat’i tanıtacak. Bu örnek, C-Lab alanının yalnızca robotlardan ibaret olmadığını gösteriyor. Ancak hizmetin desteklediği diller, gecikme, doğruluk ve ücret bilgileri açıklanmadan canlı çevirinin performansı hakkında kesin hüküm vermemek gerekir.</p>
<h2>Bir fuar vitrini, ürün incelemesi veya bağımsız test değildir</h2>
<p>C-Lab haberinin okur açısından değeri, prototip ve girişimlerin hangi sorunlara yöneldiğini yan yana göstermesi. CES’te sergilenmek, ürünlerin son kullanıcıya hemen ulaşacağı, Samsung’un tüm girişimlerle ticari anlaşma yaptığı veya tanıtılan özelliklerin bağımsız olarak doğrulandığı anlamına gelmiyor. Her girişimin ürün aşaması, fiyatı ve erişim durumu ayrıca açıklanmalı.</p>
<p>Fuar boyunca şirketlerden ölçülebilir teknik ayrıntılar, iş ortakları ve satış koşulları gelirse haber güncellenebilir. Şimdilik NanoForge AI, Glucofit ve ReboStep için doğrulanabilen bilgi Samsung’un duyurusu ve girişimlerin etkinlikte sergileme planıyla sınırlı.</p>
<section class="quick-answer"><strong>Kısa cevap: Samsung, CES 2027’de 15 C-Lab girişimini AI, robotik ve dijital sağlık başlıklarında sergileyecek.</strong><p>Tanıtım, satışa çıkış veya bağımsız doğrulama demek değil. Glucofit ve ReboStep için klinik/sağlık faydası iddiası yayımlanmış kanıtla desteklenmiyor.</p></section>''',
    },
]

if len(ARTICLES) != 3:
    raise RuntimeError("Exactly three stories are expected")
for minute, article in enumerate(ARTICLES):
    article["stamp"] = f"2027-01-02T23:{47 + minute:02d}:00+03:00"

template = ast.parse((ROOT / "scripts/publish_20261228_gemini_five_news.py").read_text("utf-8"))
helpers = [node for node in template.body if isinstance(node, ast.FunctionDef) and node.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())

paths = [PUBLIC / "index.html", PUBLIC / "haberler" / "index.html", PUBLIC / "teknoloji" / "index.html"]
for article in ARTICLES:
    image_path = PUBLIC / article["image"].lstrip("/")
    if not image_path.is_file():
        raise FileNotFoundError(image_path)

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
        html, count = re.subn(r'(<div class="feed">)', lambda match: match.group(1) + card(article), path.read_text("utf-8"), count=1)
        if count != 1:
            raise RuntimeError(f"No feed container in {path.relative_to(PUBLIC)}")
        path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track_pos = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track_pos:], re.S))
if len(slides) < len(ARTICLES):
    raise RuntimeError("Expected three homepage carousel slides")
for index in reversed(range(len(ARTICLES))):
    match = slides[index]
    start, end = track_pos + match.start(), track_pos + match.end()
    home = home[:start] + card(ARTICLES[index], slide=True, lead=(index == 0)) + home[end:]

ticker = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker:
    links = re.sub(r' class="is-active"', "", ticker.group(2))
    for article in reversed(ARTICLES):
        if f'href="/{article["slug"]}/"' not in links:
            links = f'<a href="/{article["slug"]}/">{escape(article["title"])}</a>' + links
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
print("Added three original stories to article pages, homepage, archive, technology category, carousel, ticker and sitemap.")
