"""Publish three independently sourced tech stories for Dec. 28, 2026."""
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
        "stamp": "2026-12-28T17:38:00+03:00", "slug": "samsung-display-1100hz-qd-oled-ces-2027", "category": "bilgisayar", "label": "Bilgisayar",
        "title": "Samsung Display, CES 2027’de 1.100 Hz QD-OLED paneli gösterecek",
        "description": "27 inç panel yüksek çözünürlük modunda 600 Hz, hız modunda 1.100 Hz sunacak. Bu, fuarda tanıtılacak panel duyurusu; satış tarihi, fiyat ve nihai monitör özellikleri açıklanmış değil.",
        "image": "/assets/magazine/samsung-display-ces-1100hz-qd-oled.jpg", "width": 1600, "height": 974,
        "alt": "Samsung Display’in CES 2027’de tanıtacağını duyurduğu QD-OLED oyuncu monitörü ürün görseli",
        "caption": 'Görsel: <a href="https://global.samsungdisplay.com/31509" target="_blank" rel="noopener">Samsung Display</a>. Görsel, şirketin CES 2027 öncesi yayımladığı ürün tanıtım materyalidir.',
        "aside": [("Dual Mode nasıl çalışıyor?", "#dual-mode"), ("1.100 Hz ne vaat ediyor?", "#refresh"), ("Diğer paneller", "#lineup"), ("Satın almadan önce", "#availability")],
        "sources": [("Samsung Display — CES 2027 QD-OLED monitör duyurusu (27 Aralık 2026)", "https://global.samsungdisplay.com/31509")],
        "body": '''
<p><strong>Samsung Display, CES 2027’de 27 inçlik yeni QD-OLED panelini tanıtacağını açıkladı. Panel, Dual Mode özelliğiyle yüksek çözünürlük modunda 600 Hz’e, yüksek yenileme hızı modunda 1.100 Hz’e çıkacak. Bu bir ekran paneli duyurusu: Samsung Display henüz son kullanıcıya satılacak monitörün fiyatını, çıkış tarihini veya hangi marka modellerinde kullanılacağını açıklamadı.</strong></p>
<p>1.100 Hz kulağa “oyun saniyede 1.100 kare gösterecek” gibi gelebilir; ancak yenileme hızı ile oyunun ürettiği kare sayısı aynı ölçüm değil. Panel saniyede kaç kez görüntüyü güncelleyebileceğini anlatır. Bilgisayar oyunu 1.100 fps üretmiyorsa panel de 1.100 farklı oyun karesini gösteremez. Duyurudaki asıl yenilik, tek panelde çözünürlük ile hız arasında seçilebilir iki çalışma modu.</p>
<h2 id="dual-mode">Dual Mode: çözünürlük mü, hız mı?</h2>
<p>Samsung Display’in açıkladığı 27 inç panel, Dual Mode’da yüksek çözünürlük ayarında 600 Hz ve yüksek yenileme hızı ayarında 1.100 Hz destekliyor. Şirket, ikinci modu özellikle hareketin çok hızlı olduğu rekabetçi oyunlar için konumlandırıyor. Tam çözünürlük değerleri ve giriş bağlantılarının nihai bant genişliği bu duyuru metninde verilmediğinden, “1.100 Hz’de şu çözünürlük kesin sunulacak” demek için erken.</p>
<p>Yüksek yenileme hızı, uyumlu oyun ve güçlü ekran kartıyla hareketin ekranda daha sık güncellenmesini sağlayabilir. Fare hareketi ve kamera dönüşü daha akıcı algılanabilir; fakat tepki süresi, hareket bulanıklığı, oyun motoru, GPU yükü ve bağlantı standardı da deneyimi etkiler. Panelin en yüksek Hz değeri, her oyunda otomatik olarak daha iyi kontrol veya daha yüksek performans garantisi değildir.</p>
<h2 id="refresh">1.100 Hz hangi oyunculara anlamlı olabilir?</h2>
<p>Birinci şahıs nişancı ve ritim oyunları gibi hızlı hareketin belirgin olduğu türlerde yüksek Hz tercih edilebilir. Buna rağmen oyuncunun bilgisayarı, çözünürlük ayarı ve oyunun kare üretimi panelin pratik yararını belirler. Eğer oyun 300 fps civarında çalışıyorsa 1.100 Hz modu desteklense bile ekranın gösterebileceği yeni kareler o hızda oluşmaz. Bazı oyuncular için 600 Hz yüksek çözünürlük modu, daha net görüntü ile akıcılık arasında daha dengeli olabilir.</p>
<p>Üretici duyurusu, 1.100 Hz’i OLED monitör panelleri arasında öncü bir değer olarak tanımlıyor. Samsung Display ayrıca panelin 600 Hz yüksek çözünürlük modunu ve VESA DisplayHDR True Black 600 sertifikasını duyurdu. Bunlar şirketin ürün özellikleri; gerçek monitörün parlaklığı, gecikmesi ve görüntü kalitesi için bağımsız inceleme veya ölçüm henüz yayımlanmış değil.</p>
<h2 id="lineup">CES’te başka hangi paneller gösterilecek?</h2>
<p>Samsung Display’in duyurusu yalnızca 27 inçlik oyuncu panelinden oluşmuyor. Şirket, 31,5 inç 4K QD-OLED panel için 360, 520 ve 680 Hz seçenekli Triple Mode açıklıyor. Bir başka 31,5 inç panel 5K çözünürlük ve 180 PPI sunacak; bu model için ticari lansman hedefi 2027’nin ikinci yarısı olarak veriliyor. Ofis kullanımına dönük 49 inç DQHD ultra geniş panel de fuardaki ürünler arasında.</p>
<p>Triple Mode, kullanıcıya her oyunda aynı ayarı kullanmak yerine çözünürlük ve yenileme hızını değiştirme olanağı hedefliyor. 4K/360 Hz görüntü ayrıntısını korumaya, 520 veya 680 Hz modları daha hızlı yenilemeye öncelik veriyor. Fakat son modelde bu geçişlerin hangi çözünürlük, renk derinliği ve giriş portu ile çalışacağını üreticinin ya da monitör markasının teknik sayfası açıklamalı.</p>
<h2 id="availability">Satın alma kararında hangi bilgileri beklemeli?</h2>
<ul><li><strong>Panel ile monitörü ayırın.</strong> Samsung Display panel tedarikçisidir; nihai monitör kasası, girişler, yazılım ve garanti başka bir üretici tarafından belirlenebilir.</li><li><strong>Modların çözünürlüğünü kontrol edin.</strong> En yüksek Hz’in hangi çözünürlükte ve hangi bağlantıyla verildiği ürün sayfasında yazmalı.</li><li><strong>Bilgisayarınızın çıktısını hesaba katın.</strong> Ekran kartı, oyun ve görüntü kablosu hedeflenen çözünürlükte yeterli kare ve bant genişliği sağlayabilmeli.</li><li><strong>Ölçüm ve fiyatı bekleyin.</strong> Parlaklık, tepki, giriş gecikmesi, OLED koruma özellikleri, garanti ve Türkiye fiyatı nihai monitör duyurulduğunda netleşir.</li></ul>
<p>CES 2027 fuarında panelleri gerçek ürün kasasında görmek, Dual Mode geçişinin nasıl sunulduğunu anlamaya yardımcı olacak. O zamana dek duyuruyu “1.100 Hz’lik hazır monitör satışta” diye okumamak gerekiyor: açıklanan şey, fuarda sergilenecek yeni panel portföyü.</p>
<section class="quick-answer"><strong>Kısa cevap: Samsung Display’in 27 inç QD-OLED paneli 600 Hz yüksek çözünürlük modu ve 1.100 Hz hız modu sunacak.</strong><p>Panel CES 2027’de tanıtılacak. 1.100 Hz, oyunun aynı kare hızına ulaşacağı anlamına gelmiyor; fiyat, nihai çözünürlük seçenekleri ve monitör markalarının satış takvimi henüz açıklanmadı.</p></section>
''',
    },
    {
        "stamp": "2026-12-28T17:39:00+03:00", "slug": "google-gemini-sifreleme-kriptoanaliz-korumalari", "category": "yapay-zeka", "label": "Yapay Zekâ",
        "title": "Google, Gemini’nin kriptografi saldırılarında kullanımına yeni sınırlar getiriyor",
        "description": "DeepMind, Gemini Carbon ve Neon’da kriptografiyi zayıflatmaya yönelik istekleri sınırlayan korumaları dağıtmaya başladı. Şirket, savunma amaçlı güvenlik çalışmaları ve eğitim kullanımının devam edeceğini söylüyor.",
        "image": "/assets/magazine/gemini-cryptanalysis-google-deepmind.jpg", "width": 1200, "height": 630,
        "alt": "Google DeepMind’ın Gemini’de kriptanaliz güvenlik önlemlerini duyurduğu yazının kapak görseli",
        "caption": 'Görsel: <a href="https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/" target="_blank" rel="noopener">Google DeepMind</a>. Duyuru görseli.',
        "aside": [("Ne değişiyor?", "#change"), ("Bu, şifreleme kırıldı demek mi?", "#not-broken"), ("Savunma çalışmaları sürecek", "#defense"), ("Yanlış ret riski", "#limits")],
        "sources": [("Google DeepMind — Gemini için özel kriptanaliz korumaları (27 Aralık 2026)", "https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/"), ("Google — Üretken yapay zekâ yasaklı kullanım politikası", "https://policies.google.com/terms/generative-ai/use-policy")],
        "body": '''
<p><strong>Google DeepMind, Gemini’nin en yeni iki modeli Carbon ve Neon’da yaygın kriptografik sistemleri kırmaya veya güvenlik varsayımlarını zayıflatmaya yönelik istekleri sınırlayan özel korumaları dağıtmaya başladığını duyurdu. Şirket, politika metnini de bu amaçla yapılan kullanımı daha açık biçimde yasaklayacak şekilde güncelleyecek. Duyuru, mevcut şifrelemenin kırıldığı ya da Gemini’nin gerçek hesaplara saldırdığı anlamına gelmiyor.</strong></p>
<p>Kriptografi; mesajların, ödeme işlemlerinin, yazılım güncellemelerinin ve bulut servislerinin gizlilik ve bütünlüğünü korumak için kullanılan matematiksel yöntemleri kapsıyor. Google, AI destekli kriptanaliz alanındaki ilerlemenin bu yöntemler için riski artırabileceğini savunuyor. Şirketin duyurusu genel bir risk değerlendirmesi ve ürün politikası değişikliği; belirli bir şifreleme standardının çözüldüğünü bildiren teknik rapor değil.</p>
<h2 id="change">Gemini’de ne değişiyor?</h2>
<p>DeepMind’a göre yeni önlemler, Gemini’yi yaygın kriptografik şemaları kırmak, bu şemaların dayandığı zorluk varsayımlarını zayıflatmak veya kriptografiyi etkileyen hesaplama sınıfları arasındaki farkı azaltmak amacıyla kullanmayı hedefliyor. İlk dağıtım şirketin “şu anda” Carbon ve Neon olarak tanımladığı modellerde başladı. Google bütün Gemini sürümleri, API’ler ve her hesap için aynı anda uygulanmış küresel bir davranış tablosu yayımlamadı.</p>
<p>Google ayrıca üretken yapay zekâ için yasaklı kullanım politikasını daha açık hale getireceğini belirtiyor; duyuru anında yeni metnin yürürlüğe gireceği ayrı bir tarih vermedi. Bu nedenle kullanıcıların gördüğü bir ret, tek başına tüm kriptografi çalışmalarının yasaklandığını göstermez. Resmî açıklama, hedefin kötüye kullanım oluşturabilecek belirli istekler olduğunu söylüyor.</p>
<h2 id="not-broken">Bu, “Gemini şifrelemeyi kırdı” haberi değil</h2>
<p>Kriptanaliz, bir şifreleme yönteminin veya uygulamasının ne kadar dayanıklı olduğunu inceleyen çalışma alanı. Bir modelin bu alanda matematiksel araştırmaya yardım etmesi, internet bankacılığı ya da özel mesajlaşma şifrelemesini tek başına kırdığı anlamına gelmiyor. Google DeepMind, modern şifrelemenin AI veya kuantum bilgisayar karşısındaki risklerini tartışıyor; ancak yeni koruma duyurusu içinde çalışan bir saldırı, ele geçirilmiş hesap veya kullanıcı verisi sızıntısı örneği sunmuyor.</p>
<p>Okur açısından iki ayrı başlığı karıştırmamak önemli: AI’ın bazı araştırma görevlerini hızlandırma potansiyeli ve belirli bir sistemin bugün kırılmış olduğuna dair doğrulanmış kanıt. Birincisi şirketin risk değerlendirmesinde yer alıyor; ikincisi bu duyuruyla kanıtlanmış değil. Kullanıcı parolalarını değiştirmek veya sırf bu haber nedeniyle bütün cihazları sıfırlamak için yeni bir talimat yayımlanmış değil.</p>
<h2 id="defense">Güvenlik ekiplerinin çalışmaları devam edecek</h2>
<p>DeepMind, savunma amaçlı güvenlik çalışmasının korunacağını özellikle vurguluyor. Kurumlar hâlâ Gemini’den kodlarını kuantum sonrası kriptografiye taşımaya, kriptografi kütüphaneleriyle yazılımlarını güvenli hale getirmeye, kod incelemeye ve sistemlerdeki zayıflıkları araştırmaya yardım isteyebilecek. Akademik ve ders kitabı düzeyindeki kriptografi/kriptanaliz eğitiminin de devam edeceği belirtiliyor.</p>
<p>Bu açıklama, saldırı amaçlı kullanım ile güvenlik iyileştirmesini aynı kefeye koymama çabası. Örneğin “bu protokolün güvenlik tasarımını açıkla” ile gerçek bir servisin anahtarını ele geçirmek için kullanılabilecek hedefli adımlar aynı bağlam değil. Modelin korumaları, güvenlik ekiplerinin yetkilendirme ve kapsam kontrollerinin yerini tutmuyor; kurumun kendi sisteminde test yaparken izin ve kayıt düzenini koruması gerekiyor.</p>
<h2 id="limits">İki yönlü risk: kötüye kullanım ve yanlış ret</h2>
<p>Kriptografi araştırması çift kullanımlı: aynı teknik bilgi savunmaya katkı sağlayabileceği gibi kötüye kullanımda da işe yarayabilir. Google, korumaların “çok belirli” istekleri etkilemesini beklediğini söylüyor; buna rağmen savunma, eğitim veya bilimsel çalışmalarda gereksiz retlerin oluşabileceğini de kabul ediyor. Şirket, bu yanlış retleri azaltmak için sistemi geliştireceğini bildiriyor. Henüz bağımsız bir değerlendirme, ret oranı veya model başına test sonucu yayımlanmış değil.</p>
<p>Bir geliştirici isteği reddedilirse güvenli yolu netleştirebilir: hedefin kendi kodu veya izinli test ortamı olduğunu belirtmek, istemi savunma çalışmasına göre çerçevelemek ve tehlikeli ayrıntılar yerine güvenli geçiş, kütüphane kullanımı ya da kod incelemesi istemek. Bu, her isteğin mutlaka kabul edileceği garantisi değil; politika sınırları ve ürün korumaları geçerli olmaya devam eder.</p>
<h2 id="practical">Şirketler bugün ne yapmalı?</h2>
<p>Haberin pratik karşılığı, bir AI korumasını bekleyerek güvenlik işini ertelemek değil. Kurumlar kullandıkları şifreleme kitaplıklarını ve sertifika zincirlerini envanterlemeli, bağımlı oldukları servis sağlayıcıların kuantum sonrası geçiş planlarını takip etmeli ve hassas sistemlerde anahtar rotasyonu ile yedekleme prosedürlerini düzenli sınamalı. Google’ın açıklaması, belli bir ürünün bütün müşterilerinde aynı tarih ve kapsamla açıldığını göstermediğinden, kullanılmakta olan model ve hizmet belgeleri ayrıca kontrol edilmeli.</p>
<section class="quick-answer"><strong>Kısa cevap: Google DeepMind, Gemini Carbon ve Neon’da bazı saldırı amaçlı kriptanaliz isteklerini sınırlandıran korumaları dağıtmaya başladı.</strong><p>Google, savunma amaçlı kod güvenliği, kuantum sonrası kriptografiye geçiş ve eğitim çalışmalarının süreceğini söylüyor. Duyuru, mevcut şifrelemenin kırıldığına veya tüm Gemini kullanımlarının kapatıldığına dair kanıt değil.</p></section>
''',
    },
    {
        "stamp": "2026-12-28T17:40:00+03:00", "slug": "singapur-ai-destekli-siber-saldirilar-artex-uyarisi", "category": "yazilim", "label": "Yazılım",
        "title": "Singapur, veri ihlallerinde ARTEX dâhil yapay zekâ araçlarının kullanıldığını açıkladı",
        "description": "Singapur polisi ve CSA, son kurum saldırılarında agentic offensive framework’lerin kullanıldığını bildirdi. Açıklama mağdur isimleri veya olay sayısı vermiyor; MFA, açık sistemleri azaltma ve sızan anahtarları yenileme öneriyor.",
        "image": "/assets/magazine/cyberport-network-operations-centre.jpg", "width": 1100, "height": 733,
        "alt": "Bir ağ operasyon merkezindeki monitör ve çalışma istasyonları",
        "caption": 'Temsili fotoğraf: Cyberport Network Operations Centre, Hong Kong. Fotoğraf: Sunnyhtho / <a href="https://commons.wikimedia.org/wiki/File:Cyberport_Network_Operations_Centre.jpg" target="_blank" rel="noopener">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by/3.0/" target="_blank" rel="noopener">CC BY 3.0</a>. Görsel, Singapur’daki bir saldırı sahnesi değildir.',
        "aside": [("Yetkililer neyi doğruladı?", "#finding"), ("Ajan tabanlı araç ne yapıyor?", "#frameworks"), ("Kurumlar için 4 savunma adımı", "#defense"), ("Kullanıcılar neye dikkat etmeli?", "#public")],
        "sources": [("Singapore CSA — SPF ve CSA ortak ARTEX/agentic offensive frameworks uyarısı (27 Aralık 2026)", "https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2026-021/"), ("Singapore SPF ve CSA — ortak uyarı metni (PDF)", "https://isomer-user-content.by.gov.sg/36/1dd2a572-ae10-45bc-b8c8-1bd054e86342/Joint%20Advisory%20by%20the%20Singapore%20Police%20Force%20(SPF)%20and%20the%20Cyber%20Security%20Agency%20of%20Singapore%20(C.pdf"), ("Wikimedia Commons — fotoğraf ve lisans bilgisi", "https://commons.wikimedia.org/wiki/File:Cyberport_Network_Operations_Centre.jpg")],
        "body": '''
<p><strong>Singapur Polisi (SPF) ve Cyber Security Agency of Singapore (CSA), 27 Aralık’ta yayımladıkları ortak uyarıda ülkedeki kurumlara yönelik yakın dönem veri ihlallerinde AI destekli araçların ve “agentic offensive framework” adı verilen saldırı çerçevelerinin kullanıldığını bildirdi. Kurumlar, özellikle ARTEX’in görüldüğünü söylüyor. Uyarı mağdur kuruluşların adlarını, saldırı sayısını veya kayıp miktarını açıklamıyor.</strong></p>
<p>Bu ayrım, başlığın “yapay zekâ her sistemi ele geçiriyor” gibi okunmasını önlüyor. Yetkililerin anlattığı tablo; suçluların açıkta kalan kimlik bilgileri, yanlış yapılandırılmış sistemler ve internete açık uygulama/API zayıflıklarından yararlanması. AI destekli araçların saldırı adımlarını otomatikleştirip hızlandırabildiği bildiriliyor; ancak temel güvenlik açıkları yine parola, erişim ve yama yönetimiyle ilgili.</p>
<h2 id="finding">Singapur yetkilileri neyi doğruladı, neyi açıklamadı?</h2>
<p>SPF ile CSA’nın ortak PDF’i, son veri ihlallerinde AI destekli araçların kullanıldığını; bunlar arasında agentic offensive framework’lerin, özellikle ARTEX’in yer aldığını söylüyor. Yetkililer şüpheli aktörlerin yurt dışından faaliyet göstermiş olabileceğini belirtiyor ve bazı saldırılarla bağlantılı olabilecek kişileri tespit ettiklerini aktarıyor. Soruşturmalar sürdüğü için başka ayrıntı yayımlamadıklarını da ekliyorlar.</p>
<p>Bu belge tek tek olayların tüm teknik kanıtlarını, hangi firmaların etkilendiğini veya ARTEX’in her saldırıda kullanılıp kullanılmadığını paylaşmıyor. Dolayısıyla bir şirket adını ilişkilendirmek, ihlal sayısı veya kesin finansal zarar uydurmak doğru olmaz. Haber, resmi kurumların ortak uyarısındaki doğrulanmış kapsamla sınırlı kalmalı.</p>
<h2 id="frameworks">Agentic offensive framework ne anlama geliyor?</h2>
<p>SPF ve CSA, bu çerçeveleri AI modellerini ve ajanları güvenlik araçlarıyla bir araya getiren yazılımlar olarak tanımlıyor. Uyarıya göre örnek kullanım; internete açık sistemleri taramak, varsayılan veya ele geçirilmiş kimlik bilgilerini aramak, güvenlik yanlış yapılandırmalarından yararlanmak, ağ içinde ilerlemek ve veri çıkarmak. Araçlar sonuçları analiz edip sonraki adımları değiştirebildiği için saldırganların daha fazla hedefe aynı anda yönelmesini kolaylaştırabilir.</p>
<p>Bir aracın meşru güvenlik testinde kullanılabilmesi, her kullanımın yetkili olduğu anlamına gelmiyor. Aynı otomasyon saldırganların eline geçtiğinde saldırı zincirini hızlandırabilir. Burada “agentic” sözcüğü sihirli biçimde kendi başına her şeyi yapan bir sistem demek değil; birden çok görev ve güvenlik aracını sırayla çalıştırıp sonuçlara göre adım seçebilen yazılım akışını ifade ediyor.</p>
<h2 id="defense">Kurumlar için uygulanabilir dört savunma adımı</h2>
<ol><li><strong>Uzaktan yönetici hesaplarında MFA’yı zorunlu kılın.</strong> Yönetici ve uzaktan erişim hesaplarını düzenli gözden geçirin; kullanılmayan personel veya tedarikçi hesaplarını kapatın. Tek başına MFA yeterli değildir, fakat ele geçirilmiş parolanın doğrudan kullanımını zorlaştırır.</li><li><strong>İnternete açık yüzeyi küçültün.</strong> Yönetim panelleri, veritabanları ve bulut depolama internete açık olmak zorunda değilse erişimi sınırlandırın. Web uygulaması ve API’lerde tekrar eden istekleri izleyip oran sınırlama uygulayın.</li><li><strong>Yama ve açık taramasını hızlandırın.</strong> VPN, güvenlik duvarı, yönlendirici ve web uygulamalarındaki aktif kullanılan kritik açıkları önceliklendirin. Düzeltme hemen yapılamıyorsa erişimi kısıtlama veya hizmeti geçici kapatma gibi ara önlemler belirleyin.</li><li><strong>Sızmış anahtarı yalnızca depodan silmeyin.</strong> Kod deposu, yapılandırma veya paylaşılan sürücüde görünen parola, API anahtarı ve erişim token’ını iptal edip yenileyin; logları saklayın. Kritik verilerin çevrimdışı yedeğini bulundurun ve geri yükleme adımını düzenli deneyin.</li></ol>
<p>Bu öneriler belirli bir ticari güvenlik ürünü satın almayı gerektirmiyor. Kurumun kendi erişim envanteri, yama takvimi, log izleme ve olay müdahale planı üzerinden başlanabilir. Küçük ekipler en azından internete açık yönetim ekranlarını kontrol ederek, varsayılan parolaları değiştirerek ve kritik hesaplara MFA ekleyerek temel riski azaltabilir.</p>
<h2 id="public">Veri ihlali sonrası dolandırıcılık neden sürer?</h2>
<p>Uyarının tüketicilere yönelik bölümü, çalınan kişisel bilgilerin daha sonra ikna edici dolandırıcılık mesajlarında kullanılabileceğini belirtiyor. Bir saldırgan geçmiş bir rezervasyonu, alışverişi veya kurumla yapılan işlemi biliyorsa sahte arama veya mesaj daha gerçekçi görünebilir. Kurumun sistemini düzeltmesi de daha önce kopyalanmış bilgilerin dolaşımdan kalktığını garanti etmez.</p>
<p>Bu nedenle arayan kişinin doğru ad, sipariş veya kurum bilgisini söylemesi kimliğini kanıtlamaz. Mesajdaki telefon numarasını geri aramak yerine kurumun resmi uygulamasını veya daha önce kullandığınız doğrulanmış iletişim kanalını açın. Telefonda veya mesajda istenen banka bilgilerini, parolayı ya da tek kullanımlık kodu paylaşmayın; “soruşturma için para gönderin” talebini resmi kurumdan bağımsız kanalla doğrulamadan yerine getirmeyin.</p>
<p>Singapur’daki uyarı bir olaylar dizisine ilişkin yerel resmi değerlendirme; bütün ülkelerde aynı saldırıların yaşandığını kanıtlamıyor. Ancak savunma önerileri evrensel temel hijyene dayanıyor: internete açık sistemleri azaltmak, erişimi korumak, güncelleme gecikmesini kısaltmak ve sızmış kimlik bilgilerini yenilemek. Kurumlar için pratik sonuç, yeni AI aracının adından çok bu temel açıkların kapatılması.</p>
<section class="quick-answer"><strong>Kısa cevap: Singapur Polisi ve CSA, ülkedeki yakın dönem veri ihlallerinde AI destekli saldırı araçlarının, özellikle ARTEX’in kullanıldığını açıkladı.</strong><p>Kurumlar saldırı sayısı veya mağdur adlarını yayımlamadı; soruşturmalar sürüyor. Uyarı MFA, açık sistemleri azaltma, hızlı yama ve ifşa olmuş erişim anahtarlarını yenilemeye odaklanıyor.</p></section>
''',
    },
]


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
    for pat, replacement in substitutions:
        head = re.sub(pat, replacement, head, count=1, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
    schema = {"@context":"https://schema.org", "@type":"Article", "headline":a["title"], "description":a["description"], "mainEntityOfPage":url, "image":image_url, "inLanguage":"tr-TR", "author":{"@type":"Organization","name":"Acartechs Editör","url":"https://acartechs.com/yazar/acartechs-editor/"}, "publisher":{"@type":"Organization","name":"Acartechs","url":"https://acartechs.com"}, "datePublished":a["stamp"]}
    head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>'+json.dumps(schema, ensure_ascii=False)+"</script></head>")
    anchors = "".join(f'<a class="side-link" href="{href}">{escape(label)}</a>' for label, href in a["aside"])
    sources = "".join(f'<li><a href="{escape(href, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a></li>' for label, href in a["sources"])
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/{a['category']}/">{escape(a['label'])}</a></nav><article><header class="article-intro"><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{a['stamp']}">{DAY}</time></div><h1>{escape(a['title'])}</h1><p>{escape(a['description'])}</p><div class="meta">{AUTHOR}<span>7 dk okuma</span><span>Haber · {escape(a['label'])}</span></div></header><figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{a['image']}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{a['image']}" width="{a['width']}" height="{a['height']}" fetchpriority="high" alt="{escape(a['alt'], quote=True)}"></div><figcaption>{a['caption']}</figcaption></figure><div class="article-layout"><div class="article-text">{a['body']}<section class="source-note"><h2>Kaynaklar</h2><ul>{sources}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{anchors}</section><section class="side-panel"><h2>{escape(a['label'])}</h2><a class="side-link" href="/{a['category']}/">{escape(a['label'])} içerikleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    return head + body + home[home.index("<footer"):]


def card(a: dict, slide: bool = False, lead: bool = False) -> str:
    cls = "front-slide front-slide-lead" if slide and lead else ("front-slide" if slide else "card")
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ""
    tag = "h2" if slide else "h3"
    loading = 'loading="eager" fetchpriority="high"' if lead else 'loading="lazy"'
    return f'''<article class="{cls}"{role} data-post data-category="{a['category']}"><a class="photo" href="/{a['slug']}/" aria-hidden="true" tabindex="-1"><img src="{a['image']}" alt="" width="800" height="500" {loading}></a><div><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{a['stamp']}">{DAY}</time></div><{tag}><a href="/{a['slug']}/">{escape(a['title'])}</a></{tag}><p>{escape(a['description'])}</p></div></article>'''


home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
for a in ARTICLES:
    folder = PUBLIC / a["slug"]
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(make_page(a, home), "utf-8")
    for rel in ("index.html", "haberler/index.html", f"{a['category']}/index.html"):
        path = PUBLIC / rel
        html = path.read_text("utf-8")
        if f'href="/{a["slug"]}/"' not in html:
            html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(a), html, count=1)
            if count != 1:
                raise RuntimeError(f"No article feed in {rel}")
            path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track:], re.S))
if len(slides) < len(ARTICLES):
    raise RuntimeError("Expected at least three homepage slide slots")
for a, m in reversed(list(zip(ARTICLES, slides[:len(ARTICLES)]))):
    start, end = track + m.start(), track + m.end()
    home = home[:start] + card(a, slide=True, lead=(a is ARTICLES[0])) + home[end:]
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
print(f"Published {len(ARTICLES)} sourced news articles and updated homepage, category/archive listings and sitemap.")
