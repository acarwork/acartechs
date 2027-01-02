"""Publish a Gemini-reviewed CES viewing guide and Samsung HVAC news story."""
from __future__ import annotations

from pathlib import Path
import ast
import json
import re
from html import escape

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2027-01-03T00:36:00+03:00"
DAY = "3 Ocak 2027"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "ces-2027-canli-yayin-saatleri-turkiye-samsung-lg-amd-intel-asus",
        "category": "rehberler", "label": "Rehberler",
        "title": "CES 2027 canlı yayın saatleri: Samsung, LG, AMD, Intel ve ASUS Türkiye’de ne zaman?",
        "description": "CES 2027 öncesi büyük teknoloji sunumlarının Türkiye saatleri, resmi yayın adresleri ve fuar kapılarının açılacağı tarih tek takvimde.",
        "image": "/assets/magazine/ces-2027-the-first-look-schedule.jpg", "width": 1000, "height": 563,
        "alt": "Samsung The First Look 2027 için hazırlanmış CES öncesi resmi etkinlik görseli",
        "caption": 'Görsel: <a href="https://news.samsung.com/global/the-first-look-2027" target="_blank" rel="noopener">Samsung Newsroom</a>. The First Look 2027 etkinlik görseli.',
        "aside": [("Türkiye saatleri", "#turkey-times"), ("Resmî yayın adresleri", "#where-to-watch"), ("CES fuarı ne zaman açılıyor?", "#show-floor"), ("Takvim değişirse ne yapmalı?", "#check" )],
        "sources": [
            ("Samsung Newsroom — The First Look 2027", "https://news.samsung.com/us/samsung-electronics-unveils-wide-range-new-2027-products-the-first-look/"),
            ("LG — World Premiere 2027", "https://www.lgcorp.com/media/release/30854"),
            ("AMD — CES 2027 etkinlik sayfası", "https://www.amd.com/en/corporate/events/ces.html"),
            ("Intel — CES 2027 etkinlik sayfası", "https://www.intel.com/content/www/us/en/events/ces.html"),
            ("ASUS ROG — Explore the ROG Lab", "https://press.asus.com/news/press-releases/rog-explore-the-rog-lab-virtual-launch-event-ces-2027/"),
            ("CES — 2027 tarihleri ve fuar saatleri", "https://www.ces.tech/plan-your-visit/dates-and-hours/"),
        ],
        "body": '''
<p><strong>CES 2027’nin fuar alanı 6 Ocak’ta açılıyor; ancak Samsung, LG, AMD, Intel ve ASUS ROG’un önemli sunumları Türkiye saatiyle 5 Ocak sabahından 6 Ocak sabahına uzanıyor. Markaların duyurduğu yayın saatlerini Türkiye saatine çevirdik; programın çevrim içi izlenebilen sunumlarla, yalnızca fuar katılımcılarına açık etkinlikleri birbirine karıştırmaması önemli.</strong></p>
<p>Las Vegas, Ocak ayında Türkiye’den 11 saat geride. Aşağıdaki dönüşüm bu fark kullanılarak yapıldı. Saatler şirketlerin ve CES’in resmî sayfalarında duyurulan başlangıç saatleridir; yayın bağlantısının, kayıt gereksiniminin veya programın sonradan değişip değişmediğini etkinlik günü ilgili resmî sayfadan kontrol edin.</p>
<h2 id="turkey-times">Sunumların Türkiye saati</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">Marka / etkinlik</th><th scope="col">Las Vegas saati</th><th scope="col">Türkiye saati</th><th scope="col">Duyurulan içerik</th></tr></thead><tbody>
<tr><td>Samsung The First Look</td><td>4 Ocak, 19.00 PST</td><td><strong>5 Ocak, 06.00</strong></td><td>TV, ev aletleri ve mobil ürünlerde 2027 yaklaşımı</td></tr>
<tr><td>LG World Premiere</td><td>5 Ocak, 08.00 PST</td><td><strong>5 Ocak, 19.00</strong></td><td>Physical AI vizyonu ve LG CLOiD robotunun tanıtımı</td></tr>
<tr><td>AMD CES sunumu</td><td>5 Ocak, 10.00 PST</td><td><strong>5 Ocak, 21.00</strong></td><td>Client, oyun, Physical AI, veri merkezi ve otomotiv</td></tr>
<tr><td>Intel Global Flagship Event</td><td>5 Ocak, 15.00–17.30 PST</td><td><strong>6 Ocak, 02.00–04.30</strong></td><td>Intel’in CES teknoloji sunumu</td></tr>
<tr><td>ASUS ROG Explore the ROG Lab</td><td>5 Ocak, 19.00 PST</td><td><strong>6 Ocak, 06.00</strong></td><td>Ekranlar, grafik çözümleri, Zephyrus ve çevre birimleri</td></tr>
</tbody></table></div>
<p>Intel’in duyurduğu 15.00–17.30 aralığı etkinlik penceresidir; her dakikanın ayrı bir ürün duyurusu olduğu anlamına gelmez. Diğer satırlarda verilen saatler de şirket sayfalarındaki sunum başlangıçlarıdır.</p>
<h2 id="where-to-watch">Yayınları nereden izleyebilirsiniz?</h2>
<p>Samsung, The First Look’u Samsung Newsroom, resmî YouTube kanalı ve Samsung TV Plus üzerinden canlı yayımlayacağını belirtiyor. LG World Premiere için LG’nin sitesi, LG Global YouTube ve LG Global X kanalı duyuruldu. AMD sunumunun kaydı AMD’nin CES etkinlik sayfasında bulunuyor; Intel canlı yayını Intel.com/CES üzerinden herkese açık olacak. ASUS ROG etkinliği ise ASUS’un duyurusuna göre küresel YouTube yayını olarak planlandı.</p>
<p>Arama sonuçlarında üçüncü tarafların açtığı canlı yayınlar veya yeniden yayınlar çıkabilir. Görüntü ve ses gecikmesini, sahte yayın başlıklarını ve yanıltıcı ürün iddialarını önlemek için markanın kendi hesabına ya da etkinlik sayfasına gidin. Bir sayfa yayın günü bağlantıyı göstermiyorsa şirketin doğrulanmış sosyal hesabındaki etkinlik duyurusunu kontrol edin.</p>
<h2 id="show-floor">Sunumlar ile CES fuar alanı aynı şey değil</h2>
<p>CES’in resmî takvimine göre sergi alanı Las Vegas’ta 6 Ocak Çarşamba günü saat 10.00’da açılıyor. PST farkıyla bu, Türkiye’de 6 Ocak 21.00. 4 ve 5 Ocak’taki Media Days ise kayıtlı basın, içerik üreticileri ve sektör analistlerine ayrılmış; bu günlerdeki kapalı basın toplantılarının tamamı halka açık yayın değildir. Markaların kendi canlı yayınları bu kısıtlamadan ayrıdır ve her birinin erişim koşulu kendi duyurusunda belirtilir.</p>
<p>Bu ayrım, “CES başladı” başlığını okurken de yararlı: 4–5 Ocak’ta bazı duyurular ve yayınlar fuar salonu açılmadan gerçekleşiyor; sergi alanı 6 Ocak’ta ziyaretçilere açılıyor. CES’in açılış saati, Samsung veya ASUS gibi ayrı marka etkinliklerinin başlangıç saati yerine geçmez.</p>
<h2 id="check">Saat değişirse son bilgiyi nereden kontrol etmeli?</h2>
<p>Bu yazıdaki saatler yayımlama anında açık olan resmî etkinlik sayfalarına göre çevrildi. Yayın bağlantısı ve katılım koşulları ayrı ayrı değişebileceğinden, başlamadan önce ilgili şirket sayfasını yenileyin. Türkiye’de izlerken cihazın takvimine yerel saatle kayıt eklemek, PST ibaresini yanlışlıkla Türkiye saati sanma riskini azaltır.</p>
<p>Ürünlerin fuarda gösterileceği bilgisi, aynı gün satışa çıktıkları ya da Türkiye’de satışa sunulacakları anlamına gelmez. Özellikle ön duyurularda fiyat, Türkiye stok durumu ve son teknik özellikler sunum sonrasında bile açıklanmayabilir. Bunları ayrı bir ürün duyurusu veya yerel satış bilgisi doğrulanmadan takvime eklememek gerekir.</p>
<section class="quick-answer"><strong>Kısa cevap: Samsung 5 Ocak 06.00, LG 19.00 ve AMD 21.00’de; Intel 6 Ocak 02.00’de, ASUS ROG ise 06.00’da Türkiye saatiyle yayın yapmayı planlıyor.</strong><p>CES sergi alanı 6 Ocak 21.00 Türkiye saatinde açılıyor. Canlı bağlantı ve olası saat değişikliği için her etkinliğin resmî sayfasını kontrol edin.</p></section>
''',
    },
    {
        "slug": "samsung-ces-2027-hvac-is-pompasi-vrf-ai-enerji-testi",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "Samsung, CES 2027’de ısı pompası ve yapay zekâlı ticari HVAC sistemlerini gösterecek",
        "description": "Samsung’un CES’te sergileyeceği EHS All In One ısıtma, soğutma ve sıcak suyu birleştiriyor. DVM S2+ için açıklanan yüzde 25 enerji farkı ise belirli koşullardaki şirket içi teste dayanıyor.",
        "image": "/assets/magazine/samsung-hvac-ces-2027-ehs.jpg", "width": 1600, "height": 900,
        "alt": "Samsung EHS All In One dış ünitesinin karlı bir ev ortamındaki resmi ürün fotoğrafı",
        "caption": 'Görsel: <a href="https://news.samsung.com/global/samsung-to-showcase-diverse-hvac-solutions-at-ces-2027" target="_blank" rel="noopener">Samsung Newsroom</a>. EHS All In One sistemi.',
        "aside": [("EHS All In One ne yapıyor?", "#ehs"), ("DVM S2+ ve AI kontrolü", "#dvm"), ("Yüzde 25 test iddiası", "#test"), ("Ürün ve Türkiye bilgileri", "#availability")],
        "sources": [
            ("Samsung Newsroom — CES 2027 HVAC duyurusu", "https://news.samsung.com/global/samsung-to-showcase-diverse-hvac-solutions-at-ces-2027"),
        ],
        "body": '''
<p><strong>Samsung Electronics, ısıtma, soğutma ve sıcak suyu tek bir sistemde birleştiren EHS All In One ısı pompasını ve ticari binalara yönelik DVM S2+ VRF çözümünü CES 2027’de sergileyeceğini açıkladı. DVM S2+ içindeki AI Adaptive Control için şirket, belirli bir altı saatlik testte özelliğin açık olduğu kurulumun yüzde 25’e kadar daha az enerji kullandığını bildiriyor; sonuç tüm binalar veya evler için garanti niteliğinde değil.</strong></p>
<p>Bu duyuru, televizyon veya telefon gibi tüketici rafına çıkacak tek bir üründen çok, konut ve ticari binalarda kullanılan iklimlendirme sistemleriyle ilgili. Samsung çözümleri Las Vegas’taki The First Look alanının B2B bölümünde 5–7 Ocak arasında gösterecek. Türkiye fiyatı, satış takvimi ve yerel model seçenekleri duyuruda yer almıyor.</p>
<h2 id="ehs">Tek dış üniteyle ısıtma, soğutma ve kullanım suyu</h2>
<p>EHS All In One, dış havadaki ısıdan yararlanarak ısıtma, soğutma ve evsel sıcak su üretimini tek bir dış ünite üzerinden sağlamayı hedefliyor. Samsung’un anlattığı ısı geri kazanımı yaklaşımında, soğutma sırasında alınan ısı sıcak su üretimine yönlendirilebiliyor; şirket sistemi bu işlevleri aynı anda yürütecek şekilde tarif ediyor.</p>
<p>Samsung, CES’te gösterilecek model için 8,1 COP değeri açıklıyor. COP, belirli test koşullarında sağlanan ısı enerjisinin kullanılan elektrik enerjisine oranını ifade eder; “her evde elektrik tüketimi 8 kat azalır” anlamına gelmez. Şirketin dipnotunda farklı model için 8,2’ye kadar ayrı bir iç test sonucu da geçiyor. İki sayı farklı model ve koşulları anlattığı için tek bir ürünün garantili saha verisi gibi birleştirilmemeli.</p>
<p>ClimateHub adlı iç ünite, 7 inçlik Smart Screen üzerinden ısıtma ve sıcak su ayarlarını izlemeyi; uyumlu cihazlarla SmartThings bağlantısı kurmayı amaçlıyor. Güneş enerjisi entegrasyonu için uyumlu üçüncü taraf fotovoltaik ekipman gerekiyor. Yani paneli takmak tek başına bütün kurulumun uygulama üzerinden yönetileceği anlamına gelmiyor.</p>
<h2 id="dvm">DVM S2+: ticari binalarda değişken debili sistem</h2>
<p>DVM S2+, değişken soğutucu akışkanlı (VRF) ticari bir sistem. Samsung, Kuzey Amerika pazarı için tasarlanan 20 tonluk bir dış ünitenin en fazla 41 iç üniteyi destekleyebildiğini aktarıyor. Bu kapasite ofis, otel ve benzeri yapılar için verilen üretici bilgisi; konutlara yönelik standart bir klima sistemi gibi değerlendirilmemeli.</p>
<p>AI Adaptive Control, iç/dış sıcaklık, nem ve ısıtma-soğutma yükü gibi işletim verilerini analiz ederek kompresör kapasitesini koşullara göre ayarlıyor. Bu tür bir otomasyonun amacı, binadaki ihtiyaca göre çalışma biçimini değiştirmek. Ancak tasarım, bina yalıtımı, dış hava, seçilen iç üniteler ve kullanım programı değiştikçe saha sonucu da farklılaşabilir.</p>
<h2 id="test">Yüzde 25 daha az enerji ifadesinin sınırı</h2>
<p>Samsung’un açıkladığı karşılaştırma, 6 ton kapasiteli bir DVM S2+ dış ünite ve seçili iç üniteler kullanılarak soğutma modunda yapılan altı saatlik test. Şirket, AI Adaptive Control açıkken aynı özelliğin kapalı olduğu duruma göre enerji kullanımının “yüzde 25’e kadar” daha az olduğunu söylüyor. Bu bir üretici test sonucudur; bağımsız laboratuvar ölçümü veya farklı iklimlerdeki yıllık enerji faturası karşılaştırması değildir.</p>
<p>“Yüzde 25 tasarruf” diye koşulsuz bir başlık atmak bu yüzden yanıltıcı olur. Rakam test düzenine, yük ve ortam koşullarına bağlıdır. Şirketin verdiği açıklamada her yapı tipi, yıllık tüketim, kontrol sistemi ayarı ve karşılaştırma örneklemi için tüm ayrıntılar bulunmuyor. Bağımsız ölçüm olmadan sistemin her tesiste aynı farkı sağlayacağı söylenemez.</p>
<h2 id="availability">Fiyat, satış ve Türkiye kapsamı açıklanmadı</h2>
<p>Samsung’un duyurusu ürünlerin CES’te sergileneceğini söylüyor; yeni Türkiye satışını veya perakende fiyatını açıklamıyor. Üstelik DVM S2+’ın 20 tonluk örneği özellikle Kuzey Amerika pazarı için tanımlanmış. Türkiye’de hangi kapasite ve konfigürasyonların sunulacağı, kurulum koşulları ve servis kapsamı yerel ürün sayfaları yayımlandığında netleşebilir.</p>
<p>Bir iklimlendirme sisteminin yalnızca teknik katalog verisiyle seçilmesi de yeterli değil: bina yükü, yalıtım, tesisat, sıcak su ihtiyacı, elektrik altyapısı ve montaj şartları profesyonel keşif gerektirir. Bu haber ürünlerin çalışma yaklaşımını ve şirketin test sınırlarını açıklıyor; belirli bir bina için enerji tasarrufu hesabı veya satın alma önerisi sunmuyor.</p>
<section class="quick-answer"><strong>Kısa cevap: Samsung, CES 2027’de EHS All In One ısı pompasını ve AI kontrollü ticari DVM S2+ sistemini gösterecek.</strong><p>DVM S2+ için belirtilen yüzde 25’e kadar düşük tüketim, Samsung’un belirli donanım ve süreyle yaptığı iç testin sonucu. Türkiye fiyatı ve satış bilgileri açıklanmadı.</p></section>
''',
    },
]

for i, article in enumerate(ARTICLES):
    article["stamp"] = f"2027-01-03T00:{36 + i:02d}:00+03:00"
    image = PUBLIC / article["image"].lstrip("/")
    if not image.is_file():
        raise FileNotFoundError(image)

template = ast.parse((ROOT / "scripts/publish_20270101_playstation_plus_january.py").read_text("utf-8"))
helpers = [node for node in template.body if isinstance(node, ast.FunctionDef) and node.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())

home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
for article in ARTICLES:
    STAMP = article["stamp"]
    page = PUBLIC / article["slug"] / "index.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(make_page(article, home), "utf-8")

print("Prepared", ", ".join(f"https://acartechs.com/{a['slug']}/" for a in ARTICLES))
