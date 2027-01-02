"""Publish three Gemini-reviewed, source-led Acartechs stories."""
from __future__ import annotations

from pathlib import Path
from html import escape
import ast
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
DAY = "3 Ocak 2027"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "new-york-raise-act-yapay-zeka-guvenlik-yasasi-kimi-kapsiyor",
        "category": "yapay-zeka", "label": "Yapay Zekâ",
        "title": "New York’un RAISE Act yasası yürürlüğe girdi: Hangi yapay zekâ şirketleri kapsama giriyor?",
        "description": "1 Ocak’ta yürürlüğe giren RAISE Act, her sohbet botuna değil; kanundaki hesaplama eşiğini aşan temel model geliştiricilerine ve 500 milyon doların üzerindeki büyük geliştiricilere yönelik. Yasa güvenlik çerçevesi, şeffaflık ve olay bildirimi şartları getiriyor.",
        "image": "/assets/magazine/new-york-raise-act-ai-safety-2027.png", "width": 1200, "height": 675,
        "alt": "New York Eyaleti Başsavcılığı ve Letitia James adına kullanılan resmî kurumsal görsel",
        "caption": 'Görsel: <a href="https://ag.ny.gov/press-release/2026/attorney-general-james-announces-creation-ai-safety-standards-enforcement-and" target="_blank" rel="noopener">New York Eyaleti Başsavcılığı</a>.',
        "aside": [("Yasa ne zaman yürürlüğe girdi?", "#effective"), ("Hangi geliştiriciler kapsama giriyor?", "#scope"), ("Şirketlerden ne isteniyor?", "#duties"), ("Olay bildirimi ve cezalar", "#reporting")],
        "sources": [
            ("New York State Senate — S.8828, RAISE Act metni", "https://www.nysenate.gov/legislation/bills/2025/S8828"),
            ("New York Eyaleti Başsavcılığı — RAISE Act yürürlük tarihi ve uygulama birimi", "https://ag.ny.gov/press-release/2026/attorney-general-james-announces-creation-ai-safety-standards-enforcement-and"),
        ],
        "body": '''
<p><strong>New York’un RAISE Act adlı yapay zekâ güvenliği ve şeffaflık yasası 1 Ocak 2027’de yürürlüğe girdi. Yasa, tüketicilerin kullandığı her yapay zekâ uygulamasına yeni bir yükümlülük getirmiyor: kapsam, kanunda tanımlanan büyük temel model geliştiricileri ile New York’ta geliştirilen, dağıtılan ya da işletilen frontier modellerle sınırlı. Düzenleme şirketlerden risk yönetimi çerçevesi, belirli model açıklamaları ve kritik güvenlik olaylarını bildirmelerini istiyor.</strong></p>
<p>RAISE, “Responsible AI Safety and Education” adının kısaltması. New York Eyalet Başsavcılığı, kanunu uygulamak için 2026’da ASSET adlı bir birim kurduğunu duyurmuştu. Bu birim, yalnızca bu yasaya değil eyaletin diğer yapay zekâ ve çevrimiçi güvenlik kurallarına da teknik ve hukuki destek verecek. Yasanın yürürlüğe girmesi, tüm sohbet botlarının denetime alındığı ya da eyaletteki kullanıcıların hizmetlere erişiminin değiştiği anlamına gelmiyor.</p>
<h2 id="effective">1 Ocak tarihi neyi değiştirdi?</h2>
<p>New York Senatosu’nun S.8828 metni, daha önce kabul edilen RAISE Act’in yürürlük tarihini 1 Ocak 2027 olarak düzenliyor. Yasayla kurulan çerçeve, büyük geliştiricilerden modellerinin oluşturabileceği ağır riskleri nasıl belirleyip azaltacaklarını yazılı hale getirmelerini istiyor. Şirketin güvenlik politikasının yayımlanması, uygulanması ve düzenli gözden geçirilmesi artık yalnızca gönüllü bir iyi uygulama olarak bırakılmıyor.</p>
<p>Yasa “felaket riski” kavramını da belirli bir eşiğe bağlıyor: tek bir olayda 50’den fazla kişinin ölümüne veya ağır yaralanmasına ya da 1 milyar doların üzerinde maddi zarara yol açabilecek öngörülebilir ve kayda değer risk. Metinde kimyasal, biyolojik, radyolojik veya nükleer silah geliştirmeye uzman düzeyinde yardım, ciddi siber saldırı, kontrol dışına çıkma ve geliştirici ya da kullanıcı denetiminden kaçma gibi örnekler yer alıyor. Bu tanım, her hatalı yanıtın veya sıradan yazılım kusurunun bu sınıfa girdiği şeklinde okunmamalı.</p>
<h2 id="scope">Eşik: modelin eğitim hesabı ve geliştiricinin geliri</h2>
<p>Kanun “frontier model”i geniş veriyle eğitilmiş, farklı görevlerde kullanılabilen bir temel model olarak tanımlıyor ve eğitim için 10<sup>26</sup>’dan fazla tamsayı veya kayan nokta işlemi yapılmış olmasını arıyor. Hesaba, ilk eğitim çalışmasının yanında model üzerinde yapılan bazı ince ayar ve pekiştirmeli öğrenme işlemleri de dahil ediliyor. Eşik, her bir modelin pazarlama adından veya kullanıcının abonelik türünden anlaşılabilecek bir ölçü değil.</p>
<p>Yasanın özel olarak “büyük frontier geliştirici” dediği şirket, bağlı kuruluşlarıyla birlikte önceki takvim yılında 500 milyon doların üzerinde yıllık brüt gelir elde eden frontier model geliştiricisi. Bunun yanında ilgili modelin New York’ta kısmen veya tamamen geliştirilmesi, kullanıma sunulması ya da işletilmesi gerekiyor. Dolayısıyla “New York bütün yapay zekâ şirketlerine güvenlik yasası getirdi” özeti kapsamı olduğundan geniş gösterir.</p>
<h2 id="duties">Büyük geliştiricilerden hangi açıklamalar bekleniyor?</h2>
<p>Büyük frontier geliştiricileri, risk eşiklerini nasıl belirlediklerini, test ve azaltım yöntemlerini, bağımsız değerlendiricilerden yararlanma biçimlerini ve yayımlanmamış model ağırlıklarını nasıl koruduklarını anlatan bir AI güvenlik çerçevesi hazırlayıp yayımlamalı. Çerçevenin en az yılda bir incelenmesi gerekiyor; önemli değişiklikler de gerekçesiyle birlikte 30 gün içinde yayımlanmalı.</p>
<p>Yeni bir frontier model kullanıma sunulmadan önce geliştiricinin web sitesinde bir şeffaflık raporu bulunmalı. Raporda modelin çıkış tarihi, desteklenen diller ve çıktı türleri, amaçlanan kullanım ve genel kullanım kısıtları gibi bilgiler yer alıyor. Büyük geliştiriciler ayrıca risk değerlendirmelerinin ve sonuçlarının özetini, üçüncü tarafların katılımını ve çerçeveye uyum için attıkları adımları da açıklamalı. Yasa, bazı ticari sırlar ve güvenlik ayrıntıları için sınırlı redaksiyona izin veriyor.</p>
<h2 id="reporting">Kritik olaylar için 72 saatlik bildirim kuralı</h2>
<p>Frontier model geliştiricisi, kanunda tanımlanan kritik bir güvenlik olayının gerçekleştiğini belirledikten veya böyle bir olayın olduğuna makul biçimde inanmasını sağlayacak bilgileri öğrendikten sonra 72 saat içinde eyaletin ilgili birimine bildirim yapmalı. Olay ölüm veya ciddi fiziksel yaralanma açısından yakın bir tehlike yaratıyorsa, uygun kamu güvenliği ya da kolluk makamına 24 saat içinde açıklama şartı da var. Bu süreleri, her güvenlik açığı veya her üretken yapay zekâ hatası için otomatik başlayan genel bir bildirim zorunluluğu gibi yorumlamak doğru değil; yasa belirli olay tanımlarına dayanıyor.</p>
<p>Yasa ihlallerinde başsavcının açabileceği hukuk davasında ilk ihlal için 1 milyon dolara, sonraki ihlaller için her birinde 3 milyon dolara kadar medeni para cezası öngörülüyor. Bunlar kanundaki üst sınırlar; her olayda otomatik olarak uygulanacak sabit cezalar değil. Ayrıca metin, bu yasa kapsamında bireylere özel bir dava açma hakkı yaratmadığını açıkça belirtiyor.</p>
<h2>Türkiye’deki kullanıcılar için ne anlama geliyor?</h2>
<p>RAISE Act, Türkiye’deki KVKK’yı değiştirmiyor ve tek başına Türkiye’deki yapay zekâ kullanıcılarına yeni bir tüketici başvuru yolu oluşturmuyor. Önemi, büyük model geliştiricileri için güvenlik değerlendirmelerini, model kartlarını ve olay raporlamasını daha görünür ve denetlenebilir kılma yönündeki ABD eyalet düzenlemelerinden biri olması. Şirketlerin raporları zaman içinde nasıl yayımladığı, yasanın pratik etkisini değerlendirmek için izlenmesi gereken sonraki adım.</p>
<p>Bu haber yürürlük tarihini ve metindeki temel şartları açıklıyor; hangi şirketin hangi model için hangi yükümlülüğü yerine getirdiği konusunda bir uyum denetimi sunmuyor. Böyle bir sonuca varmak için geliştiricilerin yayımladığı güvenlik çerçevelerini ve eyaletin uygulama yönergelerini ayrıca incelemek gerekir.</p>
<section class="quick-answer"><strong>Kısa cevap: New York’un RAISE Act yasası 1 Ocak 2027’de yürürlüğe girdi; kapsamı, New York bağlantısı bulunan ve kanundaki hesaplama eşiğini aşan frontier modellerin geliştiricileriyle sınırlı.</strong><p>500 milyon doların üzerindeki yıllık gelire sahip büyük geliştiriciler için ek güvenlik çerçevesi ve raporlama şartları var. Her yapay zekâ uygulaması ya da sohbet botu bu tanıma otomatik olarak girmiyor.</p></section>
''',
    },
    {
        "slug": "bmw-elektrikli-m3-ces-2027-850-hp-650-km-on-degerler",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "BMW elektrikli M3’ü CES 2027’de tanıtacak: 850 hp ve 650 km menzil ön değerleri",
        "description": "BMW’nin açıklamasına göre dört motorlu yeni M3 yaklaşık 850 hp, 1.200 Nm ve 100 kWh’ı aşan batarya taşıyacak. Yaklaşık 650 km WLTP menzili ön değer; seri üretim tarihi, fiyat ve Türkiye planı açıklanmadı.",
        "image": "/assets/magazine/bmw-electric-m3-ces-2027.jpg", "width": 1770, "height": 1000,
        "alt": "BMW’nin Miramas test sürüşünde görüntülenen kamuflajlı elektrikli M3 prototipi",
        "caption": 'Görsel: <a href="https://newsroom.bmwgroup.com/global/ces-2027-world-premiere-of-the-new-bmw-m3/" target="_blank" rel="noopener">BMW Group</a>. BMW’nin Kasım 2026’daki ön sürüş çalışmasından kamuflajlı prototip.',
        "aside": [("CES’te ne açıklanacak?", "#premiere"), ("Dört motorlu aktarma", "#drive"), ("Menzil ve şarj değerleri", "#battery"), ("Ön değerleri nasıl okumalı?", "#context")],
        "sources": [
            ("BMW Group PressClub — CES 2027 elektrikli BMW M3 dünya prömiyeri", "https://newsroom.bmwgroup.com/global/ces-2027-world-premiere-of-the-new-bmw-m3/"),
        ],
        "body": '''
<p><strong>BMW, yeni ve tamamen elektrikli M3’ün dünya prömiyerini 6 Ocak’ta CES 2027’de yapacağını duyurdu. Şirketin paylaştığı ön teknik değerler yaklaşık 625 kW (850 hp) güç, 1.200 Nm tork, 100 kWh’ın üzerinde batarya ve WLTP döngüsünde yaklaşık 650 kilometre menzil. BMW bunları kesin homologasyon sonuçları değil, ön değerler olarak nitelendiriyor; fiyat, seri üretim takvimi ve Türkiye satış bilgisi açıklanmış değil.</strong></p>
<p>Tanıtımın teknoloji tarafındaki önemli noktası, M3’ün yüksek performanslı elektrikli aktarma sistemiyle Neue Klasse altyapısını birleştirmesi. BMW, otomobilde her teker için bir elektrik motoru bulunduğunu; motorların ön ve arka aksta iki elektrikli spor tahrik ünitesi içinde düzenlendiğini söylüyor. CES’teki sunumun yalnızca otomobilin görünüşünü değil, aktarma yaklaşımını ve dijital kokpiti de anlatması bekleniyor.</p>
<h2 id="premiere">CES’te prototipten seri ürüne geçiş için daha fazla bilgi gelecek</h2>
<p>BMW Group’un planına göre basın toplantısı 6 Ocak saat 07.15’te Las Vegas’ta başlayacak. Şirketin geliştirme, BMW M ve tasarım yöneticileri otomobilin geliştirme süreci, aktarma konsepti ve tasarımına ilişkin bilgi verecek. Fuar ziyaretçileri 6–9 Ocak arasında BMW standındaki gösterimlerde aracı görebilecek; BMW ayrıca yolcu sürüşü deneyimleri için kayıt açacağını belirtiyor.</p>
<p>BMW’nin yayımladığı kamuflajlı prototip fotoğrafı, otomobilin test ve geliştirme aşamasında olduğuna dair bağlam sağlıyor. CES’te dünya prömiyeri yapılacak olması, tüm pazarlar için satışın aynı gün başlayacağı veya bu teknik değerlerin nihai üretim otomobilinde değişmeden kalacağı anlamına gelmiyor. Markanın seri üretim ve sipariş takvimi için ayrı açıklama yapması gerekiyor.</p>
<h2 id="drive">Dört motor ve teker bazında tork kontrolü</h2>
<p>BMW’nin açıklamasındaki düzen, her tekerleğe ayrı bir elektrik motoru yerleştiriyor. Dört motor, aks başına bir adet olmak üzere iki elektrikli tahrik ünitesine yerleştirilmiş. Şirket, Heart of Joy ve M Dynamic Performance Control sistemlerinin hızlanma ve yavaşlama sırasında tekerlek başına tork kontrolünü birleştirdiğini söylüyor. Buradaki teknik hedef, gücü dört teker arasında sürüş koşullarına göre yönetmek ve frenleme sırasında enerji geri kazanımını sürüş kontrolüyle birlikte ele almak.</p>
<p>Sürücü, BMW’ye göre altı dinamik kademe arasında geçiş yapabilecek; bazı modlarda kademe otomatik seçilecek, bazı durumlarda vites kulakçıklarıyla yönetilebilecek. M eSound adı verilen özel ses tasarımı da tahrik sisteminin güç üretimine eşlik edecek. Bu bileşenler, elektrikli araçta yalnızca hızlanma sayıları değil, sürücünün aracı nasıl hissettiği üzerine bir M karakteri oluşturma girişimi.</p>
<p>Ancak şirketin aktardığı mimari ve hedefler, direksiyon başında yapılmış bağımsız sürüş değerlendirmesi değil. Yol tutuş, fren performansı, termal dayanım, batarya ağırlığı ve pistteki tekrar edilebilirlik gibi başlıkları gerçek üretim örneğini test etmeden doğrulamak mümkün değil.</p>
<h2 id="battery">850 hp ve 650 kilometre ne kadar kesin?</h2>
<p>BMW, sistem gücünü yaklaşık 625 kW veya 850 hp, toplam torku 1.200 Nm olarak veriyor. M modeline özel yüksek voltajlı bataryanın kapasitesi 100 kWh’ın üzerinde ve mimarisi 800 volt BMW Gen6 teknolojisine dayanıyor. Şirket, hızlı şarj tepe gücünü yaklaşık 420 kW; yavaşlama sırasındaki enerji geri kazanımını ise yaklaşık 540 kW’a kadar açıklıyor. Bu değerler şirketin teknik duyurusundan geliyor ve nihai üretim verileri olarak teyit edilmiş değil.</p>
<p>Menzil için BMW’nin ön tahmini WLTP döngüsünde yaklaşık 650 km, ABD EPA ölçümünde yaklaşık 300 mil. WLTP ve EPA farklı test prosedürleri kullandığından iki rakamı doğrudan aynı ölçekteki sonuçlar gibi karşılaştırmamak gerekir. Gerçek kullanımda sıcaklık, hız, lastik, yol profili ve sürüş biçimi menzili değiştirir; BMW’nin bu değerleri yol testinde doğrulanmış bağımsız sonuçlar değil.</p>
<p>420 kW’lık tepe şarj gücü de tek başına “batarya şu kadar dakikada dolar” hesabı yaptırmaz. Şarj süresi için şarj eğrisi, başlangıç ve bitiş doluluk aralığı, batarya sıcaklığı ve uyumlu istasyon koşulları gerekir. Şirket duyurusunda bu parametrelerle bir yüzde-10’dan yüzde-80’e süre açıklanmıyor.</p>
<h2 id="context">Elektrikli M3 haberini nasıl okumalı?</h2>
<p>Bu duyuru performans otomobilinin tamamen elektrikli bir nesle geçişini ve BMW’nin bunu CES gibi tüketici teknolojisi odaklı bir fuarda sunmasını gösteriyor. Ürün haberindeki rakamların önemli bir bölümü henüz ön değer; fiyat, ağırlık, donanım paketleri ve bölgesel erişim bilinmiyor. Ayrıca menzil için verilen üretici tahmini, gerçek yol menzili garantisi değil.</p>
<p>BMW, fuarda otomobilin yanında yeni kokpit deneyimini canlandıran M Experience Simulator’ı da sergileyecek. Simülatörde bazı seri üretim bileşenlerinin yer alacağını belirtiyor; bu da CES sunumunun donanım kadar arayüz ve sürüş deneyimine odaklanacağını düşündürüyor. Ancak seri otomobilin son tasarımı, yazılım özellikleri ve üretim takvimi için 6 Ocak’taki tanıtımdan gelecek ek teknik ayrıntılar beklenmeli.</p>
<section class="quick-answer"><strong>Kısa cevap: BMW, tamamen elektrikli yeni M3’ü CES 2027’de 6 Ocak’ta tanıtacak; 850 hp ve yaklaşık 650 km WLTP menzili şirketin ön değerleri.</strong><p>Dört motor, 100 kWh üzeri batarya ve 800 volt mimari duyuruda yer alıyor. Nihai performans, fiyat, seri üretim ve Türkiye satış takvimi henüz açıklanmadı.</p></section>
''',
    },
    {
        "slug": "reolink-ces-2027-custom-ai-detection-foldcam-argus",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "Reolink, CES 2027’de abonesiz AI algılama ve katlanabilir kamera ön izlemesi yapacak",
        "description": "Şirket, Custom AI Detection, FoldCam ve güneş panelli yeni Argus kamerasını fuarda gösterecek. Model uyumluluğu, görüntü çözünürlüğü, fiyat ve Türkiye satış planı henüz açıklanmadı.",
        "image": "/assets/magazine/reolink-ces-2027-custom-ai-foldcam.png", "width": 650, "height": 400,
        "alt": "Reolink’in CES 2027 için yayımladığı akıllı güvenlik kamerası duyuru görseli",
        "caption": 'Görsel: <a href="https://reolink.com/blog/news/reolink-ces/" target="_blank" rel="noopener">Reolink</a>. Şirketin CES 2027 duyuru görseli.',
        "aside": [("Custom AI Detection ne yapacak?", "#detection"), ("FoldCam ve Argus", "#cameras"), ("Ücretsiz ifadesinin sınırı", "#subscription"), ("Alıcıların beklemesi gerekenler", "#buyer")],
        "sources": [
            ("Reolink — CES 2027 ürün ve özellik ön izlemesi", "https://reolink.com/blog/news/reolink-ces/"),
        ],
        "body": '''
<p><strong>Reolink, 6–9 Ocak tarihlerinde düzenlenecek CES 2027’de Custom AI Detection adlı özelleştirilebilir algılama özelliğini, katlanabilir FoldCam güvenlik kamerasını ve güneş paneli entegre yeni bir Argus modelini ön izleyeceğini açıkladı. Şirket, bazı uyumlu cihazlarda AI özelliklerinin abonelik ücreti olmadan çalışacağını söylüyor; hangi modellerin destekleneceği, ürünlerin fiyatı ve Türkiye’ye gelip gelmeyeceği ise henüz belli değil.</strong></p>
<p>Duyurudaki fikir, hareket algılandığında yalnızca “kişi” veya “araç” gibi hazır sınıflar seçmek yerine kullanıcının kendi izlemek istediği durumu tanımlaması. Reolink’in verdiği örnek, kapının açık kalması. Bu yaklaşım yanlış bildirimleri azaltabilir; ancak şirket, algılamanın hangi kamera ve işlemci üzerinde çalışacağını ya da gerçek koşullarda ne kadar güvenilir olduğunu açıklamadı.</p>
<h2 id="detection">Özelleştirilebilir algılama, kamera neyi izleyeceğini anlayacak demek mi?</h2>
<p>Reolink, Custom AI Detection’ı kullanıcıların kameraya neyi tanımasını istediklerini tarif edebileceği ve o duruma özel uyarı alabileceği bir özellik olarak tanımlıyor. Şirketin örneğinde, kapının açık kalması gibi bir olay için bildirim istenebiliyor. Bu, sabit kişi/araç/hayvan etiketlerinden daha esnek bir alarm mantığına işaret ediyor; fakat duyuruda dil modeli, komut biçimi, desteklenen sahne sayısı veya sınıflandırma doğruluğu gibi teknik ayrıntılar yer almıyor.</p>
<p>Akıllı kamera uyarılarında önemli ölçüt, yalnızca yeni kategorileri algılayabilmek değil; yanlış alarmı, kaçırılan olayı ve gecikmeyi de kontrol altında tutmak. Yağmur, gölge, hareket eden bitkiler veya kamera açısındaki değişiklikler gerçek evlerde algılamayı etkileyebilir. Reolink henüz bağımsız bir test sonucu sunmadığı için “yanlış alarmları ortadan kaldırıyor” gibi bir iddia çıkarılamaz.</p>
<p>Şirket ayrıca güvenlik sistemiyle doğal dille etkileşim kurmaya yönelik yeni bir teknolojiyi ön izleyeceğini belirtiyor. Bu işlevin tam olarak hangi komutları kabul edeceği, kayıtları arayıp aramayacağı, sesin buluta gönderilip gönderilmeyeceği ve hangi dillerin destekleneceği açıklanmadı. Özelliğin kapsamı CES’teki gösterim ve sonraki ürün belgeleriyle netleşebilir.</p>
<h2 id="cameras">FoldCam ve yeni Argus: tasarım farklı, teknik bilgiler henüz az</h2>
<p>FoldCam adı verilen ürün, görüş açısının farklı izleme senaryolarına göre ayarlanmasını sağlayan katlanabilir ve taşınabilir bir kamera olarak tanıtılıyor. Reolink bunu seyahat, geçici kiralık ev, şantiye veya kısa süreli izleme gibi sabit duvar montajının uygun olmadığı durumlara konumlandırıyor. Buna karşın duyuruda kameranın boyutu, çözünürlüğü, pil kapasitesi, kayıt yöntemi, suya dayanıklılığı ya da katlanma mekanizmasının dayanım ömrü verilmedi.</p>
<p>Yeni nesil kablosuz Argus kamerasında geniş açılı görüntüleme, daha uzun pil ömrü ve dahili SolarEase güneş paneli bulunacağı açıklanıyor. Şirket, az miktarda günlük güneş ışığıyla kesintisiz izlemeyi sürdürebileceğini söylüyor. Bu ifade kullanım koşullarına bağlı bir üretici beyanı; güneşlenme süresi, mevsim, kurulum yönü, kayıt yoğunluğu ve gece görüşü enerji tüketimi sonucu değiştirebilir. Dolayısıyla “şarj gerektirmiyor” veya “her yerde sürekli çalışıyor” diye kesinleştirmek için veri yok.</p>
<h2 id="subscription">“Aboneliksiz” ifadesi tüm hizmetlerin ücretsiz olduğu anlamına gelmiyor</h2>
<p>Reolink, uyumlu cihazlarda bazı akıllı özelliklerin abonelik ücreti olmadan çalışacağını bildiriyor. Duyuru, mevcut tüm kamera modellerinde bütün AI işlevlerinin sınırsız ve ücretsiz olacağını söylemiyor. Video arşivleme, uzaktan erişim, cihaz sayısı, gelişmiş bildirimler veya üçüncü taraf depolama gibi olası hizmetlerin ücret koşulları için ürün bazlı ayrıntı gerekir. Şirket henüz kapsamlı bir uyumluluk tablosu yayımlamadığından alıcıların mevcut kamerasında özelliğin çalışacağını varsaymaması gerekir.</p>
<p>Yerel AI işleme olarak tanımlanan özelliklerde de “yerel” ifadesinin hangi görevleri kapsadığını ürün belgelerinden kontrol etmek önemli. Kamera sınıflandırmayı cihazda yapabilirken uygulama hesabı, uzaktan görüntüleme veya bildirim iletimi yine ağ bağlantısı ve bulut altyapısı kullanabilir. Reolink’in ön duyurusunda veri saklama, şifreleme, paylaşım ve uzaktan erişim seçenekleri ürün bazında açıklanmıyor.</p>
<h2 id="buyer">Satın alma öncesinde hangi bilgiler açıklanmalı?</h2>
<p>CES ön izlemesi, satışa çıkmış ve test edilmiş ürün incelemesi değil. Karar vermeden önce her model için çözünürlük, görüş açısı, gece görüntüsü, pil/güneş paneli performansı, yerel depolama desteği, abonelik kapsamı ve yazılım güncelleme süresi gibi bilgileri beklemek gerekir. Güvenlik kamerası seçerken cihazın yalnızca ev ağına değil, üreticinin hesap ve bulut hizmetlerine nasıl bağlandığını da incelemek gerekir.</p>
<p>Reolink standında Custom AI Detection’ın gerçek bir sahnede nasıl çalıştığını görmek, pazarlama açıklamasından daha anlamlı olacak: eşik ne kadar kolay kuruluyor, ışık değişince alarm davranışı nasıl, kullanıcının tarif ettiği olay nerede işleniyor ve kayıtlar nerede saklanıyor? Şirket bu test sorularını yanıtlayan teknik belgeler veya ürün sayfaları yayımlarsa haber güncellenebilir. Şimdilik kesin olan, üç ürün/özelliğin fuarda sergileneceği ve ayrıntıların tamamının paylaşılmamış olması.</p>
<section class="quick-answer"><strong>Kısa cevap: Reolink, CES 2027’de özel AI algılama, katlanabilir FoldCam ve güneş panelli yeni Argus kamerasını gösterecek.</strong><p>“Abonesiz” desteğin hangi modellere ve özelliklere uygulanacağı, ürün fiyatları ve Türkiye satış planı açıklanmadı. CES ön gösterimi, bağımsız test veya satış duyurusu değil.</p></section>
''',
    },
]

if len(ARTICLES) != 3:
    raise RuntimeError("Exactly three stories are expected")
for minute, article in enumerate(ARTICLES):
    article["stamp"] = f"2027-01-03T00:{10 + minute:02d}:00+03:00"

template = ast.parse((ROOT / "scripts/publish_20261228_gemini_five_news.py").read_text("utf-8"))
helpers = [node for node in template.body if isinstance(node, ast.FunctionDef) and node.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())

paths = [PUBLIC / "index.html", PUBLIC / "haberler" / "index.html", PUBLIC / "teknoloji" / "index.html", PUBLIC / "yapay-zeka" / "index.html"]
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
    category_path = PUBLIC / article["category"] / "index.html"
    for path in dict.fromkeys([PUBLIC / "index.html", PUBLIC / "haberler" / "index.html", category_path]):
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
print("Added three original stories to article pages, homepage, archive, category feeds, carousel, ticker and sitemap.")
