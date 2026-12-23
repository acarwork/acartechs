"""Publish an original report on Apple's December 21 security updates."""
from html import escape
from pathlib import Path
import json
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "apple-ios-27-3-1-uc-guvenlik-acigini-kapatiyor-eski-iphone-yamasi"
TITLE = "Apple iOS 27.3.1 ile üç açığı kapattı: Eski iPhone’lara hangi yama geldi?"
DESCRIPTION = (
    "Apple’ın 21 Aralık güncellemeleri üç açığı gideriyor; hedefli saldırı uyarısının kapsamı, "
    "uyumlu iPhone ve iPad’ler ve eski cihazlara çıkan yamalar."
)
IMAGE = "/assets/magazine/apple-iphone-18-pro-press.jpg"
APPLE_SECURITY = "https://support.apple.com/en-us/150281"
APPLE_RELEASES = "https://support.apple.com/en-us/100100"
APPLE_IOS18 = "https://support.apple.com/en-us/150283"
APPLE_IPADOS26 = "https://support.apple.com/en-us/150282"
APPLE_IPADOS17 = "https://support.apple.com/en-us/150284"
APPLE_UPDATE = "https://support.apple.com/en-us/118575"
APPLE_IMAGE = "https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/"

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
head = head.replace(' class="active"', "")
schema = {
    "@context": "https://schema.org", "@type": "Article", "headline": TITLE,
    "description": DESCRIPTION, "mainEntityOfPage": f"https://acartechs.com/{SLUG}/",
    "image": f"https://acartechs.com{IMAGE}", "inLanguage": "tr-TR",
    "author": {"@type": "Organization", "name": "Acartechs Editör", "url": "https://acartechs.com/yazar/acartechs-editor/"},
    "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"},
    "datePublished": "2026-12-22",
}
head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/mobil/">Mobil</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/mobil/">Mobil</a><time datetime="2026-12-22">22 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="653" height="915" fetchpriority="high" alt="Bordo renkli iPhone 18 Pro ve iPhone 18 Pro Max’in ön ve arka yüzleri"></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Apple, 21 Aralık’ta iOS 27.3.1 ve iPadOS 27.3.1’i yayımladı. Şirket bu sürümlerde üç güvenlik sorununu giderdi; bunlardan yalnızca biri için, iOS 27.3 öncesinde belirli kişileri hedef alan gelişmiş bir saldırıda kullanılmış olabileceğine dair rapor bulunduğunu açıkladı. Aynı gün bazı eski iPhone ve iPad’lere de ayrı güvenlik güncellemeleri çıktı.</strong></p>
<p>Bu ayrım önemli: Apple’ın “hedefli saldırıda kullanılmış olabilir” uyarısı MobileBackup bileşenindeki SQLite açığına ait. BoringSSL ve WebKit sorunları için aynı istismar bilgisini paylaşmıyor. Dolayısıyla güncellemeyi geciktirmemek yerinde olsa da duyuruyu bütün iPhone’ların saldırı altında olduğu şeklinde okumak doğru değil.</p>
<h2 id="who-gets-which">Cihazınıza hangi sürüm geliyor?</h2>
<p>Apple’ın güvenlik sürümleri listesi, cihaz nesline göre farklı paketleri gösteriyor. iPhone 11 ve daha yeni modeller ile belirli iPad’ler için ana sürüm iOS 27.3.1 veya iPadOS 27.3.1. Daha eski cihazlar aynı gün başka sürüm numaraları aldı; bu eski paketlerin güvenlik notunda BoringSSL sertifika doğrulama düzeltmesi listeleniyor.</p>
<div class="table-wrap"><table><thead><tr><th>Cihaz grubu</th><th>Apple’ın 21 Aralık’ta listelediği sürüm</th><th>Güvenlik notu</th></tr></thead><tbody>
<tr><th>iPhone 11 ve sonrası; desteklenen yeni iPad’ler</th><td>iOS 27.3.1 / iPadOS 27.3.1</td><td>BoringSSL, MobileBackup ve WebKit düzeltmeleri</td></tr>
<tr><th>iPhone XS, XS Max, XR ve iPad 7. nesil</th><td>iOS 18.7.13 / iPadOS 18.7.13</td><td>BoringSSL sertifika doğrulaması</td></tr>
<tr><th>iPad Pro 12,9 inç 3. nesil, iPad Pro 11 inç 1. nesil, iPad Air 3, iPad 8 ve iPad mini 5</th><td>iPadOS 26.7.5</td><td>BoringSSL sertifika doğrulaması</td></tr>
<tr><th>iPad Pro 12,9 inç 2. nesil, iPad Pro 10,5 inç ve iPad 6. nesil</th><td>iPadOS 17.7.12</td><td>BoringSSL sertifika doğrulaması</td></tr>
</tbody></table></div>
<p>Tablodaki eski cihaz paketleri, 27.3.1’in üç düzeltmesini aynen içeriyor diye sunulmamalı: Apple’ın ilgili güvenlik sayfalarında bu sürümler için listelenen başlık BoringSSL. Öte yandan listede iPhone 11 ve sonrası için 21 Aralık tarihli ayrı bir iOS 26.x paketi bulunmaması, bu cihazların artık desteklenmediğini göstermez; Apple o modeller için 27.3.1’i listeliyor.</p>
<h2 id="three-issues">Üç güvenlik sorunu ne yapabiliyordu?</h2>
<h3>BoringSSL: sertifika doğrulama hatası</h3>
<p>Apple, ayrıcalıklı bir ağ konumundaki saldırganın ağ trafiğini araya girerek görebilme ihtimalinden söz ediyor. Bu ifade, aynı ağa bağlanan herhangi bir kişinin tüm trafiği otomatik biçimde okuyabildiği anlamına gelmiyor; saldırganın konumu ve sertifika doğrulama kusurunun koşulları önem taşıyor. Düzeltme, sertifikaların doğrulanma biçimini iyileştiriyor. Aynı BoringSSL açığı, iOS 18.7.13, iPadOS 26.7.5 ve iPadOS 17.7.12 notlarında da yer alıyor.</p>
<h3>MobileBackup: hazırlanmış SQLite verisi</h3>
<p>Apple’a göre özel hazırlanmış bir SQLite verisinin işlenmesi kod çalıştırmaya yol açabilirdi. Şirket, bu sorunun iOS 27.3’ten önce belirli kişileri hedefleyen “son derece sofistike” bir saldırıda kullanılmış olabileceğine dair rapor aldığını belirtiyor. Yama, yedekleme sırasında SQLite veritabanlarının işlenebildiği klasörleri kısıtlıyor. Bu not, her yedekleme dosyasının tehlikeli olduğu veya genel çapta bir saldırı yaşandığı anlamına gelmiyor.</p>
<h3>WebKit: Private Relay açıkken IP adresi</h3>
<p>WebKit kusuru, bir web sitesinin Private Relay açıkken kullanıcının IP adresini belirleyebilmesine imkân tanıyabilirdi. Apple, sorunu durum yönetimini iyileştirerek giderdi. Duyuru, hesabın veya kullanıcının bütün bilgilerinin açığa çıktığını söylemiyor; tarif edilen etki IP adresinin belirlenmesi.</p>
<section class="quick-answer"><strong>En çok kimlerin hızlıca kontrol etmesi gerekir?</strong><p>iPhone veya iPad’i desteklenen sürüm grubundaysa, özellikle yedekleme ve web kullanımı yapan herkes güncelleme ekranını kontrol etmeli. Apple’ın hedefli istismar raporu MobileBackup açığına ve iOS 27.3 öncesindeki belirli hedeflere ilişkin; tek başına genel kullanıcıların cihazlarının ele geçirildiğini göstermez.</p></section>
<h2 id="install">Güncelleme nasıl kontrol edilir?</h2>
<ol><li>Önemli verilerinizin yedeğini alın.</li><li>Cihazı güce bağlayın ve Wi-Fi ağına geçin.</li><li><strong>Ayarlar → Genel → Yazılım Güncelleme</strong> yolunu açın.</li><li>Cihazınız için sunulan sürüm ve güvenlik notunu kontrol edip ekrandaki yönergeleri izleyin.</li></ol>
<p>Apple, kablosuz güncelleme öncesinde yedek, güç ve internet bağlantısı öneriyor. Güncelleme görünmüyorsa cihaz modelini ve mevcut işletim sistemi sürümünü kontrol edin; destek listesinde aynı cihaz için başka bir sürüm numarası olabilir. iOS 27.3.1’i yükleyemeyen eski bir iPhone için yeni cihaz sürümünü zorla yüklemeye çalışmak yerine Apple’ın model bazlı güvenlik listesine bakın.</p>
<p>Apple’ın 21 Aralık sayfası, macOS, watchOS, tvOS, visionOS ve Safari için de çeşitli sürümler listeliyor. Bu haber iPhone ve iPad paketlerine odaklanıyor; Mac veya Apple Watch kullananlar kendi ürünlerinin güncelleme satırını ayrıca kontrol etmeli.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{APPLE_SECURITY}" target="_blank" rel="noopener">Apple — iOS 27.3.1 ve iPadOS 27.3.1 güvenlik içeriği</a></li>
<li><a href="{APPLE_RELEASES}" target="_blank" rel="noopener">Apple — Güvenlik sürümleri ve cihazlara göre güncelleme listesi</a></li>
<li><a href="{APPLE_IOS18}" target="_blank" rel="noopener">Apple — iOS 18.7.13 ve iPadOS 18.7.13</a></li>
<li><a href="{APPLE_IPADOS26}" target="_blank" rel="noopener">Apple — iPadOS 26.7.5</a></li>
<li><a href="{APPLE_IPADOS17}" target="_blank" rel="noopener">Apple — iPadOS 17.7.12</a></li>
<li><a href="{APPLE_UPDATE}" target="_blank" rel="noopener">Apple — iPhone veya iPad’i güncelleme adımları</a></li>
<li><a href="{APPLE_IMAGE}" target="_blank" rel="noopener">Apple Newsroom — iPhone 18 Pro ürün görseli</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#who-gets-which">Cihazınıza hangi sürüm geliyor?</a><a class="side-link" href="#three-issues">Üç açığın etkisi</a><a class="side-link" href="#install">Güncellemeyi kontrol etme</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/mobil/">Mobil haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
