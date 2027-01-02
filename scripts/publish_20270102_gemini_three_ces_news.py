"""Publish three Gemini-reviewed, primary-source CES 2027 technology stories."""
from __future__ import annotations

from pathlib import Path
from html import escape
import ast
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2027-01-02T23:20:00+03:00"
DAY = "2 Ocak 2027"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "lg-display-97-inc-oled-panel-ces-2027-parlaklik-iddiasi",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "LG Display, CES 2027’de 97 inç OLED panelini gösterecek: yüzde 140 parlaklık iddiası",
        "description": "LG Display yeni 97 inç OLED TV panelini CES 2027’de sergileyecek. Yüzde 140 parlaklık artışı şirketin önceki nesille karşılaştırması; TV modeli, nit değeri ve fiyat açıklanmadı.",
        "image": "/assets/magazine/lg-display-97-inch-oled-ces-2027.webp",
        "width": 1920, "height": 1155,
        "alt": "LG Display’in CES 2027 öncesi duyurduğu 97 inç OLED panelin fuar tanıtım fotoğrafı",
        "caption": 'Görsel: <a href="https://lgcorp.com/media/release/30921" target="_blank" rel="noopener">LG Display</a>.',
        "aside": [("Duyuruda ne var?", "#announcement"), ("Yüzde 140 neyi ifade ediyor?", "#brightness"), ("Panel ile televizyon farkı", "#panel-tv"), ("Fiyat ve Türkiye satışı", "#availability")],
        "sources": [
            ("LG Display — 97 inç OLED panel duyurusu", "https://lgcorp.com/media/release/30921"),
            ("LG Display — CES 2027 basın duyuruları", "https://www.lgdisplay.com/eng/company/media-center/latest-news"),
        ],
        "body": '''<p><strong>LG Display, 97 inçlik 2027 OLED TV panelini CES 2027’de sergileyeceğini açıkladı. Üretici, önceki nesle kıyasla yüzde 140 parlaklık artışı bildirdi; bu oran LG Display’in kendi karşılaştırması. Duyuruda nit cinsinden tepe parlaklık, nihai televizyon modeli, fiyat veya Türkiye satış tarihi yer almıyor.</strong></p>
<p>Haberin ayrıntısı yalnızca ekranın 97 inç olması değil. LG Display, çok büyük OLED panellerin üretiminde tasarım simülasyonları ve üretim otomasyonunu kullanarak verimliliği artırmaya çalıştığını söylüyor. CES’te gösterilecek panel, bu üretim yaklaşımının tüketiciye dönük olası etkisini tartışmaya açıyor; ancak tek başına daha ucuz bir televizyonun yakında mağazaya geleceğini kanıtlamıyor.</p>
<h2 id="announcement">CES’te panel tanıtılacak, hazır TV modeli değil</h2>
<p>LG Display’in 22 Aralık tarihli duyurusuna göre şirket, yeni 97 inç OLED panelini Las Vegas’taki CES 2027 kapsamında müşterilere gösterecek. Şirket ayrıca iki paneli yan yana bağlayarak çok geniş bir ev sineması kurulumu sergilemeyi planlıyor. Bu kurulum, büyük panellerin bir araya getirilebildiğini gösterecek bir fuar demosu; satılacak tek parça 194 inç televizyon duyurusu değil.</p>
<p>Burada panel üreticisi ile televizyon markasını ayırmak önemli. LG Display, panel geliştiren ve farklı üreticilere tedarik sağlayabilen bir şirket. Duyuruda paneli kullanacak nihai TV markası, model adı, işlemci, işletim sistemi, bağlantı seçenekleri veya ürünün hangi ülkelerde satılacağı belirtilmiyor. Bu nedenle başlığı ve haberi “LG’nin yeni 97 inç TV’si satışa çıkıyor” biçiminde okumak erken olur.</p>
<h2 id="brightness">Yüzde 140 parlaklık iddiası nasıl okunmalı?</h2>
<p>LG Display, yeni panelin parlaklığının önceki nesle göre yüzde 140 arttığını ifade ediyor. Şirket, karşılaştırmanın hangi ölçüm penceresiyle yapıldığını ve bu değerin tam ekran mı, küçük bir HDR alanı mı yoksa başka bir laboratuvar senaryosu mu olduğunu duyurusunda açıklamıyor. Nit değeri, ölçüm koşulları ve test standardı verilmediği için yüzdeyi bağımsız bir karşılaştırma sonucu gibi sunamayız.</p>
<p>OLED’de parlaklık; panelin sürümü, içerik türü, ekrandaki aydınlık alanın büyüklüğü ve görüntü ayarı gibi etkenlerle değişebilir. Üreticinin “önceki nesil” dediği panelin hangi referans model olduğu da açıklanmadan, mevcut televizyonlarla doğrudan performans sıralaması yapmak mümkün değil. CES’te ölçülebilir teknik değerler açıklanırsa iddia daha anlamlı değerlendirilebilir.</p>
<h2 id="panel-tv">Büyük panel, izleme mesafesi ve kurulum hesabını da değiştiriyor</h2>
<p>97 inç ekranın köşegeni yaklaşık 246 santimetre. Bu ölçü, küçük bir odada yalnızca “daha büyük görüntü” değil; duvar genişliği, mobilya düzeni, oturma mesafesi, kapı ve merdivenlerden taşıma, montaj güvenliği gibi pratik konuları da gündeme getiriyor. LG Display paneli LCD panellere kıyasla daha ince ve hafif olarak tanımlıyor; fakat ağırlık, gövde ölçüsü ve kurulum donanımı paylaşılmadığından gerçek taşıma ve montaj kolaylığı henüz hesaplanamaz.</p>
<p>Üretici, tasarım aşamasındaki AX simülasyonlarının deneme-yanılmayı azalttığını; otomasyonun verimi yükseltip kusur oranlarını ve üretim maliyetini düşürmeye yardımcı olduğunu belirtiyor. Bunlar şirketin üretim süreci ve maliyet rekabetçiliği hakkındaki açıklamaları. Nihai televizyonun satış fiyatı yalnızca panel maliyetine bağlı değil: elektronik bileşenler, ürün tasarımı, nakliye, vergi, garanti ve perakende fiyatlaması da toplamı belirliyor.</p>
<h2 id="availability">Satış tarihi ve Türkiye fiyatı henüz yok</h2>
<p>LG Display’in duyurusunda tüketiciye yönelik fiyat, mağazaya çıkış tarihi veya Türkiye’de satış bilgisi bulunmuyor. CES gösterimi, seri üretim bir televizyonun tanıtıldığı ya da satışa hazır olduğu anlamına gelmeyebilir. Üstelik nihai model ve onu pazarlayacak marka da açıklanmış değil.</p>
<p>Bu nedenle satın alma planı yapanların fuar haberlerinde dört ayrıntıyı beklemesi gerekir: panelin ölçüm koşullarıyla birlikte parlaklık değeri, kullanacakları TV markası ve model, ürünün gerçek ağırlık/ölçüleri ve bölgesel fiyat. Acartechs, fuar sırasında açıklanan doğrulanabilir teknik tablo ile pazarlama ifadelerini ayrı aktaracak.</p>
<section class="quick-answer"><strong>Kısa cevap: LG Display, 97 inç OLED TV panelini CES 2027’de sergileyecek; yüzde 140 parlaklık artışı şirketin önceki nesle ilişkin iddiası.</strong><p>Paneli kullanacak nihai televizyon, nit ölçümü, fiyat ve Türkiye satış takvimi henüz açıklanmadı. Fuar demosu satışa hazır TV duyurusu değil.</p></section>''',
    },
    {
        "slug": "agility-robotics-digit-5-ces-2027-prototip-demo",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "Agility Robotics, Digit 5’i CES 2027’de ilk kez halka gösterecek: robot hâlâ prototip",
        "description": "Digit 5’in CES’teki canlı gösterimleri robotun yeni yeteneklerine ilk bakışı sunacak. Agility ürünün prototip olduğunu belirtiyor; erken erişim ve genel satış takvimi şirket hedefi, kesin tarih değil.",
        "image": "/assets/magazine/agility-digit-5-ces-2027.webp",
        "width": 1080, "height": 720,
        "alt": "Agility Robotics’in CES 2027 standı için hazırladığı tasarım görseli; Digit robotları iki yanda sergileniyor",
        "caption": 'Görsel: <a href="https://www.agilityrobotics.com/content/agility-robotics-to-showcase-next-generation-humanoid-robot-digit-5-at-ces-2027" target="_blank" rel="noopener">Agility Robotics</a> fuar standı tasarım görseli.',
        "aside": [("CES’te ne gösterilecek?", "#demo"), ("Digit 5 prototip aşamasında", "#prototype"), ("İş güvenliği neden belirleyici?", "#safety"), ("Erişim takvimi kesin mi?", "#timeline")],
        "sources": [
            ("Agility Robotics — CES 2027 Digit 5 duyurusu", "https://www.agilityrobotics.com/content/agility-robotics-to-showcase-next-generation-humanoid-robot-digit-5-at-ces-2027"),
            ("Agility Robotics — Prototipten seri üretime geçiş planı", "https://www.agilityrobotics.com/content/prototype-to-mass-production"),
        ],
        "body": '''<p><strong>Agility Robotics, Digit 5 insansı robotunu CES 2027’de halka açık alanda ilk kez tanıtıp fuar boyunca canlı gösterimler yapacağını duyurdu. Şirket, sergilenecek makinenin bitmiş ürün değil prototip olduğunu özellikle belirtiyor. Erken müşteri erişimi için 2027’nin ilk yarısı, genel kullanıma sunulma için yıl sonu hedefi veriliyor; bunlar kesinleşmiş teslim tarihleri değil, şirketin planları.</strong></p>
<p>Robot fuarlarında yürüyen bir prototipi görmek, depoda güvenilir biçimde çalıştığını veya fabrikalarda insanlarla güvenli biçimde yan yana görev yapmaya hazır olduğunu tek başına göstermiyor. Digit 5 haberinin asıl izlenmesi gereken tarafı gösterinin kendisinden çok, Agility’nin prototip aşamasını nasıl doğrulama testlerine taşıyacağı ve güvenlik şartlarını hangi kanıtlarla karşılayacağı.</p>
<h2 id="demo">CES gösterisi hangi sorulara cevap verebilir?</h2>
<p>Agility, Digit 5 için fuar süresince canlı demolar planlıyor. Şirket duyurusunda robotun yeni yeteneklerinin ilk kez gösterileceğini söylüyor; hangi görevlerin, kaç tekrar boyunca ve hangi güvenlik düzeniyle sergileneceği ayrıntısı paylaşılmıyor. Ziyaretçiler hareket kabiliyeti ve fuar senaryosundaki görev akışını görebilir; ancak birkaç dakikalık demo uzun süreli dayanıklılık testi yerine geçmez.</p>
<p>Digit 5 daha önce duyurulmuş bir model. Bu CES etkinliğinin önemi, robotun ilk defa kamuya açık fiziksel gösterimi olması. Agility, etkinlikte yöneticilerin katılacağı bir lansman ve güvenlik odaklı panel de düzenleyecek. Panelde robotik, emniyet teknolojileri ve fiziksel yapay zekâ alanından isimler yer alacak. Bu program, şirketin ürünü ticari ölçeğe taşıma iddiasını anlatıyor; bağımsız doğrulama niteliğinde değil.</p>
<h2 id="prototype">Prototip ile müşteriye teslim edilecek ürün arasında ne var?</h2>
<p>Agility’nin kendi üretim yol haritası prototipten sonra EVT (engineering validation test, mühendislik doğrulama testi) ve ardından tasarım doğrulama aşamalarını öngörüyor. Prototip, tasarımın ve temel çalışma fikrinin incelenmesine yarıyor. EVT’de daha fazla üniteyle donanım, yazılım ve dayanıklılık sorunları aranıyor; tasarım doğrulama aşamasında ise ürünü üretim ölçeğine yaklaştıracak son düzenlemeler yapılması hedefleniyor.</p>
<p>Şirket Digit 5’i CES’e prototip olarak götüreceğini, sonraki aşamada güvenilirlik testleri ve farklı çalışma koşullarında doğrulama üzerinde çalışacağını anlatıyor. Bu ayrım önemli: fuarda sergilenen cihazın müşteri sürümüyle aynı donanım, yazılım, güvenlik özellikleri ve üretim kalitesinde olacağı henüz söylenmiyor. Şirketin yol haritasında takvim ve teknik riskler bulunduğu da açıkça belirtiliyor.</p>
<h2 id="safety">Robotu depoda insanın yanında çalıştırmak için gösteri yetmez</h2>
<p>İnsansı robotun iş değeri yalnızca bir kutuyu kaldırabilmesi değil. Aynı görevi farklı yüklerde ve uzun vardiyalarda tekrarlaması, arıza anında güvenli durması, çevresindeki insanı algılaması, görev yazılımının istikrarlı çalışması ve tesise entegre edilebilmesi gerekir. Bu nedenle CES videosunda ya da kısa sahnede düzgün hareket etmesi, üretkenlik veya güvenlik performansı kanıtı sayılmaz.</p>
<p>Agility, Digit 5’in güvenli çalışma ve daha geniş görev çeşitliliği için tasarlandığını söylüyor; bununla birlikte kendi açıklamasında ürün geliştirme, güvenlik hedefleri, üretim kapasitesi ve müşteri programlarının gecikme riski taşıdığını belirtiyor. Şirketin Digit 4 ile ticari ortamlardaki geçmişi, Digit 5’in teknik veya güvenlik sonuçlarını kendiliğinden doğrulamıyor. Her neslin donanım ve yazılımı ayrıca değerlendirilmek zorunda.</p>
<h2 id="timeline">2027 erişim hedefi, kesin lansman tarihi değil</h2>
<p>Agility, Digit 5 için erken erişimin 2027’nin ilk yarısında başlamasını bekliyor, genel bulunabilirliği ise yıl sonuna hedefliyor. Bu takvim şirketin ileriye dönük planı. Ürünün geliştirme ve test aşamaları, güvenlik gereksinimleri, üretim ölçeği ve müşteri sahasına kurulum bu hedefleri etkileyebilir; duyuruda Türkiye’de satılacağı veya burada bir müşteriyle teslimat planlandığı belirtilmiyor.</p>
<p>Şirket ayrıca Digit 5 için daha önce çok yıllı siparişler açıkladığını söylüyor; kendi duyurusunda bunların belirli sözleşme kilometre taşlarının gerçekleşmesine bağlı olduğunu not ediyor. Dolayısıyla sipariş tutarını kesinleşmiş ürün geliri veya teslim edilmiş robot sayısı olarak sunmak doğru olmaz. CES sonrasında test aşaması, müşteri erişim koşulları ve siparişlerin hangi koşullarda teslimata dönüşeceği daha açıklayıcı olacak.</p>
<section class="quick-answer"><strong>Kısa cevap: Digit 5, CES 2027’de canlı gösterilecek; Agility bunun prototip olduğunu söylüyor.</strong><p>2027’nin ilk yarısındaki erken erişim ve yıl sonundaki genel bulunabilirlik şirket hedefi. Fuar demosu, güvenlik, dayanıklılık veya üretim ölçeğinin bağımsız kanıtı değil.</p></section>''',
    },
    {
        "slug": "lg-innotek-robot-kamera-palm-kamera-sensor-ces-2027",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "LG Innotek, CES 2027’de robot kamerası, avuç içi kamerası ve dokunsal el gösterecek",
        "description": "LG Innotek robotlar için kamera, çoklu sensör modülü ve dokunma algılayan el çözümlerini tanıtacak. Bunlar tamamlanmış ev robotları değil, farklı üreticilerin sistemlerine yönelik bileşenler.",
        "image": "/assets/magazine/lg-innotek-physical-ai-ces-2027.webp",
        "width": 1132, "height": 1440,
        "alt": "LG Innotek’in CES 2027 fiziksel yapay zekâ duyurusundaki robot görüş modülü ve robot eli tanıtım görseli",
        "caption": 'Resmî tanıtım görseli: <a href="https://www.prnewswire.com/news-releases/lg-innotek-to-unveil-innovative-solutions-for-the-physical-ai-era-at-ces-2027-302975173.html" target="_blank" rel="noopener">LG Innotek / PR Newswire</a>.',
        "aside": [("Hangi robot parçaları tanıtılacak?", "#parts"), ("Sensör füzyonu ne işe yarıyor?", "#sensing"), ("Robot eli nesneyi nasıl kavrıyor?", "#hand"), ("Tam ürün mü, bileşen mi?", "#scope")],
        "sources": [
            ("LG Innotek — CES 2027 fiziksel AI çözümleri", "https://lgcorp.com/media/release/30944"),
            ("LG Innotek — CES 2027 basın duyurusu", "https://www.prnewswire.com/news-releases/lg-innotek-to-unveil-innovative-solutions-for-the-physical-ai-era-at-ces-2027-302975173.html"),
        ],
        "body": '''<p><strong>LG Innotek, CES 2027’de robotlara yönelik 3 megapiksellik görüş kamerası, insansı robotun avucuna yerleştirilmek üzere tasarlanan küçük bir kamera, birden fazla sensörü birleştiren MVS ve dokunma algılayan robot eli göstereceğini açıkladı. Duyuru tamamlanmış bir LG ev robotu lansmanı değil; robot ve otomobil üreticilerinin sistemlerine girebilecek bileşenlerin sergilenmesi.</strong></p>
<p>Bu ayrım, “fiziksel yapay zekâ” başlığının altındaki ürünleri doğru okumak için gerekli. LG Innotek’in odağı, robotun gövdesini veya tüketiciye satılacak bütün bir makineyi üretmekten ziyade çevresini görmesine, sensör verisini işlemesine ve elini nesneye göre ayarlamasına yardım edebilecek donanımlar. Şirketin duyurusu bu bileşenlerin ne yapmak üzere tasarlandığını açıklıyor; müşteri robotlarında performans sonuçlarını veya seri üretim anlaşmalarını göstermiyor.</p>
<h2 id="parts">Robotun gözü için kamera ve çoklu sensör modülü</h2>
<p>LG Innotek, araç kameralarındaki tecrübesinden geliştirdiğini belirttiği 3 MP robot kamerasını farklı görevlerde kullanılabilecek genel amaçlı bir sensör olarak tanımlıyor. Şirketin verdiği örnek yelpaze geniş alanda gezinmeden daha hassas manipülasyona kadar uzanıyor. Ancak 3 megapiksel sayısı tek başına uzaklık algısı, karanlıkta başarı, tepki süresi veya nesne tanıma doğruluğu hakkında bilgi vermez. Görüş alanı, optik, yazılım ve işlemciyle birlikte değerlendirmek gerekir.</p>
<p>İkinci ürün avuç içine takılmak üzere tasarlanan kompakt kamera modülü. Elin kendi yakın çevresini görebilmesi, parmaklar bir parçaya yaklaşırken robotun kavrama hareketini yönlendirmeye yardımcı olabilir. LG Innotek bu parçayı hassas el hareketleri için bir algılama bileşeni olarak sunuyor; bunun belirli bir robot modelinde üretime girdiği veya bütün manipülasyon görevlerini çözdüğü açıklanmadı.</p>
<p>Robot başında kullanılacak Multimodal Vision Sensor (MVS) ise birden fazla sensörü tek modülde birleştirmeyi ve veriyi gerçek zamanlı birleştirip işlemeyi amaçlıyor. Şirket düşük ve yoğun ışık koşullarında daha güvenilir algılama hedeflediğini belirtiyor. Sensör füzyonu, tek kameranın verisini başka algılayıcılardan gelen bilgiyle birlikte değerlendirmek demek; sonuç, kullanılan sensörler, yazılım ve kalibrasyonun kalitesine bağlı.</p>
<h2 id="sensing">Ham sensör verisini robotun kararıyla karıştırmamak gerek</h2>
<p>Kamera veya MVS çevre hakkında veri sağlar; robotun ne yapacağına karar veren planlama yazılımı, hareket denetimi, işlemci ve görev kuralları ayrıca gerekir. Bir modülün “fiziksel AI” sergisinde bulunması, kendi başına nesneleri insan gibi anladığı ya da her ortamda otonom çalıştığı anlamına gelmiyor.</p>
<p>LG Innotek’in otonom araçlar için tanıttığı Sensor Aggregation Module (SAM) da benzer bir ayrım gerektiriyor. SAM; kamera, radar ve LiDAR verilerini bir araya getirip ön işlemeyi hedefliyor. Şirket bunun ana bilgisayarın üzerindeki işlem yükünü azaltmaya ve araçtaki elektronik kontrol üniteleri ile kablo düzenini sadeleştirmeye yardımcı olabileceğini söylüyor. Bu modül robot gözü değil, araç sensör verisi için ayrı bir çözüm.</p>
<h2 id="hand">Dokunsal robot eli neden önemli?</h2>
<p>LG Innotek’in tanıtacağı robot elinde mikro aktüatörler ve dokunsal algılama algoritmaları bulunduğu belirtiliyor. Şirket, elin nesnenin boyut ve biçimine göre kavrama kuvvetini ayarlamasını amaçlıyor. Bu yaklaşım, yalnızca kamerayla nesnenin yerini bulmaktan farklı: kavrama sırasında temas bilgisini kullanmak, kaymayı veya gereğinden fazla sıkmayı azaltmak için işe yarayabilir.</p>
<p>Fakat duyuruda parmak sayısı, kavrama kuvveti aralığı, tutabildiği nesneler, görev süresi veya bağımsız test sonucu paylaşılmıyor. “İnsan eli kadar hassas” gibi bir sonuç çıkarmak için veri yok. Bir ürün demosu, farklı yüzey ve ağırlıktaki nesnelerde tekrar edilebilirlik ile güvenilirliği ölçen testlerin yerini tutmaz.</p>
<h2 id="scope">LG Innotek’in rolü ve açık kalan ticari sorular</h2>
<p>LG Innotek, CES 2027’de yaklaşık 40 fiziksel AI ürünü sergileyeceğini ve otomobil tarafında sensörlerle donatılmış bir demo aracı çalıştıracağını söylüyor. Şirketin bu ürün grubunda sensör, bağlantı ve kenar bilişim bileşenleri öne çıkıyor. Duyuruda robot parçalarını kullanacak belirli bir tüketici robotu, sipariş hacmi, üretim takvimi, fiyat veya Türkiye’de satış planı açıklanmadı.</p>
<p>Robot üreticileri açısından fuarda sorulması gerekenler; modüllerin boyut ve enerji tüketimi, farklı işlemcilerle uyumu, sürücü ve yazılım arayüzleri, güvenlik ve kalibrasyon gereksinimleri ile seri üretim durumudur. Bu bilgiler olmadan bileşenlerin hangi ticari robotlara ne zaman gireceğini söylemek mümkün değil. CES duyurusu, LG Innotek’in bu alandaki ürün yönünü gösteriyor; doğrulanmış bir müşteri ürünü listesi sunmuyor.</p>
<section class="quick-answer"><strong>Kısa cevap: LG Innotek, CES 2027’de robotlara yönelik kamera, MVS ve dokunma algılayan robot eli gibi bileşenleri tanıtacak.</strong><p>Bunlar tamamlanmış ev robotları değil. Gerçek kullanım performansı, hangi üreticilerin ürünleri benimseyeceği ve seri üretim/takvim bilgileri henüz açıklanmadı.</p></section>''',
    },
]

ARTICLES = sorted(ARTICLES, key=lambda article: [
    "agility-robotics-digit-5-ces-2027-prototip-demo",
    "lg-display-97-inc-oled-panel-ces-2027-parlaklik-iddiasi",
    "lg-innotek-robot-kamera-palm-kamera-sensor-ces-2027",
].index(article["slug"]))

for minute, article in enumerate(ARTICLES):
    article["stamp"] = f"2027-01-02T23:{20 + minute:02d}:00+03:00"

template = ast.parse((ROOT / "scripts/publish_20261228_gemini_five_news.py").read_text("utf-8"))
helpers = [node for node in template.body if isinstance(node, ast.FunctionDef) and node.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())

for article in ARTICLES:
    image_path = PUBLIC / article["image"].lstrip("/")
    if not image_path.is_file():
        raise FileNotFoundError(image_path)

paths = [PUBLIC / "index.html", PUBLIC / "haberler" / "index.html", PUBLIC / "teknoloji" / "index.html"]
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
    raise RuntimeError("Expected at least three homepage carousel slides")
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
