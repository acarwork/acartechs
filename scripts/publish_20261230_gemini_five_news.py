"""Publish five Gemini-reviewed Acartechs technology stories."""
from __future__ import annotations
from pathlib import Path
from html import escape
import ast, json, re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
DAY = "30 Aralık 2026"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
{
"slug":"openssh-10-7-yayimlandi-guvenlik-duzeltmeleri-degisiklikler","category":"yazilim","label":"Yazılım",
"title":"OpenSSH 10.7 yayımlandı: güvenlik düzeltmeleri ve yaklaşan değişiklikler",
"description":"OpenSSH 10.7, güvenlik etkisi bulunan düzeltmeler ve yeni anahtar türü içeriyor. Sürüm notları ayrıca sıkıştırma ile scp -R için gelecek değişiklikleri önceden bildiriyor.",
"image":"/assets/magazine/openssh-terminal-thinkpad-cc-by.jpg","width":1024,"height":768,
"alt":"Temsili dizüstü bilgisayar; fotoğraf OpenSSH 10.7 arayüzünü göstermiyor.",
"caption":'Temsili bilgisayar fotoğrafı: flickrsven / <a href="https://www.flickr.com/photos/9665215@N02/5910289166" target="_blank" rel="noopener">Flickr</a>, <a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>. Görsel OpenSSH 10.7 arayüzünü göstermiyor.',
"aside":[("10.7’de neler değişti?","#changes"),("Güvenlik notu nasıl okunmalı?","#security"),("Sıkıştırma ve scp -R","#future"),("Yöneticiler ne yapmalı?","#admins")],
"sources":[("OpenSSH — 10.7/10.7p1 sürüm notları","https://www.openssh.org/releasenotes.html"),("OpenSSH — resmî indirme yansıları","https://www.openssh.org/ftp.html")],
"body":'''<p><strong>OpenSSH ekibi, 28 Aralık’ta OpenSSH 10.7/10.7p1 sürümünü yayımladı. Sürüm; bazıları güvenlik etkisi taşıyan düzeltmeler, yeni bir anahtar türü ve istemci-sunucu iyileştirmeleri içeriyor. Notlarda SSH sıkıştırmasının gelecekte varsayılan olarak kapatılacağı ve <code>scp -R</code> seçeneğinin ileride kaldırılacağı da bildiriliyor; bu değişiklikler 10.7 ile bugün devreye girmiş değil.</strong></p>
<p>OpenSSH, uzak sistemlere güvenli bağlantı kurmak için kullanılan SSH araçlarının yaygın bir uygulaması. Sürüm numarası tek başına her sunucunun aynı biçimde etkilendiğini söylemez: dağıtımlar paketleri farklı tarihlerde sunabilir, yamaları geriye taşıyabilir ve yöneticilerin istemci-sunucu yapılandırmaları değişebilir.</p>
<h2 id="changes">Bakım sürümünde neler var?</h2>
<p>Projenin notları yeni bir <code>mlkem768nistp256-sha256</code> anahtar türünü, anahtar doğrulama kodundaki düzenlemeleri ve çeşitli istemci ile <code>sshd</code> düzeltmelerini listeliyor. SFTP, bağlantı kurma ve yapılandırma yorumlama gibi alanlarda da değişiklikler bulunuyor. Bunlar, tek bir “herkesi etkileyen özellik” duyurusundan çok, farklı ortamlardaki güvenilirlik ve güvenlik işlerini kapsayan bir bakım sürümü.</p>
<h2 id="security">Güvenlik bölümü nasıl yorumlanmalı?</h2>
<p>OpenSSH sürüm notları, güvenlik bölümündeki ilk üç düzeltmenin dışındaki sorunların gerçekçi bir tehdit modeli içinde güvenlik etkisi taşımadığını belirtiyor. Bir düzeltmenin güvenlik bölümünde yer alması, bütün sunucuların uzaktan ele geçirilebildiği anlamına gelmiyor. Yöneticiler etkilenen bileşeni, gerekli yapılandırmayı ve saldırı koşullarını ilgili nottan kontrol etmeli.</p>
<p>Ekip, son dönemde yapay zekâ modellerinin veya yapay zekâ yardımlı analizlerin ürettiği çok sayıda güvenlik raporu aldığını; bunların bir bölümünün gerçekçi tehdit modeli açısından güvenlik etkisi taşımadığını da aktarıyor. İnsan incelemesi, analiz, yeniden üretilebilir test ve mümkünse düzeltme önerisiyle desteklenen raporları değerli buluyor. Buradan “AI raporları OpenSSH’yi hackledi” sonucu çıkarmak doğru değil.</p>
<h2 id="future">Sıkıştırma ve scp -R için gelecek notu</h2>
<p>Geliştiriciler SSH bağlantı sıkıştırmasını kaldırma sürecine gelecekte başlayacaklarını, ilk adım olarak sunucu tarafında varsayılanı kapatmayı planladıklarını söylüyor. Bu, 10.7’ye yükselten herkesin sıkıştırmasının şimdi kapandığı anlamına gelmiyor. <code>scp -R</code> için de kaldırma öncesi uyarı veriliyor; seçenek 10.6’dan beri uyarı gösteriyor. Bu kullanıma bağlı otomasyonlar şimdiden gözden geçirilebilir.</p>
<h2 id="admins">Sunucu yöneticileri için kontrol</h2>
<p>Önce kullanılan OpenSSH paketinin sürümünü dağıtımın paket yöneticisinden doğrulayın ve dağıtım güvenlik duyurularını izleyin. Üretim sistemine yükseltmeden önce yapılandırmayı yedekleyin, ayrı bir oturumla erişimi sınayın ve ikinci bir güvenli erişim yolu bulundurun. Ardından resmi sürüm notlarında kendi platformunuza uyan maddeleri okuyun. Bu genel bakım adımları tek başına bir sunucunun güvenli olduğunu kanıtlamaz.</p>
<section class="quick-answer"><strong>Kısa cevap: OpenSSH 10.7 güvenlik düzeltmeleri ve yeni bir anahtar türü içeriyor; sıkıştırma ile <code>scp -R</code> hakkındaki kaldırma notları geleceğe yönelik.</strong><p>Yöneticiler kendi dağıtımlarındaki paket sürümünü ve etkilenen yapılandırmayı kontrol etmeli; notlar her sistem için aynı aciliyeti göstermiyor.</p></section>'''
},
{
"slug":"codex-cloud-iphone-ipad-etkilesimli-onizleme","category":"yazilim","label":"Yazılım",
"title":"Codex Cloud, iPhone ve iPad uygulamalarına tarayıcıda etkileşimli önizleme ekledi",
"description":"Codex Cloud erişimi bulunan uygun planlardaki kullanıcılar SwiftUI tabanlı arayüzleri tarayıcıda deneyebiliyor. Önizleme, uygulamayı derleyip imzalamanın veya cihaza yüklemenin yerini almıyor.",
"image":"/assets/magazine/codex-cloud-iphone-preview-9to5mac.jpg","width":1200,"height":628,
"alt":"Codex Cloud içinde iPhone uygulaması önizlemesini gösteren ekran görüntüsü",
"caption":'Ekran görüntüsü: <a href="https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/" target="_blank" rel="noopener">9to5Mac</a>. Özelliğin kapsamı için OpenAI belgesine bakın.',
"aside":[("Önizleme nasıl açılıyor?","#preview"),("Destek kapsamı","#support"),("Uygulama yükleniyor mu?","#install"),("Kimler erişebilir?","#access")],
"sources":[("OpenAI Yardım Merkezi — Codex Cloud’da iPhone ve iPad önizlemesi","https://help.openai.com/en/articles/20001545-using-codex-cloud"),("9to5Mac — Codex Cloud iPhone/iPad önizlemesi","https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/")],
"body":'''<p><strong>OpenAI, Codex Cloud görevlerinde iPhone ve iPad uygulamalarının etkileşimli önizlemesini tarayıcıya ekledi. Codex Cloud erişimi olan uygun ChatGPT planlarındaki kullanıcılar, SwiftUI arayüzünün desteklenen bir alt kümesini açıp deneyebiliyor ve aynı görevde değişiklik isteyebiliyor. Önizleme prototipi incelemeyi kolaylaştırıyor; uygulamayı imzalı bir iOS paketi olarak üretmiyor ve telefona kurmuyor.</strong></p>
<p>Bu akış, mobil arayüz fikrini denemek için gereken ilk adımları buluta taşıyor: geliştirici uygulamayı tarif ediyor, Codex önizleme oluşturuyor, kullanıcı kontrolleri deneyip geri bildirim veriyor. Böylece her küçük tasarım değişikliğinde yerel Xcode projesini açmak gerekmeyebilir. Buna karşılık gerçek iOS derlemesi, imza ve dağıtım zinciri hâlâ ayrı.</p>
<h2 id="preview">Önizleme nasıl çalışıyor?</h2>
<p>OpenAI yardım belgesine göre kullanıcı bir Codex Cloud görevinde oluşturmak istediği iPhone veya iPad uygulamasını tarif edip önizleme istiyor. Görev tamamlandığında etkileşimli görünüm tarayıcıda açılabiliyor. Kullanıcı görünümü deneyip aynı görev üzerinden değişiklik bildirebiliyor. Telefonda deneme için bulut ortamına sahip hesabın oturumu ve görev bağlantısı gerekiyor.</p>
<p>Önizleme, temel ekran yerleşimini ve akışın erken hâlini değerlendirmeye yardımcı olabilir. Fakat tarayıcı görünümüyle gerçek iOS çalışma zamanı aynı değil. Kamera, Bluetooth, bildirimler veya işletim sistemi izinleri gibi cihaz özellikleri için ayrıca gerçek cihaz testi gerekebilir; OpenAI belgesi bütün yerel API’lerin desteklendiğini söylemiyor.</p>
<h2 id="support">Hangi platformlar destekleniyor?</h2>
<p>Belgede destek, iPhone ve iPad arayüzleri için SwiftUI’nin bir alt kümesi olarak sınırlandırılıyor. Bu ifade SwiftUI’nin tamamının ya da uygulamanın her bağımlılığının otomatik çalışacağı anlamına gelmiyor. Özel yerel kütüphaneler veya donanım entegrasyonları önizlemede eksik davranabilir.</p>
<p>Android ve Apple Watch önizlemeleri desteklenmiyor. Bu nedenle özelliği “her tür telefon uygulaması artık Mac olmadan tamamlanabiliyor” diye anlatmak doğru olmaz. Açıklanan kullanım, iPhone/iPad arayüzlerini tarayıcıda denemek ve aynı iş akışında Codex’e geri bildirim vermek.</p>
<h2 id="install">Bağlantıyı açmak uygulamayı cihaza yükler mi?</h2>
<p>Hayır. OpenAI açıkça, önizleme bağlantısını açmanın uygulamayı yüklemediğini belirtiyor. Native uygulamayı derlemek, imzalamak ve cihaza kurmak için Mac üzerinde Xcode gerekiyor. Dolayısıyla bu özellik App Store’a yayınlama sürecini veya gerçek cihaz testini ortadan kaldırmıyor.</p>
<p>Test sırasında geliştiriciler oturum açma, farklı ekran boyutları, erişilebilirlik, ağ kesintisi ve izin istekleri gibi durumları gerçek cihazda da kontrol etmeli. Önizleme bir prototipte geri bildirim döngüsünü kısaltabilir; yayın öncesi kalite, güvenlik ve mağaza şartlarının sorumluluğu geliştiricide kalıyor.</p>
<h2 id="access">Kimler kullanabiliyor?</h2>
<p>OpenAI yardım sayfası özelliği, Codex Cloud erişimi bulunan ChatGPT Plus, Pro ve Business kullanıcıları için anlatıyor. Plan adı tek başına yeterli olmayabilir; hesabın uygunluğu, yayımlanmış bulut ortamı ve görev ayarları da erişimi etkileyebilir. Kurumlarda yönetici izinleri ayrıca belirleyici olabilir.</p>
<p>Yeni akış, SwiftUI ile ilk arayüz taslağını hızlıca sınamak isteyen geliştiricilere yarayabilir. Gerçek uygulamayı derleme ve imzalama adımlarını atlamadığı için profesyonel teslim zincirinin tamamını otomatikleştirmiyor. Beklentiyi bu ayrımla kurmak, demo önizlemesini bitmiş ürün sanmayı önler.</p>
<section class="quick-answer"><strong>Kısa cevap: Codex Cloud, desteklenen SwiftUI iPhone/iPad arayüzlerini tarayıcıda denemeye açıyor; uygulamayı derlemek, imzalamak ve yüklemek için Mac ile Xcode gerekiyor.</strong><p>Android ve Apple Watch önizlemesi desteklenmiyor. Gerçek cihaz ve yayın testleri ayrıca yapılmalı.</p></section>'''
},
{
"slug":"samsung-isocell-hpu-200mp-sensor-seri-uretim","category":"mobil","label":"Mobil",
"title":"Samsung ISOCELL HPU: 200 MP sensör 1/1,1 inç boyutuyla seri üretimde",
"description":"Samsung’un ISOCELL HPU sensörü 0,7 mikrometre pikselleri ve 1/1,1 inç optik formatıyla seri üretimde. Bu teknik bilgiler belirli bir telefonun kamerasını veya fotoğraf kalitesini doğrulamıyor.",
"image":"/assets/magazine/samsung-isocell-hpu-official.jpg","width":1200,"height":630,
"alt":"Samsung ISOCELL HPU 200 megapiksel görüntü sensörüne ait resmî ürün görseli",
"caption":'Görsel: <a href="https://semiconductor.samsung.com/image-sensor/mobile-image-sensor/isocell-hpu/" target="_blank" rel="noopener">Samsung Semiconductor</a>.',
"aside":[("Teknik özellikler","#specs"),("Piksel boyutu ne anlatıyor?","#pixels"),("Video ve odak sınırları","#video"),("Telefonlara etkisi","#phones")],
"sources":[("Samsung Semiconductor — ISOCELL HPU ürün sayfası","https://semiconductor.samsung.com/image-sensor/mobile-image-sensor/isocell-hpu/")],
"body":'''<p><strong>Samsung Semiconductor, 200 megapiksel ISOCELL HPU mobil görüntü sensörünü seri üretim durumunda listeliyor. Sensör 1/1,1 inç optik formatı ve 0,7 mikrometre piksel boyutuyla öne çıkıyor. Samsung’un ürün sayfası bu bileşeni kullanacak belirli bir telefonu açıklamıyor; dolayısıyla duyurudan yeni bir Galaxy modeli hakkında kesin sonuç çıkarmak mümkün değil.</strong></p>
<p>Akıllı telefon kameralarında çözünürlük kadar sensör alanı, lens, görüntü işleme ve cihazın ısı tasarımı da önem taşıyor. 200 MP etiketi tek başına fotoğrafın daha iyi olacağını göstermiyor. HPU’nun ölçüleri telefon üreticilerine yüksek çözünürlüklü bir bileşen seçeneği sunuyor; son kullanıcıya yansıması ise sensörün hangi cihazda ve nasıl kullanıldığına bağlı.</p>
<h2 id="specs">Açıklanan teknik özellikler</h2>
<p>Samsung sayfasında etkili çözünürlük 16.384 × 12.288 piksel, yani 200 MP; optik format 1/1,1 inç ve piksel boyutu 0,7 μm olarak veriliyor. Şirket D-VTG, Dual Slope Gain, Smart ISO Pro ve tetrapiksel yapı gibi teknolojileri de listeliyor. Bunlar bileşenin tasarım özellikleri; gerçek telefon kamerasının sonucunu tek başına belirlemiyor.</p>
<h2 id="pixels">0,7 mikrometre piksel ne anlama geliyor?</h2>
<p>Fiziksel olarak daha geniş piksel, eşit koşullarda daha çok ışık toplama potansiyeli sunabilir. Ancak sensör alanı, renk filtresi, okuma devresi, lens açıklığı, pozlama ve görüntü birleştirme algoritmaları da fotoğrafı etkiler. Samsung, piksel alanının önceki HPU’ya göre yüzde 36 büyüdüğünü ve bunun ışık duyarlılığına katkı verdiğini belirtiyor. Bu, üreticinin açıklaması; bağımsız ve aynı koşullarda yapılmış bir fotoğraf testi değil.</p>
<p>200 MP sensörler yüksek çözünürlüklü çekimin yanında birden fazla piksel bilgisini birleştirerek daha küçük çıktı üretebilir. Hangi modların sunulacağı telefondaki işlemci ve kamera yazılımına bağlı. Samsung ürün sayfası bir cihazın varsayılan çekim çözünürlüğünü veya piksel birleştirme ayarını açıklamıyor.</p>
<h2 id="video">Video ve otomatik odak özellikleri</h2>
<p>Ürün sayfası farklı çözünürlük ve kare hızlarında video yetenekleri sıralıyor. Yüksek kare hızında sensörün bütün piksel odaklama özelliklerinin aynı anda kullanılacağı varsayılamaz; modlar donanım ve okuma koşullarına göre değişebilir. Telefon üreticisi işlemci, depolama, ısı ve yazılıma bağlı olarak daha sınırlı kayıt seçenekleri de sunabilir.</p>
<p>Aynı sebeple sensörün seri üretimde olması, bileşenin belirli bir telefonda hemen satışa çıkacağı anlamına gelmiyor. Bir üreticinin sensörü seçmesi, cihaza entegre etmesi ve ürünü duyurması ayrı adımlar. Kamuya açık sayfada müşteri veya model adı verilmediği için gelecek telefon söylentilerini doğrulanmış bilgiye eklemiyoruz.</p>
<h2 id="phones">Telefon alacak kullanıcı neyi beklemeli?</h2>
<p>Satın alma kararında yalnızca megapiksel değerine değil, farklı ışık koşullarındaki örnek fotoğraflara, odak hızına, video seçeneklerine ve bağımsız incelemelere bakmak daha sağlıklı. Aynı sensörü kullanan iki telefonda lens, yazılım ve işlemci farklı olduğundan sonuçlar da değişebilir. HPU’nun teknik bilgileri bileşen düzeyinde haber değeri taşıyor; tamamlanmış bir telefon incelemesinin yerini tutmuyor.</p>
<section class="quick-answer"><strong>Kısa cevap: Samsung ISOCELL HPU, 1/1,1 inç formatlı 200 MP mobil sensör ve ürün sayfasında seri üretimde.</strong><p>0,7 μm piksel boyutu açıklanan özelliklerden biri. Samsung bu sayfada sensörü kullanacak telefonu duyurmadı; kamera kalitesi yalnızca çözünürlükten çıkarılamaz.</p></section>'''
},
{
"slug":"moore-threads-mtt-s6000-ai-hizlandirici-musa-2026","category":"bilgisayar","label":"Bilgisayar",
"title":"Moore Threads MTT S6000’i tanıttı: ürün hedefi ve belirsiz kalan noktalar",
"description":"Moore Threads, MTT S6000’i büyük yapay zekâ modellerinin eğitimi ve çıkarımı için konumlandırıyor. Şirket müşteri görüşmelerinden söz ediyor; bağımsız performans ve satış geliri henüz açıklanmadı.",
"image":"/assets/magazine/moore-threads-ai-servers-cc-by.jpg","width":768,"height":1024,
"alt":"Veri merkezindeki sunucu rafları; fotoğraftaki donanım MTT S6000 değil",
"caption":'Temsili veri merkezi fotoğrafı: bugeaters / <a href="https://www.flickr.com/photos/45778851@N00/3025911233" target="_blank" rel="noopener">Flickr</a>, <a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>. Fotoğraf MTT S6000 ürününü göstermiyor.',
"aside":[("S6000 ne için tasarlandı?","#purpose"),("Duyurudaki ürün ailesi","#family"),("Satış ve performans durumu","#evidence"),("Alıcıların izlemesi gerekenler","#buyers")],
"sources":[("Moore Threads — ürün duyurusu borsa bildirimi (Çince PDF)","https://static.cninfo.com.cn/finalpage/2026-12-29/1225752532.PDF#page=1"),("China News Service — MUSA Developer Conference galeri","https://www.chinanews.com/tp/hd2011/2026/12-29/1215172.shtml")],
"body":'''<p><strong>Çinli grafik işlemci üreticisi Moore Threads, 2026 MUSA Geliştirici Konferansı’nda MTT S6000’i ve başka yapay zekâ altyapısı ürünlerini tanıttı. Şirket S6000’i büyük modellerin eğitimi ve çıkarımı için konumlandırıyor. Borsa bildirimi müşteri teknik görüşmelerinden söz ederken, duyurulan ürünler için henüz satış geliri oluşmadığını belirtiyor; bağımsız performans testi sunmuyor.</strong></p>
<p>Yapay zekâ hesaplama talebi, hızlandırıcı tedarikini teknoloji ve jeopolitik gündeme taşıdı. Moore Threads gibi Çin merkezli üreticiler yerel donanım ve yazılım ekosistemi oluşturmaya çalışıyor. Ancak “yerli alternatif” olmak, ürünün diğer hızlandırıcılarla performans, maliyet, yazılım uyumu veya erişilebilirlik açısından eşdeğer olduğunu tek başına kanıtlamıyor.</p>
<h2 id="purpose">S6000 hangi iş yüklerine yönelik?</h2>
<p>Şirket MTT S6000’i büyük yapay zekâ modellerinin eğitimi ve çıkarımı için geliştirilen veri merkezi ürünleri arasında sayıyor. Eğitim, model parametrelerini geniş hesaplama işlerinde güncelleme; çıkarım ise eğitilmiş modelin yeni istekleri yanıtlama aşaması. Bellek, paralel işlem, bağlantı ve yazılım beklentileri bu iki kullanımda farklılaşabiliyor.</p>
<p>Moore Threads 100 bin hızlandırıcılı kümeler için teknik destek yaklaşımını da duyuruyor. Bu rakam şirketin ürün ailesi ve altyapı planına ilişkin beyanı; bağımsız kurulmuş, sonuçları yayımlanmış 100 bin S6000’lik bir sistemin kanıtı değil. Açıklama, ürünün bellek kapasitesi, güç tüketimi veya bağımsız kıyas sonuçlarını bu iddiayla birlikte sunmuyor.</p>
<h2 id="family">Duyuruda hangi diğer ürünler var?</h2>
<p>Borsa bildiriminde MTT T1000 ve ilgili yapay zekâ altyapısı ürünleri ile MTT S180 ve MTT X500 de sayılıyor. Şirketin hızlandırıcı, sunucu ve kümelenmiş sistem bileşenlerini birlikte geliştirme planı tek bir karttan daha geniş bir portföye işaret ediyor. Fakat ürün adlarının duyurulması, her modelin hemen satışta olduğu veya aynı pazarlarda bulunacağı anlamına gelmez.</p>
<p>Donanımın yanında yazılım ekosistemi de belirleyici. Kurumların model çerçevelerini, sürücüleri ve dağıtık eğitim araçlarını yeni bir hızlandırıcıya taşıması gerekiyor. Şirket MUSA yazılım platformuyla ürünleri ilişkilendiriyor; dış geliştiricilerin uyumluluk ve uzun vadeli destek deneyimini ölçen bağımsız veriler ayrıca gerekli.</p>
<h2 id="evidence">Satış, erişim ve performans hakkında bilinenler</h2>
<p>Moore Threads’in yatırımcı bildirimine göre ürünler duyuru tarihinde müşterilerle teknik koordinasyon ve sipariş gereksinimi görüşmeleri aşamasında; henüz satış geliri üretmemiş. Bu ifade kesin sevkiyat takvimi ya da tamamlanmış sipariş listesi değildir. Ürünlerin ticari ölçeği sonraki finansal raporlar ve müşteri açıklamalarıyla anlaşılabilir.</p>
<p>Bağımsız laboratuvar kıyasları olmadan kartın başka hızlandırıcıları geçtiğini söylemek doğru olmaz. Model, hassasiyet biçimi, bellek, yazılım sürümü, güç sınırı ve ağ altyapısı sonucu etkiler. Bu yüzden şirketin performans ve küme ölçeği iddiaları ölçülmüş sonuçlardan ayrı tutulmalı. Duyuruda Türkiye satış tarihi veya fiyatı da verilmedi.</p>
<h2 id="buyers">Satın alma değerlendirmesinde hangi sorular sorulmalı?</h2>
<p>Kurumlar teknik özellik belgesini, desteklenen çerçeveleri, sürücü ve MUSA sürüm uyumunu, garanti koşullarını, tedarik takvimini ve toplam maliyeti yazılı istemeli. Ürünü kendi model ve veri hattında küçük bir pilotla denemek, sunumlarda verilen genel sayılardan daha anlamlıdır. Bu ayrıntılar kamuya açık biçimde netleşmeden S6000 için kesin rekabet ya da bulunabilirlik hükmü vermek mümkün değil.</p>
<section class="quick-answer"><strong>Kısa cevap: MTT S6000, Moore Threads’in büyük model eğitimi ve çıkarımı için tanıttığı hızlandırıcı; şirket açıklaması henüz satış veya bağımsız performans kanıtı sunmuyor.</strong><p>Ürün ailesi geniş bir altyapı planının parçası. Fiyat, erişim, uyumluluk ve gerçek iş yükü performansı için sonraki açıklamalar beklenmeli.</p></section>'''
},
{
"slug":"lg-gram-pro-2027-17-inc-rtx-5060-ces","category":"bilgisayar","label":"Bilgisayar",
"title":"LG, 1,57 kg’lık RTX 5060’lı 17 inç gram Pro’yu CES 2027’de gösterecek",
"description":"LG’nin 2027 gram Pro duyurusunda 17, 16 ve 14 inç modeller bulunuyor. Fiyat, Türkiye satış tarihi ve bağımsız pil ya da performans sonuçları açıklanmış değil.",
"image":"/assets/magazine/lg-gram-pro-2027-official.jpg","width":2000,"height":1125,
"alt":"LG gram Pro 2027 dizüstü bilgisayar serisinin resmî ürün görseli",
"caption":'Görsel: <a href="https://www.lg.com/us/newsroom/media-entertainment/lg-electronics-to-unveil-lg-gram-pro-lineup-led-by-worlds-lightest-17-inch-aerominum-laptop-at-ces-2027" target="_blank" rel="noopener">LG Electronics</a>.',
"aside":[("Yeni seride hangi boyutlar var?","#models"),("17 inç RTX 5060 modeli","#17-inch"),("Yapay zekâ ve güvenlik","#ai"),("Fiyat ve satış bilgisi","#availability")],
"sources":[("LG Newsroom — 2027 gram Pro serisi","https://www.lg.com/us/newsroom/media-entertainment/lg-electronics-to-unveil-lg-gram-pro-lineup-led-by-worlds-lightest-17-inch-aerominum-laptop-at-ces-2027"),("CES — 2027 fuar bilgileri","https://www.ces.tech/attend/")],
"body":'''<p><strong>LG Electronics, CES 2027 öncesinde gram Pro dizüstü bilgisayar serisini duyurdu. Üst model 17 inç ekranı NVIDIA GeForce RTX 5060 Laptop GPU ile birleştiriyor ve şirket verisine göre 1.570 gram ağırlığında. Seride 16 ve 14 inç modeller de bulunuyor; LG 14 inç OLED seçeneğini 950 gram olarak açıklıyor. Türkiye fiyatı ve satış tarihi henüz paylaşılmadı.</strong></p>
<p>Yeni seri, büyük ekranda çalışma alanı ile taşınabilirliği birleştirme iddiasında. 17 inç ve ayrık grafik işlemcili ince bir dizüstünün gerçek pil ömrü, fan sesi ve sürdürülebilir performansı tamamlanmış cihaz testleriyle anlaşılır. LG’nin duyurusu bazı konfigürasyonları ve ağırlıkları veriyor; karşılaştırmalı test veya ölçülmüş pil süresi yayımlamıyor.</p>
<h2 id="models">2027 gram Pro ailesinde neler var?</h2>
<p>LG; 17 inç ekranlı iki seçenek, 16 inç OLED ve 14 inç OLED model duyurdu. Ekran çözünürlüğü ve panel özellikleri modele göre değişiyor. Yeni kasada şirketin Aerominum adını verdiği malzeme kullanılıyor. Ürün ailesindeki bütün model kodları, donanım seçenekleri ve ülkelerde satılacak konfigürasyonlar aynı olmayabilir.</p>
<p>14 inç model için belirtilen 950 gram ağırlık, OLED ekran ve çift fanlı soğutma gibi özelliklerle birlikte açıklanmış. Bu, LG’nin önceki nesille yaptığı şirket içi karşılaştırma; bağımsız bir ölçüm sonucu değil. Farklı işlemci ve depolama seçeneklerinin nihai ağırlığı değiştirip değiştirmeyeceği bölgesel ürün listeleri yayımlandığında netleşecek.</p>
<h2 id="17-inch">RTX 5060’lı büyük ekran kime hitap ediyor?</h2>
<p>RTX 5060 Laptop GPU seçeneği, dizüstünde grafik hızlandırma isteyen kullanıcıları hedefliyor. Büyük ekran tasarım ve çok pencereli çalışma için daha geniş alan sağlayabilir. Ancak GPU adı ve ekran ölçüsü tek başına oyun kare hızı, render süresi veya AI iş yükü performansını göstermez. Güç limiti, soğutma, işlemci, bellek ve sürücüler sonucu değiştirir.</p>
<p>LG 17 inç modeli “dünyanın en hafif 17 inç Aerominum dizüstü bilgisayarı” olarak tanımlıyor. Bu, şirketin belirlediği karşılaştırma kapsamındaki pazarlama iddiası; bağımsız test kuruluşunun onayı gibi sunulmamalı. Bütün dizüstü sınıfları arasında en hafif cihaz olduğu anlamına da gelmiyor.</p>
<h2 id="ai">gram Claw ve veri koruma iddiaları</h2>
<p>LG, gram Claw adlı üretkenlik özelliğini de duyurdu. Şirketin örneğinde cihaz üstünde e-posta, takvim ve belgeler aranıyor; ihtiyaç duyulduğunda bulut AI’dan haber alınarak toplantı özeti ve görev notları hazırlanıyor. Bu, üreticinin tarif ettiği bir akış. Desteklenen uygulamalar, ülke erişimi ve gerçek kullanım doğruluğu bağımsız inceleme gerektiriyor.</p>
<p>LG ayrıca hassas bilgi filtresi, güç kablosu ayrılınca uyarı ve Secure Lock üzerinden uzaktan kilitleme veya veri silme özelliklerinden söz ediyor. Bu işlevlerin hangi hesap, internet bağlantısı ve bölgesel servis şartlarında çalıştığı satın alma öncesi kontrol edilmeli. “Cihaz üstü AI” ifadesi tüm verilerin mutlaka yerel kaldığını göstermiyor; duyuruda bulut AI kullanımından da bahsediliyor.</p>
<h2 id="availability">Türkiye fiyatı ve satış tarihi açıklandı mı?</h2>
<p>29 Aralık tarihli basın duyurusu, LG’nin seriyi CES 2027’de tanıtacağını söylüyor. Bu, Türkiye’de satışa başlama tarihi değildir. Basın metninde Türkiye fiyatı ve yerel çıkış takvimi bulunmuyor; bu nedenle fiyat tahmini veya mağaza tarihi eklemiyoruz.</p>
<p>Satın almayı düşünenler, ürünler satışa yaklaştığında model kodunu, Türkiye’de sunulan donanımı, garanti ve servis koşullarını, bağımsız pil testini ve RTX 5060’ın güç limitini karşılaştırmalı. İnce kasalı güçlü dizüstülerde prize bağlı performansla pil kullanımındaki davranış farklılaşabilir.</p>
<section class="quick-answer"><strong>Kısa cevap: LG, CES 2027’de 17 inç RTX 5060’lı ve şirket verisine göre 1,57 kg gram Pro modelini gösterecek.</strong><p>Seride 16 ve 14 inç seçenekleri de var. Türkiye fiyatı ve satış tarihi henüz duyurulmadı; performans ölçümleri için bağımsız testler beklenmeli.</p></section>'''
}
]

# Reuse only the stable article-template helpers from the previously published generator.
template_source = (ROOT / "scripts/publish_20261228_gemini_five_news.py").read_text("utf-8")
template_ast = ast.parse(template_source)
helpers = [node for node in template_ast.body if isinstance(node, ast.FunctionDef) and node.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())
for i, article in enumerate(ARTICLES):
    article["stamp"] = f"2026-12-30T12:{5-i:02d}:00+03:00"

home_path = PUBLIC / "index.html"
# Re-running this script removes any matching article cards before inserting them again.
for rel in ("index.html", "haberler/index.html", *(f"{a['category']}/index.html" for a in ARTICLES)):
    path = PUBLIC / rel
    html = path.read_text("utf-8")
    for a in ARTICLES:
        html = html.replace(card(a), "")
    path.write_text(html, "utf-8")
home = home_path.read_text("utf-8")
for a in reversed(ARTICLES):
    image_path = PUBLIC / a["image"].lstrip("/")
    if not image_path.is_file():
        raise FileNotFoundError(a["image"])
    (PUBLIC / a["slug"]).mkdir(parents=True, exist_ok=True)
    (PUBLIC / a["slug"] / "index.html").write_text(make_page(a, home), "utf-8")
    for rel in ("index.html", "haberler/index.html", f"{a['category']}/index.html"):
        path = PUBLIC / rel
        html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(a), path.read_text("utf-8"), count=1)
        if count != 1:
            raise RuntimeError(f"No article feed in {rel}")
        path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^"]*".*?</article>', home[track:], re.S))
if len(slides) < len(ARTICLES):
    raise RuntimeError("Expected at least five homepage slide slots")
for index in reversed(range(len(ARTICLES))):
    m = slides[index]
    start, end = track + m.start(), track + m.end()
    home = home[:start] + card(ARTICLES[index], slide=True, lead=index == 0) + home[end:]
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
print("Created five sourced articles, homepage carousel, ticker, category/archive cards and sitemap entries.")

