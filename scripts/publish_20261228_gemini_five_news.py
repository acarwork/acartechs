"""Publish five source-led Acartechs stories reviewed with Gemini."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
DAY = "28 Aralık 2026"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "whatsapp-uc-uca-sifrelemede-kuantum-sonrasi-koruma",
        "category": "mobil", "label": "Mobil",
        "title": "WhatsApp, bire bir sohbetlerde kuantum sonrası korumayı dağıtmaya başladı",
        "description": "Meta, WhatsApp’ın uçtan uca şifrelemesine hibrit kuantum sonrası koruma eklemeye başladı. İlk kapsam mobil ve web’de bire bir mesajlar; diğer yüzeyler için 2027’nin ilk yarısı hedefleniyor.",
        "image": "/assets/magazine/whatsapp-pqc-meta.png", "width": 2048, "height": 1152,
        "alt": "Meta’nın kuantum sonrası kriptografi geçişini anlatan resmî güvenlik görseli",
        "caption": 'Görsel: <a href="https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/" target="_blank" rel="noopener">Meta Engineering</a>. Şirketin geçiş duyurusundan.',
        "aside": [("Ne değişiyor?", "#what-changes"), ("Hibrit koruma ne demek?", "#hybrid"), ("Hangi sohbetlerde başlıyor?", "#rollout"), ("Kullanıcı ne yapmalı?", "#users")],
        "sources": [("Meta Engineering — post-quantum cryptography migration", "https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/")],
        "body": '''
<p><strong>Meta, WhatsApp’ta uçtan uca şifrelemeye kuantum sonrası kriptografi içeren hibrit korumayı dağıtmaya başladığını açıkladı. İlk aşama mobil uygulama ve web’de bire bir mesajları kapsıyor; şirket diğer yüzey ve platformları 2027’nin ilk yarısında izleyen aşamalara eklemeyi planlıyor. Duyuru, bugün bütün sohbetlerin yeni sisteme geçtiği ya da mevcut şifrelemenin kırıldığı anlamına gelmiyor.</strong></p>
<p>Bu çalışma, yeterince güçlü bir kuantum bilgisayarın ileride bazı klasik açık anahtarlı kriptografi yöntemlerini etkileyebileceği varsayımına dayanıyor. Meta’nın sözünü ettiği yakın dönem gelişmeler ise AI destekli kriptanaliz araştırmalarının mevcut sistemlerin güvenlik payı üzerindeki değerlendirmeleri. Şirket, bunun şu anda yaygın şifrelemeyi kırabilen bir saldırı bulunduğunu göstermediğini özellikle belirtiyor.</p>
<h2 id="what-changes">WhatsApp’ta ne değişiyor?</h2>
<p>Meta’nın açıklamasına göre WhatsApp uygulamaları ile mesajlaşma sunucuları arasındaki bağlantı, taşıma katmanında zaten hibrit kuantum sonrası koruma kullanıyor. Yeni aşama, mesajın uçtan uca şifrelenmesine odaklanıyor. Böylece yalnızca sunucuya giden ağ bağlantısı değil, gönderen ile alıcı arasındaki mesaj koruması da geçiş planına dahil ediliyor.</p>
<p>Şirket, güncellemenin hangi kullanıcıya hangi gün ulaşacağını veya tüm hesapların yeni korumayı nasıl göreceğini açıklamadı. Duyuruda WhatsApp’a özel kullanılan algoritmaların adı da verilmedi. Bu nedenle belirli bir şifreleme standardı, hesap ayarı ya da güncelleme ekranı hakkında kesin konuşmak doğru olmaz.</p>
<h2 id="hybrid">Hibrit koruma neden kullanılıyor?</h2>
<p>Hibrit yaklaşım, klasik ve kuantum sonrası yöntemleri birlikte kullanarak tek bir algoritmaya bağımlılığı azaltmayı hedefliyor. Meta, yeni yapıların gözden geçirilmiş ve standartlaştırılmış yöntemlere dayanacağını, geçişin aşamalı ilerleyeceğini söylüyor. Bu, bir algoritmanın zayıfladığı anlaşılırsa sistemin tamamını baştan kurmadan bileşenleri değiştirebilme esnekliği de sağlıyor.</p>
<p>Şirketin “şimdi topla, sonra çöz” diye anılan risk değerlendirmesi de uzun süre gizli kalması gereken verilerle ilgili: saldırgan şifreli trafiği bugün kaydedip ileride daha güçlü hesaplama araçlarıyla çözmeyi deneyebilir. Meta, bu ihtimali azaltmak için kritik sistemlerden başlayarak geçişi hızlandırdığını ve daha geniş azaltımları 2027 sonuna kadar tamamlamayı planladığını belirtiyor.</p>
<h2 id="rollout">Hangi mesajlar kapsama giriyor?</h2>
<p>Açıklamadaki ilk kapsam, WhatsApp mobil ve web üzerindeki bire bir mesajlar. Grup sohbetleri, yedekler, aramalar ya da diğer tüm istemciler için aynı korumanın bugün etkin olduğu söylenmiyor. Meta bunları başka yüzey ve platformlarla 2027’nin ilk yarısında takip etmeyi planlıyor; bu bir şirket yol haritası, tüm hesaplar için kesin açılış takvimi değil.</p>
<p>Uçtan uca şifreleme, mesaj içeriğinin konuşmaya katılan taraflar dışında okunmasını engellemeyi hedefler; ancak cihaz güvenliği, yedekleme ayarı, ekran görüntüsü ve karşı tarafın hesabı gibi başka riskleri ortadan kaldırmaz. Kuantum sonrası geçiş de bu temel sınırları değiştirmiyor.</p>
<h2 id="users">Kullanıcılar ne yapmalı?</h2>
<p>Meta bu duyuruyla kullanıcıların ayrıca açacağı bir ayar veya yapacağı özel bir işlem yayımlamadı. WhatsApp’ı resmî uygulama mağazasından güncel tutmak ve hesabın bağlı cihazlarını düzenli kontrol etmek makul genel güvenlik adımları. Uygulamada bir güvenlik bildirimi görülürse, bildirimi uygulama içinden kontrol etmek gerekir; mesajla gönderilen “şifreleme yükseltme” bağlantılarına güvenmeyin.</p>
<p>Haberin özeti bir acil şifreleme kırılması değil, büyük bir mesajlaşma hizmetinin uzun vadeli güvenlik geçişini öne çekmesi. Şimdilik önemli olan kapsamı doğru okumak: bire bir sohbetlerde mobil ve web dağıtımı başlamış durumda, daha geniş geçiş ise Meta’nın 2027 planına bağlı.</p>
<section class="quick-answer"><strong>Kısa cevap: Meta, WhatsApp’ın uçtan uca şifrelemesine hibrit kuantum sonrası korumayı mobil ve web’de bire bir mesajlardan başlayarak dağıtıyor.</strong><p>Meta daha fazla yüzey ve platform için 2027’nin ilk yarısını hedefliyor. Bu duyuru mevcut şifrelemenin kırıldığını veya her hesabın yeni korumaya geçtiğini göstermiyor.</p></section>
''',
    },
    {
        "slug": "guney-kore-agentic-ai-kisisel-veri-rehberi",
        "category": "yapay-zeka", "label": "Yapay Zekâ",
        "title": "Güney Kore, yapay zekâ ajanlarında kişisel veri için dört temel ilke yayımladı",
        "description": "Kore Kişisel Bilgileri Koruma Komisyonu’nun yeni rehberi sorumluluk, en az veri ve yetki, hukuki dayanak ile kullanıcı kontrolüne odaklanıyor. Metin Türkiye’deki KVKK için yeni bir kural değil.",
        "image": "/assets/magazine/pipc-agentic-ai-privacy-guide-cover.png", "width": 800, "height": 1093,
        "alt": "Kore Kişisel Bilgileri Koruma Komisyonu’nun Agentic AI Kişisel Bilgi İşleme Rehberi kapağı",
        "caption": 'Görsel: <a href="https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS074&mCode=D040010000&nttId=12762" target="_blank" rel="noopener">Kore Kişisel Bilgileri Koruma Komisyonu (PIPC)</a>. Resmî rehber kapağı.',
        "aside": [("Rehber neden yayımlandı?", "#why"), ("Dört ilke", "#principles"), ("Ajan hafızası ve dış araçlar", "#memory"), ("Türkiye’de ne ifade ediyor?", "#turkey")],
        "sources": [("PIPC — Agentic AI kişisel bilgi işleme rehberi duyurusu", "https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS074&mCode=D040010000&nttId=12762"), ("PIPC — Agentic AI kişisel bilgi işleme rehberi (resmî PDF)", "https://pipc.go.kr/np/cmm/fms/FileDown.do?atchFileId=FILE_000000000561874&fileSn=1&fileExtsn=pdf&cnvCnt=")],
        "body": '''
<p><strong>Güney Kore’nin Kişisel Bilgileri Koruma Komisyonu (PIPC), kişisel verilerle çalışan yapay zekâ ajanlarının nasıl tasarlanıp işletilmesi gerektiğini açıklayan yeni bir rehber yayımladı. Belge; sorumluluğun belirlenmesi, göreve yetecek en az veri ve yetkinin kullanılması, veri işlemenin hukuki dayanağının kurulması, şeffaflık ve kullanıcı kontrolü başlıklarını öne çıkarıyor. Bu, Güney Kore’deki kurum ve şirketlere yönelik rehber; Türkiye’de KVKK’yı değiştiren yeni bir düzenleme değil.</strong></p>
<p>Yapay zekâ ajanları yalnızca yanıt üretmekle kalmayıp kullanıcı adına rezervasyon, alışveriş veya müşteri hizmeti gibi adımlar atabiliyor. Bu sırada geçmiş tercihler hatırlanabiliyor ve dış hizmetlere bilgi gönderilebiliyor. PIPC’nin sorusu, ajanın ne kadar akıllı olduğu kadar hangi kişisel bilgiye neden eriştiği ve bir işlem ters giderse hangi işletmenin sorumlu olduğu.</p>
<h2 id="why">Komisyon neden ayrı bir rehber hazırladı?</h2>
<p>PIPC, geleneksel sohbet robotlarına göre daha fazla özerk hareket edebilen ajanların veri koruma açısından yeni belirsizlikler yarattığını söylüyor. Bir kullanıcı “en uygun fiyatlı oteli bul” dediğinde ajan arama yapabilir, tercihleri saklayabilir ve otel ya da ödeme hizmetiyle bağlantı kurabilir. Sadece kullanıcı adına işlem yapıyor olması, kişisel veri sorumluluğunu ajana devretmiyor.</p>
<p>Rehberin hazırlanmasında akademi, hukuk, sektör ve sivil toplum uzmanlarının görüşleri ile ajan geliştiren veya kullanan 16 şirket ve kurumla yapılan görüşmeler dikkate alınmış. PIPC ayrıca agentic AI ortamındaki gizlilik risklerini ele alan risk yönetim modelini güncellediğini bildiriyor.</p>
<h2 id="principles">Dört ilke günlük kullanımda ne anlama geliyor?</h2>
<ol><li><strong>Sorumluluğu açıkça tanımlamak.</strong> Model, platform ve dış araç sağlayıcıları birlikte çalışsa da kişisel veriyi işleyen işletmenin sorumluluğu ortadan kalkmıyor. Hizmetin tarafları, kullanıcı talepleri ve olası veri ihlallerinde birlikte çalışacak görev paylaşımını önceden kurmalı.</li><li><strong>Yalnızca gereken veri ve yetkiyi vermek.</strong> Fiyat karşılaştırması için ayrıntılı ev adresine ihtiyaç yoksa ajan bu bilgiye erişmemeli. Göreve uygun asgari erişim kuralı tasarıma konmalı; kayıtlar, hangi verinin hangi amaçla işlendiğinin daha sonra denetlenmesini sağlamalı.</li><li><strong>İşleme ve paylaşım için hukuki dayanağı belirlemek.</strong> Ajanın kullanıcının istediği işi yapabilmesi için hangi veriyi topladığı ve dış hizmete ne aktardığı ayrı ayrı değerlendirilmelidir. PIPC, Kore’nin kişisel veri mevzuatındaki sözleşmenin ifası ve üçüncü tarafa aktarım koşullarını örneklerle açıklıyor; bu yorum başka ülkelerin hukukuna otomatik olarak taşınamaz.</li><li><strong>Kullanıcıya hafıza ve eylem kontrolü sunmak.</strong> Ajanın neleri hatırladığını kullanıcı görebilmeli; mümkünse kayıtları düzenleyip silebilmeli. Büyük etkili ya da geri alınması zor adımlarda işlemden önce kullanıcı niyetini doğrulamak, yanlış rezervasyon veya istenmeyen satın alma riskini azaltabilir.</li></ol>
<h2 id="memory">Ajanın hafızası ve dolaylı prompt injection riski</h2>
<p>Rehberin güncellediği risk modelinde, e-posta veya web sayfasına gizlenmiş kötü niyetli talimatların ajan tarafından okunup uygulanması riski de bulunuyor. Buna dolaylı prompt injection deniyor. Ajan hassas bilgilere erişebiliyor ve dışarıya veri gönderebiliyorsa, güvenilmeyen bir sayfadan aldığı talimat veri sızıntısına dönüşebilir.</p>
<p>Bu nedenle “kullanıcı izin verdi” demek her eylemi sınırsızca yürütmek anlamına gelmiyor. İşletmeler, ajanın yetkisini görevle sınırlamalı, eylemleri izlenebilir kılmalı ve kritik veri erişimi için ilave onay veya kontrol tasarlamalı. PIPC risk modelinde test, red-team değerlendirmeleri ve işlem kayıtları gibi azaltıcı önlemlerden söz ediyor.</p>
<h2 id="turkey">Türkiye’de kullanıcı ve işletmeler için anlamı</h2>
<p>Bu rehber, Türk şirketleri için bağlayıcı bir KVKK metni ya da Türkiye’deki kullanıcılara yeni bir hak tanıyan yerel mevzuat duyurusu değil. Yine de ürün tasarlayan ekipler için işe yarar bir kontrol listesi sunuyor: veri akışını haritalamak, görev dışı erişimi kesmek, ajanın hafızasını kullanıcıya göstermek, dış servise aktarımı gerekçelendirmek ve önemli işlemleri onaylatmak.</p>
<p>Kullanıcılar da bir ajanı alışveriş veya rezervasyon için kullanırken hangi veriye erişim verildiğini, bu verinin hatırlanıp hatırlanmadığını ve son onay olmadan satın alma ya da gönderim yapıp yapamayacağını kontrol etmeli. “Ajan benim yerime yaptı” ifadesi, yapılan işlemi geri çevirmeyi veya verinin nerede saklandığını öğrenmeyi imkânsız kılmamalı.</p>
<section class="quick-answer"><strong>Kısa cevap: PIPC, yapay zekâ ajanları için açık sorumluluk, asgari veri ve yetki, hukuki dayanak, şeffaflık ve kullanıcı kontrolünü öne çıkarıyor.</strong><p>Özellikle ajan hafızası, dış hizmetlere veri aktarımı ve geri alınması zor işlemlerde kontrol tasarımı önemli. Rehber Güney Kore için hazırlanmış; Türkiye’de KVKK’yı değiştirmiyor.</p></section>
''',
    },
    {
        "slug": "foxconn-fih-ces-2027-arac-bilgisayar-mimarisi",
        "category": "teknoloji", "label": "Teknoloji",
        "title": "Foxconn’un FIH birimi CES 2027’de araç bilgisayarı ve bağlantı mimarisini gösterecek",
        "description": "FIH, kokpit, L2 sürüş destekleri ve gövde işlevlerini tek hesaplama platformunda birleştiren EPC demosu ile çok modemli TCU’yu sergileyecek. Bu bir fuar gösterimi; üretim aracı veya L4 otonomi kanıtı değil.",
        "image": "/assets/magazine/fih-automotive-platform.png", "width": 884, "height": 500,
        "alt": "Foxconn’un CES 2027 için yayımladığı otomotiv teknolojileri fuar standı görseli",
        "caption": 'Görsel: <a href="https://www.foxconn.com.vn/en-us/press-center/events/industry-events" target="_blank" rel="noopener">FIH / Hon Hai Technology Group</a>. CES 2027 basın materyalindeki fuar standı görseli.',
        "aside": [("CES’te ne gösterilecek?", "#showcase"), ("EPC ile TCU farkı", "#epc-tcu"), ("Level 4 iddiası ne demek?", "#level4"), ("Neler açıklanmadı?", "#unknowns")],
        "sources": [("FIH — CES 2027 otomotiv teknolojileri duyurusu", "https://www.foxconn.com.vn/en-us/press-center/events/industry-events"), ("Central News Agency (Taiwan) — FIH ve Foxconn’un CES 2027 araç teknolojileri", "https://www.cna.com.tw/news/afe/202612280273.aspx")],
        "body": '''
<p><strong>Hon Hai Technology Group’un (Foxconn) iştiraki FIH, CES 2027’de yeni otomotiv elektronik mimarisini, yüksek performanslı hesaplama platformunu (EPC) ve Level 4 otonom sürüşü desteklemek üzere geliştirdiği telematik kontrol ünitesini (TCU) sergileyeceğini duyurdu. Şirketin açıklaması fuarda gösterilecek teknoloji ve bileşenlerle ilgili; adı açıklanmış bir seri üretim otomobilin bu sistemi kullandığını veya L4 sürüşün gerçek trafikte kanıtlandığını göstermiyor.</strong></p>
<p>Otomobillerde ekran, sürüş destekleri, park işlevi ve gövde elektroniği yıllar içinde ayrı kontrol ünitelerine dağılmış durumda. Otomobil üreticileri yazılım tanımlı araç yaklaşımında hesaplamayı daha merkezi hale getirirken, yüksek hızlı işlemcilerin yanında aracın farklı bölgelerine dağılmış kontrol birimleriyle güvenilir iletişim de gerekiyor. FIH’nin CES duyurusu bu mimari katmanlara odaklanıyor.</p>
<h2 id="showcase">FIH fuarda hangi düzeni gösterecek?</h2>
<p>FIH’nin EPC platformu, merkezi hesaplama ile dağıtılmış giriş/çıkış toplayıcılarını ve bölgesel kontrol birimlerini bağlayan bir kurgu olarak tanıtılıyor. Şirket, tek platformda akıllı kokpit, Seviye 2 sürüş destekleri, tam otomatik park desteği ve gövde kontrol işlevlerinin bir araya getirileceğini söylüyor. Tanıtımda gerçek zamanlı araç bilgisi, büyük dil modeliyle sesli kontrol ve elektrikli camlarda sıkışma önleme gibi örnekler de yer alıyor.</p>
<p>Bu yaklaşımın hedefi, farklı elektronik kontrol ünitelerinin işini daha düzenli bir altyapıda birleştirmek ve kablo/entegrasyon karmaşıklığını azaltmak. Fakat FIH, belirli bir araçta kaç ünitenin kaldırılacağını, maliyetin ne kadar düşeceğini veya sistemin hangi üretici tarafından kullanılacağını açıklamadı. Bunlar gösterimden sonra üretici ve araç programı bazında netleşmesi gereken bilgiler.</p>
<h2 id="epc-tcu">EPC ile TCU aynı parça değil</h2>
<p>EPC, kokpit ve araç işlevleri için hesaplama yapan platform olarak konumlandırılıyor. TCU ise otomobilin ağ bağlantısı ve telematik hizmetleriyle ilgili birim. FIH, çok modemli TCU’nun birden fazla hücresel bağlantı üzerinden yedeklilik ve veri iletişimi sağlamayı, ayrıca acil çağrı hizmetlerini desteklemeyi amaçladığını belirtiyor.</p>
<p>Şirket, bu TCU’yu L4 otonom sürüşü desteklemek üzere geliştirdiğini söylüyor. Bu ifade, tek başına TCU’nun aracı otonom kullandığı ya da L4 sistem güvenliğinin doğrulandığı anlamına gelmiyor. Otonom sürüş; sensörler, yazılım, yedeklilik, araç kontrolü, çalışma koşulları ve mevzuat onayıyla birlikte değerlendirilmesi gereken bir sistem özelliği. Bağlantı bileşeni bu bütünün yalnızca bir parçası.</p>
<h2 id="level4">Level 4 ifadesini nasıl okumalı?</h2>
<p>SAE’nin otomasyon ölçeğinde Seviye 4, tanımlanmış çalışma koşulları içinde aracı sistemin yönetebildiği bir otomasyon seviyesi. FIH duyurusu ise TCU’nun bu sınıf sistemleri desteklemek için tasarlandığını söylüyor. Aradaki fark önemli: destekleyen bir iletişim modülü tanıtmak, Level 4 otonom bir otomobili piyasaya sürmek değildir.</p>
<p>FIH’nin açıklamasında test sonuçları, otonom sürüş alanı, güvenlik sürücüsü koşulları, onay süreci veya seri üretim takvimi yok. Bu nedenle haber, “Foxconn sürücüsüz otomobil çıkarıyor” diye büyütülmemeli. Şimdilik doğrulanmış bilgi CES’teki bileşen ve platform tanıtımı.</p>
<h2 id="unknowns">Okurun takip etmesi gereken açık noktalar</h2>
<p>CES’te gösterilecek prototip veya senaryo, teknik yaklaşımı anlamayı sağlar; ancak müşteri araçlarında dayanıklılık ve güvenlik kanıtı yerine geçmez. FIH’nin hangi otomobil üreticileriyle çalıştığı, ürünlerin tedarik takvimi, TCU’nun hangi ağ bantlarını desteklediği ve EPC’nin işlemci/işletim sistemi ayrıntıları duyuruda açıklanmıyor.</p>
<p>Bu nedenle teknoloji duyurusunu bir üretim anlaşması ya da yeni araç lansmanı gibi okumamak gerekir. FIH’nin otomotiv elektroniği portföyü CES’te daha görünür olacak; gerçek ürünlere dönüşüp dönüşmeyeceğini ise müşteri programları, sertifikasyon, saha testleri ve üretim takvimi gösterecek.</p>
<section class="quick-answer"><strong>Kısa cevap: FIH, CES 2027’de merkezi araç hesaplama platformu EPC’sini ve L4 sistemlerini desteklemeye dönük çok modemli TCU’sunu sergileyecek.</strong><p>Bu bir şirket duyurusu ve fuar demosu. Belirli bir üretim aracında L4 otonomi, güvenlik onayı veya satış takvimi açıklanmış değil.</p></section>
''',
    },
    {
        "slug": "android-transitive-pairing-ucak-eglence-bluetooth",
        "category": "mobil", "label": "Mobil",
        "title": "Android telefonu, uçak ekranına kişisel Bluetooth kulaklık bağlamaya aracılık edebilecek",
        "description": "Google Play services v26.50 notlarında Transitive Pairing özelliğini duyurdu. Amaç kişisel Bluetooth kulaklıkları uçak içi eğlence sistemlerine bağlamak; havayolu, uçak ve kulaklık uyumluluğuna dair liste paylaşılmadı.",
        "image": "/assets/magazine/google-transitive-pairing-westjet.jpg", "width": 3456, "height": 2304,
        "alt": "Bir uçağın koltuk arkasındaki eğlence ekranı; fotoğraf Google’ın yeni özelliğinin kendisini göstermiyor",
        "caption": 'Temsili uçak içi eğlence sistemi fotoğrafı: Armando Davalos / <a href="https://commons.wikimedia.org/wiki/File:WestjetIn-FlightEntertainment.JPG" target="_blank" rel="noopener">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>. Web için boyutlandırılmıştır; fotoğraf Google özelliğini veya güncel bir kabini göstermiyor.',
        "aside": [("Transitive Pairing nedir?", "#what"), ("Google neyi doğruladı?", "#confirmed"), ("Uçakta çalışır mı?", "#compatibility"), ("Yolculuk öncesi ne yapılmalı?", "#travel")],
        "sources": [("Google — Google system services release notes, v26.50 (21 Aralık 2026)", "https://support.google.com/product-documentation/answer/14343500?hl=en-GB"), ("Wikimedia Commons — fotoğraf ve lisans bilgisi", "https://commons.wikimedia.org/wiki/File:WestjetIn-FlightEntertainment.JPG")],
        "body": '''
<p><strong>Google’ın Google Play services v26.50 sürüm notları, Android telefon üzerinden kişisel Bluetooth kulaklıkları uçak içi eğlence sistemlerine bağlamaya yarayan “Transitive Pairing” özelliğini listeliyor. Bu, uçak koltuğundaki ekranda film izlerken kendi kulaklığını kullanmayı kolaylaştırmayı hedefliyor. Google hangi havayollarının, uçakların veya kulaklıkların desteklendiğini açıklamadığı için özelliğin her uçuşta çalışacağı söylenemez.</strong></p>
<p>Bugün uçak içi ekranların çoğunda kablolu kulaklık girişi bulunuyor; Bluetooth kulaklık kullanan yolcular ise modele göre adaptör taşımak veya telefondaki içeriği kendi cihazından izlemek zorunda kalabiliyor. Transitive Pairing, telefon ile kişisel kulaklık arasındaki mevcut bağlantıyı uçak ekranıyla eşleştirmeye aracılık eden yeni bir bağlantı özelliği olarak duyuruldu.</p>
<h2 id="what">Transitive Pairing neyi amaçlıyor?</h2>
<p>Google’ın kısa açıklaması, kişisel Bluetooth kulaklığın uçak içi eğlence sistemine “transitive pairing” yoluyla bağlanacağını söylüyor. Adındaki “transitive”, bağlantı kurma işinde aracı bir cihaz rolü bulunduğuna işaret ediyor. Ancak Google bu sürüm notunda adım adım eşleştirme akışını, bağlantı protokolünü, kulaklık profillerini veya ekranda çıkacak menüyü tarif etmiyor.</p>
<p>Bu yüzden özelliği “Android telefonu her uçağa Bluetooth vericisi yapıyor” diye anlatmak fazla kesin olur. Doğrulanmış kısım, Google Play services v26.50’de Android telefonlar için uçak içi eğlence sistemleri ile kişisel Bluetooth kulaklıkları bağlama desteğinin duyurulmuş olması.</p>
<h2 id="confirmed">Google hangi ayrıntıları doğruladı?</h2>
<p>Google’ın 21 Aralık 2026 tarihli notlarında özellik, Play services v26.50’nin “Device connectivity” bölümünde yer alıyor. Not, desteklenen platformu telefon olarak işaretliyor ve işlevin uçak içi eğlence sistemlerinde kişisel Bluetooth kulaklık kullanmak olduğunu belirtiyor. Aynı sürüm notlarında bu özellik için belirli bir Android sürümü veya telefon markası listesi verilmiyor.</p>
<p>Google, ilk sunumun hangi ülkelerde başladığını, dağıtımın kademeli olup olmadığını veya uçak sistemlerinin güncelleme gerektirip gerektirmediğini de açıklamıyor. Bir sürüm notunda görünmesi, bütün cihazlarda aynı gün etkin olduğu anlamına gelmez. Google Play services güncellemeleri cihaz ve dağıtım koşullarına göre farklı zamanlarda ulaşabilir.</p>
<h2 id="compatibility">Uçakta gerçekten çalışıp çalışmayacağı neye bağlı?</h2>
<p>Özelliğin işe yaraması için yalnızca Android telefon yeterli olmayabilir. Uçaktaki eğlence sistemi, kullanılan kabin yazılımı ve yolcunun kulaklığı birlikte desteklenmeli. Google henüz havayolu, uçak modeli, ekran üreticisi veya kulaklık uyumluluk tablosu yayımlamadı. Dolayısıyla bilet satın alma kararını bu özelliğe bağlamak ya da adaptörü kesinlikle evde bırakmak için erken.</p>
<p>Bir başka pratik ayrım da kulaklığın telefona önceden bağlı olması ile uçak ekranının onu görebilmesi arasındaki fark. Mevcut not, bu geçişin nasıl kurulacağını açıklamıyor. Kulaklıkların eşleştirme menüsü, sistem güncellemesi veya koltuk ekranındaki bir seçenek gerekebilir; Google’ın ayrıntılı kullanım yönergesi çıkmadan bu adımları kesinmiş gibi yazmamak gerekir.</p>
<h2 id="travel">Yolculuk öncesi ne yapılabilir?</h2>
<ul><li>Uçuşunuzdaki eğlence sisteminin Bluetooth kulaklık destekleyip desteklemediğini havayolunun güncel yardım sayfasından kontrol edin.</li><li>Android telefonunuzda Google Play services güncel olsun; fakat güncel sürüm tek başına uçaktaki sistemle uyumluluğu garanti etmez.</li><li>Önemli bir film veya içerik için yalnızca yeni özelliğe güvenmeyin; gerekirse kablolu kulaklık ya da kendi cihazınızda çevrimdışı içerik bulundurun.</li><li>Kulaklığın pil seviyesini ve kabin kurallarını kontrol edin; uçuş ekibinin talimatları her zaman geçerlidir.</li></ul>
<p>Google’ın duyurusu, uzun süredir ayrı çalışan telefon, kulaklık ve koltuk ekranını daha kullanışlı hale getirebilecek küçük ama somut bir Android özelliğine işaret ediyor. Değerini belirleyecek şey, uyumlu uçak sayısı ve yolcunun gerçekten izleyebileceği basit eşleştirme adımları olacak; bunlar için henüz resmî ayrıntı bekleniyor.</p>
<section class="quick-answer"><strong>Kısa cevap: Google Play services v26.50, Android telefon üzerinden kişisel Bluetooth kulaklıkları uçak içi eğlence sistemlerine bağlamayı hedefleyen Transitive Pairing’i duyurdu.</strong><p>Google uyumlu havayolu, uçak veya kulaklık listesini ve ayrıntılı kurulum akışını paylaşmadı. Bu nedenle özelliğin her uçuşta kullanılabileceği henüz doğrulanmış değil.</p></section>
''',
    },
    {
        "slug": "google-play-uygulama-bellek-esikleri-subat-2027",
        "category": "yazilim", "label": "Yazılım",
        "title": "Google Play’de uygulama belleği ve DEX optimizasyonu için son tarih 15 Şubat",
        "description": "Play, uygulama belleği, bitmap kullanımı ve büyük DEX paketleri için eşikler açıklıyor. 15 Şubat 2027’den sonra görünürlük veya yayınlama kısıtları uygulanabilir; geliştiriciler Android vitals ve App Bundle Explorer’dan kontrol edebilir.",
        "image": "/assets/magazine/google-play-memory-policy.jpg", "width": 895, "height": 559,
        "alt": "Google Play’in resmî bellek optimizasyonu belgesinden Android Vitals ve performans eşiği görseli",
        "caption": 'Görsel: <a href="https://support.google.com/googleplay/android-developer/answer/18852573?hl=en-GB" target="_blank" rel="noopener">Google Play Console Help</a>. Bellek kullanım şartları belgesindeki resmî görsel.',
        "aside": [("Hangi şartlar geliyor?", "#requirements"), ("P90 nasıl ölçülüyor?", "#p90"), ("DEX için yüzde 25 ne demek?", "#dex"), ("Geliştirici kontrol listesi", "#checklist")],
        "sources": [("Google Play Console — Memory Usage Optimization thresholds", "https://support.google.com/googleplay/android-developer/answer/18852573?hl=en-GB"), ("Google Play Console — 9 Aralık 2026 Developer Programme duyurusu", "https://support.google.com/googleplay/android-developer/answer/19029379?hl=en-GB"), ("Google Play — Android vitals", "https://play.google.com/console/about/android-vitals/")],
        "body": '''
<p><strong>Google Play, 15 Şubat 2027’den itibaren uygulama ve oyunlar için bellek kullanımı ile DEX kod optimizasyonu şartlarını uygulamaya başlayacak. Bellek gereksinimleri, Android vitals’ta ölçülen anonim RSS ve swap kullanımı ile bitmap belleğini kapsıyor. Eşikleri aşan ürünler görünürlük veya yayınlama kısıtlarıyla karşılaşabilir; Google, bunun otomatik olarak tüm uygulamaların mağazadan silineceği anlamına gelmediğini belirtiyor.</strong></p>
<p>Google’ın 9 Aralık tarihli geliştirici duyurusuna göre amaç, yoğun bellek tüketiminin cihaz performansını düşürmesini ve Android’in uygulama süreçlerini kapatmasını azaltmak. Uygulama ekipleri son güne kadar beklemek yerine Play Console’daki ölçümleri ve yükledikleri App Bundle’ları şimdi kontrol edebilir.</p>
<h2 id="requirements">Hangi teknik şartlar geliyor?</h2>
<p>Bellek ölçümü iki kaleme ayrılıyor. Anonim RSS ve swap; uygulamanın dosya olarak saklanmayan çalışan belleğini, heap ve sıkıştırılmış swap alanı dahil, izliyor. Bitmap belleği ise özellikle ekranda görünmeyen arayüz ve görsellerin bellekte tutulmasına bakıyor. Google bu ölçümleri cihaz RAM’ine ve uygulamanın ön plan, kullanıcı tarafından algılanan hizmet veya arka plan durumuna göre farklı eşiklerle değerlendiriyor.</p>
<p>DEX şartı ise uygulamanın kurulum ve çalışma kodunun optimize edilmesine yönelik. Google’ın belgesinde 10 MB’tan büyük DEX kodu bulunan uygulamalar ve 50 MB’tan büyük DEX kodu bulunan oyunlar için, geçerli optimizasyon, küçültme ve obfuscation ölçütlerinin her birinde en az yüzde 25 hedefi belirtiliyor. Her metrik her derlemede mevcut olmayabilir; Play yalnızca ölçebildiği ve uygulanabilir olan değerleri değerlendiriyor.</p>
<h2 id="p90">P90 metriği ne söylüyor?</h2>
<p>Google Play, bellek metriklerini Android vitals içinde günlük 90. yüzdelik değer (P90) üzerinden, geriye dönük kayan yedi günlük dönemle ölçüyor. Basit ifadeyle P90, ölçülen örneklerin büyük bölümündeki kullanımı yansıtır; tek bir anlık ölçüm veya geliştiricinin kendi telefonunda aldığı sonuç değildir. Bu nedenle bir uygulama yalnızca test cihazında sorunsuz görünse bile farklı RAM sınıflarında ve arka plan durumlarında yüksek kullanım gösterebilir.</p>
<p>Eşikler cihazın ilan edilen RAM’inden de farklı olabilen kullanılabilir bellek aralığına göre belirleniyor. Örneğin Play’in uygulamalar için yayımladığı tabloda 4 GB sınıfında ön plan P90 sınırı 2 GB; 8 GB sınıfında 2,25 GB. Oyun tablosu farklı. Bitmap eşiği de uygulama durumuna göre değişiyor: kullanıcı tarafından algılanan hizmet ve arka plan için 200 MB, önbelleğe alınmış durum için 400 MB olarak listelenmiş. Bu değerler sınırın üstünde kalmayı normalleştirmek için değil, Play’in değerlendirme tablosunu anlamak için veriliyor.</p>
<h2 id="dex">DEX için yüzde 25 optimizasyon şartı</h2>
<p>DEX dosyaları Android uygulamasının çalıştırılabilir kodunu taşır. Google’a göre optimize edilmemiş kod paket boyutunu ve bellek yükünü artırabilir. DEX sınırını aşan uygulama ve oyunlarda yüzde 25 gereksinimi, mevcut ve uygulanabilir optimizasyon, küçültme ve obfuscation metriklerinin her biri için geçerli. Şart yalnızca R8 adlı aracı zorunlu kılmıyor; Google R8’i önerse de başka araçlar kullanılabilir.</p>
<p>Bu oran “uygulamanın kodunu yüzde 25 silin” diye yorumlanmamalı. Konsolun raporladığı optimizasyon kapsamını ve yüklenen paketin DEX boyutunu kontrol etmek gerekiyor. Yerel geliştirme derlemesi ile Play’e yüklenen App Bundle farklı olabilir; Google bu nedenle Console’daki bundle explorer üzerinden yüklenen her paketi incelemeyi öneriyor.</p>
<h2 id="checklist">15 Şubat’tan önce geliştirici kontrol listesi</h2>
<ol><li><strong>Android vitals’ı açın.</strong> Memory bölümünde günlük P90 anonim RSS + swap ve bitmap verilerini uygulama durumlarına göre kontrol edin. Metrikleri yalnızca tek bir cihazdan çıkarmayın.</li><li><strong>Görünmeyen bitmapleri serbest bırakın.</strong> Ekran arka plana geçtiğinde kullanılmayan görseller bellekte kalmasın; yaşam döngüsüne duyarlı bileşenleri ve doğru boyutta görsel çözümlemeyi kullanın.</li><li><strong>Heap ve tahsisleri profilleyin.</strong> Tekrarlanan ekran geçişleri, büyük listeler ve arka plan süreçlerinde sızıntı ya da gereksiz uzun ömürlü nesneleri arayın. Google heap dump ve Perfetto gibi araçlardan yararlanılmasını öneriyor.</li><li><strong>Yüklenen paketi inceleyin.</strong> App Bundle Explorer’da DEX boyutu ile optimizasyon yüzdelerine bakın; CI/CD’den çıkan sürümün Play’e gönderilen paketle eşleştiğini doğrulayın.</li><li><strong>Oyunu uygulamayla karıştırmayın.</strong> Play eşikleri uygulama ve oyunlar için farklı tablolar içeriyor; mağaza kategorisini gerçek temel işleve göre kullanın, yalnızca başka eşiğe girmek için değiştirmeyin.</li></ol>
<h2 id="enforcement">Uygun olmayan uygulamalara ne olabilir?</h2>
<p>Google, 15 Şubat 2027’den itibaren şartları karşılamayan uygulama ve oyunların Google Play’de daha az görünmesi, güncelleme yayınlamasının sınırlandırılması veya yeni yüklemelerin duraklatılması gibi yaptırımlarla karşılaşabileceğini söylüyor. Şirket, bir yaptırım uygulanırsa geliştiriciye e-posta ile çözüm ve itiraz adımlarının iletileceğini belirtiyor. Sonuç, her uygulama için aynı olmayabilir; eşikler ve ürün şartları resmi belgede takip edilmeli.</p>
<p>Geliştiricinin en yararlı ilk adımı, kullanıcının gördüğü bir mağaza söylentisini beklemek değil, Play Console verisini kontrol etmek. Yaklaşık yedi hafta kalan geçiş süresi, özellikle farklı RAM sınıflarına sahip çok sayıda cihazı destekleyen uygulamalar için ölçüm ve düzeltme döngüsü başlatmaya yetecek kadar önemli.</p>
<section class="quick-answer"><strong>Kısa cevap: Google Play, 15 Şubat 2027’den sonra bellek ve DEX şartlarını karşılamayan uygulamalara görünürlük veya yayınlama kısıtları uygulayabilir.</strong><p>Geliştiriciler P90 bellek verilerini Android vitals’ta, yüklenen DEX paketlerini App Bundle Explorer’da incelemeli. Eşikler uygulama ve oyun türü, RAM sınıfı ve çalışma durumuna göre değişiyor.</p></section>
''',
    },
]

# Keep a deterministic newest-first order for the static feeds and search export.
for index, article in enumerate(ARTICLES):
    article["stamp"] = f"2026-12-28T19:{46-index:02d}:00+03:00"


def make_page(a: dict, home: str) -> str:
    title, desc = escape(a["title"], quote=True), escape(a["description"], quote=True)
    url, image_url = f'https://acartechs.com/{a["slug"]}/', f'https://acartechs.com{a["image"]}'
    head = home[:home.index("<main")]
    replacements = [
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
    for pat, replacement in replacements:
        head = re.sub(pat, replacement, head, count=1, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
    schema = {"@context":"https://schema.org", "@type":"Article", "headline":a["title"], "description":a["description"], "mainEntityOfPage":url, "image":image_url, "inLanguage":"tr-TR", "author":{"@type":"Organization","name":"Acartechs Editör","url":"https://acartechs.com/yazar/acartechs-editor/"}, "publisher":{"@type":"Organization","name":"Acartechs","url":"https://acartechs.com"}, "datePublished":a["stamp"]}
    head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>'+json.dumps(schema, ensure_ascii=False)+"</script></head>")
    anchors = "".join(f'<a class="side-link" href="{href}">{escape(label)}</a>' for label, href in a["aside"])
    sources = "".join(f'<li><a href="{escape(href, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a></li>' for label, href in a["sources"])
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/{a['category']}/">{escape(a['label'])}</a></nav><article><header class="article-intro"><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{a['stamp']}">{DAY}</time></div><h1>{escape(a['title'])}</h1><p>{escape(a['description'])}</p><div class="meta">{AUTHOR}<span>6 dk okuma</span><span>Haber · {escape(a['label'])}</span></div></header><figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{a['image']}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{a['image']}" width="{a['width']}" height="{a['height']}" fetchpriority="high" alt="{escape(a['alt'], quote=True)}"></div><figcaption>{a['caption']}</figcaption></figure><div class="article-layout"><div class="article-text">{a['body']}<section class="source-note"><h2>Kaynaklar</h2><ul>{sources}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{anchors}</section><section class="side-panel"><h2>{escape(a['label'])}</h2><a class="side-link" href="/{a['category']}/">{escape(a['label'])} içerikleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></div></article></div></main>'''
    return head + body + home[home.index("<footer"):]


def card(a: dict, slide: bool = False, lead: bool = False) -> str:
    cls = "front-slide front-slide-lead" if slide and lead else ("front-slide" if slide else "card")
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ""
    tag = "h2" if slide else "h3"
    loading = 'loading="eager" fetchpriority="high"' if lead else 'loading="lazy"'
    return f'''<article class="{cls}"{role} data-post data-category="{a['category']}"><a class="photo" href="/{a['slug']}/" aria-hidden="true" tabindex="-1"><img src="{a['image']}" alt="" width="800" height="500" {loading}></a><div><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{a['stamp']}">{DAY}</time></div><{tag}><a href="/{a['slug']}/">{escape(a['title'])}</a></{tag}><p>{escape(a['description'])}</p></div></article>'''


if len(ARTICLES) != 5:
    raise RuntimeError("Exactly five stories are required")
home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
# Rebuild just these five feed cards so a second run stays idempotent and ordered.
for rel in ("index.html", "haberler/index.html", *(f"{a['category']}/index.html" for a in ARTICLES)):
    path = PUBLIC / rel
    html = path.read_text("utf-8")
    for a in ARTICLES:
        html = html.replace(card(a), "")
    path.write_text(html, "utf-8")
home = home_path.read_text("utf-8")
for a in reversed(ARTICLES):
    if not (PUBLIC / a["image"].lstrip("/")).is_file():
        raise FileNotFoundError(a["image"])
    (PUBLIC / a["slug"]).mkdir(parents=True, exist_ok=True)
    (PUBLIC / a["slug"] / "index.html").write_text(make_page(a, home), "utf-8")
    for rel in ("index.html", "haberler/index.html", f"{a['category']}/index.html"):
        path = PUBLIC / rel
        html = path.read_text("utf-8")
        html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(a), html, count=1)
        if count != 1:
            raise RuntimeError(f"No article feed in {rel}")
        path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track:], re.S))
if len(slides) < len(ARTICLES):
    raise RuntimeError("Expected at least five homepage slide slots")
for index in reversed(range(len(ARTICLES))):
    match = slides[index]
    start, end = track + match.start(), track + match.end()
    home = home[:start] + card(ARTICLES[index], slide=True, lead=(index == 0)) + home[end:]

ticker_match = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker_match:
    ticker = ticker_match.group(2)
    for a in reversed(ARTICLES):
        if f'href="/{a["slug"]}/"' not in ticker:
            ticker = f'<a href="/{a["slug"]}/">{escape(a["title"])}</a>' + ticker
    ticker = re.sub(r' class="is-active"', "", ticker)
    ticker = re.sub(rf'(<a href="/{ARTICLES[0]["slug"]}/")', r'\1 class="is-active"', ticker, count=1)
    home = home[:ticker_match.start(2)] + ticker + home[ticker_match.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
xml = sitemap_path.read_text("utf-8")
for a in ARTICLES:
    url = f'https://acartechs.com/{a["slug"]}/'
    if url not in xml:
        xml = xml.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(xml, "utf-8")
print("Published five sourced stories; updated homepage carousel, ticker, category feeds, archive and sitemap.")
