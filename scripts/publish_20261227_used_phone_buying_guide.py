"""Publish an original buyer-focused guide for checking a used phone."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SLUG = "ikinci-el-telefon-alirken-odeme-oncesi-kontrol-listesi"
TITLE = "İkinci el telefon alırken kontrol listesi: iPhone ve Android"
DESCRIPTION = "İkinci el telefon almadan önce hesap kilidini, ekranı, kamerayı, bağlantıyı ve pil bilgilerini satıcının yanında nasıl kontrol edeceğinizi anlatan pratik liste."
IMAGE = "/assets/magazine/used-phone-checking-commons.jpg"
DATE = "2026-12-27T19:56:27+03:00"
DATE_LABEL = "27 Aralık 2026"
APPLE_USED = "https://support.apple.com/tr-tr/104999"
APPLE_LOCK = "https://support.apple.com/tr-tr/108794"
GOOGLE_PROTECTION = "https://support.google.com/android/answer/9459346?hl=tr"
GOOGLE_RESET = "https://support.google.com/android/answer/6088915?hl=tr"
COMMONS = "https://commons.wikimedia.org/wiki/File:Using_Mobile_Phone_(47459577271).jpg"
LICENSE = "https://creativecommons.org/licenses/by/2.0/"

home = (PUBLIC / "index.html").read_text("utf-8")
head = home[:home.index("<main")]
footer = home[home.index("<footer"):]
head = re.sub(r"<title>.*?</title>", f"<title>{escape(TITLE)} · Acartechs</title>", head)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{escape(DESCRIPTION, quote=True)}">', head)
head = re.sub(r'<link rel="canonical"[^>]+>', f'<link rel="canonical" href="https://acartechs.com/{SLUG}/">', head)
head = re.sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="article">', head)
head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="https://acartechs.com/{SLUG}/">', head)
head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{escape(TITLE, quote=True)} · Acartechs">', head)
head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{escape(DESCRIPTION, quote=True)}">', head)
head = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="https://acartechs.com{IMAGE}">', head)
head = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{escape(TITLE, quote=True)} · Acartechs">', head)
head = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{escape(DESCRIPTION, quote=True)}">', head)
head = re.sub(r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="https://acartechs.com{IMAGE}">', head)
head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
head = head.replace(' class="active"', "")
schema = {
    "@context": "https://schema.org", "@type": "Article", "headline": TITLE,
    "description": DESCRIPTION, "mainEntityOfPage": f"https://acartechs.com/{SLUG}/",
    "image": f"https://acartechs.com{IMAGE}", "inLanguage": "tr-TR",
    "author": {"@type": "Organization", "name": "Acartechs Editör", "url": "https://acartechs.com/yazar/acartechs-editor/"},
    "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"},
    "datePublished": DATE,
}
head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/rehberler/">Rehberler</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/rehberler/">Rehberler</a><time datetime="{DATE}">{DATE_LABEL}</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>8 dk okuma</span><span>Nasıl yapılır · Mobil</span></div></header>
<figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{IMAGE}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{IMAGE}" width="1280" height="833" fetchpriority="high" alt="Bir kişinin elindeki akıllı telefonu kontrol ettiği gerçek fotoğraf"></div><figcaption>Fotoğraf: Dejan Krsmanovic / <a href="{COMMONS}" target="_blank" rel="noopener">Wikimedia Commons</a>, <a href="{LICENSE}" target="_blank" rel="noopener">CC BY 2.0</a>.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>İkinci el telefonun dış görünüşü iyi olsa bile ödeme öncesinde hesap kilidi, ekran, kamera ve bağlantı gibi temel işlevleri satıcının yanında kontrol edin. En kritik adım, cihazın önceki sahibinin hesabına bağlı kalmadığını doğrulamaktır: iPhone’da “iPhone Sahibine Kilitlendi” ekranı çıkarsa Apple satın almamanızı söylüyor; Android’de fabrika ayarlarına dönen korumalı cihaz önceki Google hesabını isteyebilir.</strong></p>
<p>Bu kontrol listesi iPhone ve farklı Android modellerinde uygulanabilecek kısa bir ön incelemedir; servis ekspertizi veya cihazın geçmişi için garanti değildir. Menü adları modele, işletim sistemi sürümüne ve üreticiye göre değişebilir. Kurulum veya ağ bağlantısı yavaşsa acele etmeyin; kontrol tamamlanamıyorsa ödeme kararını erteleyin.</p>
<h2 id="account-lock">1. Önce hesap kilidini kontrol edin</h2>
<p><strong>iPhone:</strong> Cihaz açıldığında “iPhone Sahibine Kilitlendi” uyarısı görürseniz ve satıcı yanınızdaysa, satıcının kendi Apple Hesabı ile Etkinleştirme Kilidi’ni kaldırmasını isteyin. Apple, kilit etkin durumdayken cihazı satın almamanızı söylüyor. Satıcı hesabını sizinle paylaşmamalı; işlemi kendi cihazında kendisi yapmalıdır.</p>
<p><strong>Android:</strong> Google’ın cihaz koruması etkin bir telefon fabrika ayarlarına döndürüldükten sonra önceki ekran kilidini veya bu cihazla eşitlenmiş Google hesaplarından birini isteyebilir. Satıcıdan hesabını cihazdan kaldırıp sıfırlamayı kendi yanında yapmasını isteyin. Kurulum eski sahibin hesabını soruyorsa cihazı teslim almayın; satıcı sorunu kendi hesabıyla çözmeden ödeme yapmayın.</p>
<p><strong>Ne zaman vazgeçmeli?</strong> Satıcı kilidi kaldıramıyor, kendi hesabını cihazdan çıkaramıyor veya kurulumu göstermeyi reddediyorsa “sonra hallederiz” sözüne güvenerek ödeme yapmayın. Hesap parolası, ekran PIN’i veya doğrulama kodunu satıcıdan alıp kullanmayın.</p>
<h2 id="reset">2. Sıfırlamayı ve ilk kurulumu birlikte görün</h2>
<p>Telefon zaten sıfırlanmışsa kurulum ekranında ilerleyin. iPhone’da “Merhaba” ekranı cihazın silindiğini gösterir; Apple, cihazı test etmek için ayarlama adımlarını tamamlamayı öneriyor. Android’de üreticiye göre farklılaşan kurulum adımlarını izleyin ve önceki hesaba ait kilit çıkmadığını görün. Kendi kişisel hesabınızı girmek zorunda değilsiniz; önce satıcının hesabının tamamen kaldırıldığı ve cihazın kurulum engeli vermediği doğrulansın.</p>
<p>Telefon sıfırlanmamışsa alıcı olarak tek başınıza sıfırlamayın. Satıcı kendi hesabıyla oturumu kapatıp cihazı kendi ekranından silsin; işlem sonrası kurulum ekranını birlikte kontrol edin. Google, korumalı cihazı ayarlardan sıfırlarken ekran kilidinin, düğmelerle kurtarma modundan sıfırlarken ise önceki Google hesabının istenebileceğini belirtiyor.</p>
<h2 id="physical">3. Ekran, kasa ve tuşlara bakın</h2>
<ul><li>Ekranı kapalı ve açık hâlde inceleyin: çatlak, kasa kenarından kalkma, belirgin renk lekesi veya görüntüde titreme var mı?</li><li>Parlaklığı yükseltip azaltın; beyaz, gri ve koyu bir ekranda yanık izi ya da anormal renk farkı arayın. Ekranın her bölgesine dokunarak kaydırma ve yazma tepkisini deneyin.</li><li>Ses ve güç düğmelerini, sessize alma anahtarını varsa, parmak izi okuyucuyu ve yüzle açmayı deneyin. Her modelde aynı biyometrik özellik bulunmadığını unutmayın.</li><li>Şarj girişini ve kablo bağlantısını kontrol edin. Kabloyu zorlamayın; bağlantı gevşekse veya cihaz aşırı ısınıyorsa incelemeyi bırakın.</li></ul>
<p>Bu gözlemler yalnızca o anda fark edilebilen sorunları gösterir. Dışarıdan temiz görünmesi sıvı teması veya geçmiş onarım olmadığını kanıtlamaz; suya dayanıklılık iddiasını da ikinci el cihaz için garanti saymayın.</p>
<h2 id="camera-audio">4. Kamera, mikrofon ve hoparlörü deneyin</h2>
<p>Ön ve arka kamerayla fotoğraf çekin; modelde varsa farklı lensleri tek tek açıp yakın ve uzaktaki bir nesneye odaklanmayı deneyin. Kısa video kaydedip oynatın. Böylece kamera, mikrofon ve hoparlör hakkında ilk kontrolü yapabilirsiniz. Görüntüde odak kaçırma, kamera açılırken hata, cızırtı veya kayıtta sesin gelmemesi varsa not edin.</p>
<p>Apple’ın ikinci el iPhone kontrol sayfası da kamerayla fotoğraf ve video çekmeyi, hoparlör ve mikrofonu denemeyi öneriyor. Android’de kamera seçenekleri ve tanılama araçları markaya göre değişir; tek bir menü yolunu bütün telefonlar için geçerli saymayın.</p>
<h2 id="network">5. SIM, arama, Wi‑Fi ve Bluetooth’u kontrol edin</h2>
<p>Kendi SIM kartınızı kullanmanız uygunsa telefona takıp şebekeye bağlanmayı, kısa bir arama yapmayı ve karşı tarafın sesini dinlemeyi deneyin. Wi‑Fi’ye bağlanın; mümkünse Bluetooth ile bildiğiniz bir kulaklığı eşleştirin. iPhone’da <strong>Ayarlar → Genel → Hakkında → Operatör Kilidi</strong> satırında “SIM sınırlaması yok” ifadesi, Apple’a göre cihazın belirli bir operatöre kilitli olmadığını gösterir. Android’de operatör ve SIM kilidi bilgisi üreticiye ve operatöre göre farklı yerde olabilir.</p>
<p>Bu denemeler arıza tespiti yerine geçmez. SIM/eSIM uyumu veya operatör kilidi konusunda emin değilseniz cihazın modelini ve kullanacağınız hattı operatörünüzle doğrulayın.</p>
<h2 id="battery-parts">6. Pil ve parça geçmişini modelin sunduğu kadar inceleyin</h2>
<p>Desteklenen iPhone modellerinde <strong>Ayarlar → Pil → Pil Sağlığı</strong> (yeni iOS sürümlerinde “Pil Sağlığı ve Şarj”) bölümünden maksimum kapasite ve önemli uyarılar görülebilir. <strong>Ayarlar → Genel → Hakkında</strong> altında bazı iPhone’larda “Parçalar ve Servis Geçmişi” de bulunur. Bu alan bütün modellerde aynı bilgiyi göstermez; Apple’ın açıklamasını cihazın modeli ve iOS sürümüyle birlikte okuyun.</p>
<p>Android telefonlarda pil yüzdesi, döngü sayısı ve parça geçmişi her markada aynı biçimde sunulmaz. Satıcı bir uygulamadaki tek bir yüzdeyi kesin sağlık raporu gibi gösterirse bunu kanıt saymayın. Pil hızla düşüyor, telefon beklenmedik biçimde kapanıyor veya pil/kasa şişkinliği şüphesi varsa cihazı kullanmayı ve şarj etmeyi bırakıp profesyonel servise danışın.</p>
<h2 id="identity">7. Model ve depolama bilgisini ilanla karşılaştırın</h2>
<p>Ayarlar’daki model adı, depolama kapasitesi ve cihazın fiziksel görünümü ilandaki bilgilerle uyuşuyor mu bakın. Kutu veya fatura gösteriliyorsa bunların tek başına cihazın geçmişini ya da sahipliğini kesin kanıtlamadığını akılda tutun. Seri numarası ve IMEI gibi tanımlayıcıları herkese açık fotoğraf veya mesajlarda paylaşmayın; bu rehber herhangi bir kayıt/çalıntı sorgusunun yerine geçmez.</p>
<h2 id="decision">Ödeme öncesi hızlı karar tablosu</h2>
<div class="table-wrap"><table><thead><tr><th>Kontrol</th><th>Devam edilebilir</th><th>Ödemeyi ertele / vazgeç</th></tr></thead><tbody>
<tr><th>Hesap kilidi</th><td>Satıcı kendi hesabını kaldırdı; cihaz kurulumda önceki hesaba takılmıyor.</td><td>Etkinleştirme Kilidi açık veya Android önceki hesabı istiyor.</td></tr>
<tr><th>İşlevler</th><td>Ekran, tuşlar, kamera, ses ve bağlantı temel denemelerde çalışıyor.</td><td>Satıcı test ettirmiyor ya da belirgin arıza var.</td></tr>
<tr><th>Bilgiler</th><td>Model ve depolama ilanla tutarlı; pil ve onarım bilgileri anlaşılır.</td><td>Model/ilan çelişkisi var veya önemli bir uyarı açıklanamıyor.</td></tr>
</tbody></table></div>
<p>Bir sorun gördüğünüzde fiyatı düşürüp hemen karar vermek yerine, önce arızanın ne olduğunu ve tamir maliyetini öğrenin. Özellikle hesap kilidini satıcı çözemiyorsa, diğer kontrollerin iyi çıkması bu engeli ortadan kaldırmaz.</p>
<h2 id="questions">Sık sorulanlar</h2>
<h3>iPhone’da “iPhone Sahibine Kilitlendi” yazıyorsa ne yapmalıyım?</h3><p>Apple, Etkinleştirme Kilidi etkin olan iPhone’u satın almamanızı öneriyor. Satıcı kendi hesabıyla kilidi kaldırmadan cihazı teslim almayın.</p>
<h3>Android telefonu sıfırlayıp almak yeterli mi?</h3><p>Hayır. Google’ın cihaz koruması, sıfırlama sonrasında önceki ekran kilidi veya daha önce eşitlenmiş bir Google hesabı bilgisi isteyebilir. Satıcı hesabını kaldırıp kurulumu sorunsuz tamamladığını göstermelidir.</p>
<h3>Satıcıdan hesap şifresini istemeli miyim?</h3><p>Hayır. Satıcı kendi hesabını cihazdan kendi eliyle kaldırmalı. Parola, PIN veya tek kullanımlık doğrulama kodunu paylaşmayın.</p>
<section class="quick-answer"><strong>Kısa cevap: Ödeme yapmadan önce hesabın cihazdan kaldırıldığını ve kurulumun eski sahibin bilgilerini istemediğini görün.</strong><p>Ardından ekranı, kamerayı, sesi, tuşları ve bağlantıları deneyin; pil/parça bilgilerini yalnızca modelin sunduğu ölçüde değerlendirin. Kontrol tamamlanmıyorsa acele etmeyin.</p></section>
<section class="source-note"><h2>Resmî kaynaklar</h2><ul><li><a href="{APPLE_USED}" target="_blank" rel="noopener">Apple — İkinci el bir iPhone satın almak istiyorsanız</a></li><li><a href="{APPLE_LOCK}" target="_blank" rel="noopener">Apple — iPhone ve iPad için Etkinleştirme Kilidi</a></li><li><a href="{GOOGLE_PROTECTION}" target="_blank" rel="noopener">Google Android Yardım — Cihazınızı izinsiz kullanıma karşı koruma</a></li><li><a href="{GOOGLE_RESET}" target="_blank" rel="noopener">Google Android Yardım — Android cihazı fabrika ayarlarına sıfırlama</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu rehberde</h2><a class="side-link" href="#account-lock">Hesap kilidi</a><a class="side-link" href="#reset">Sıfırlama ve kurulum</a><a class="side-link" href="#physical">Ekran ve kasa</a><a class="side-link" href="#camera-audio">Kamera ve ses</a><a class="side-link" href="#network">SIM ve bağlantı</a><a class="side-link" href="#battery-parts">Pil ve parça geçmişi</a><a class="side-link" href="#decision">Ödeme öncesi karar</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/mobil/">Mobil haberleri →</a><a class="side-link" href="/rehberler/">Diğer rehberler →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
sitemap = sitemap_path.read_text("utf-8")
url = f"https://acartechs.com/{SLUG}/"
if url not in sitemap:
    sitemap = sitemap.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
    sitemap_path.write_text(sitemap, "utf-8")

print(f"Wrote https://acartechs.com/{SLUG}/")
