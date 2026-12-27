"""Publish an official-source guide to e-Devlet 2FA SMS and SIM blocks."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SLUG = "e-devlet-sms-kodu-gelmiyor-sim-kart-bloke-cozumu"
TITLE = "e-Devlet SMS kodu gelmiyor: SIM kart blokesi nasıl çözülür?"
DESCRIPTION = "e-Devlet iki aşamalı girişinde SMS kodu gelmiyorsa resmî kontrol adımları, yedek kod kullanımı ve SIM kart blokesi için doğrulama yolları."
IMAGE = "/assets/magazine/edevlet-sms-kodu-telefon.jpg"
DATE = "2026-12-27T20:23:00+03:00"
DATE_LABEL = "27 Aralık 2026"
TWO_FACTOR = "https://www.turkiye.gov.tr/2fa-tanitim"
FAQ = "https://www.turkiye.gov.tr/bilgilendirme?konu=ikiAsamaliGiris"
SMS_HELP = "https://www.turkiye.gov.tr/iletisim?hizli=CozumMerkeziV2&nodeId=300"
BLOCK_HELP = "https://www.turkiye.gov.tr/iletisim?hizli=CozumMerkeziV2&nodeId=359"
PHOTO = "https://commons.wikimedia.org/wiki/File:Smartphone_Use.jpg"
LICENSE = "https://creativecommons.org/publicdomain/zero/1.0/"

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
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Nasıl yapılır · Hesap güvenliği</span></div></header>
<figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{IMAGE}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{IMAGE}" width="1280" height="853" fetchpriority="high" alt="Bir kişinin elinde akıllı telefon; ekranda kişisel bilgi veya doğrulama kodu görünmüyor"></div><figcaption>Fotoğraf: Océanos y dados / <a href="{PHOTO}" target="_blank" rel="noopener">Wikimedia Commons</a>, <a href="{LICENSE}" target="_blank" rel="noopener">CC0</a>.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>e-Devlet’in iki aşamalı girişinde SMS gelmiyorsa, önce ekranda görünen telefon numarasını ve yeniden gönderme süresini kontrol edin. SIM kartı yakın zamanda değiştirdiyseniz ayrıca SIM blokesi oluşmuş olabilir; bu durum sıradan SMS gecikmesiyle aynı şey değildir.</strong></p>
<p>Aşağıdaki adımlar e-Devlet Kapısı’nın yayımladığı güncel yardım bilgilerine dayanıyor. Kodunuzu, parolanızı veya yedek kodunuzu kimseye göndermeyin. Acartechs bu bilgileri istemez; hesabınıza giriş yapmaz ve resmî işlemleri sizin yerinize gerçekleştirmez.</p>
<section class="quick-answer"><strong>Önce şu ayrımı yapın:</strong><p>Ekran yalnızca kod bekliyorsa numara, süre, telefon mesaj filtresi ve şebekeyi kontrol edin. “SIM kart bloke” uyarısı görüyorsanız kodu tekrar istemek tek başına yeterli olmaz; kimliğinizi e-Devlet’in sunduğu resmî yöntemlerden biriyle yeniden doğrulamanız gerekir.</p></section>
<h2 id="sms-check">1. SMS kodu gelmiyorsa sırayla kontrol edin</h2>
<ol><li><strong>Ekrandaki telefon numarasını kontrol edin.</strong> e-Devlet, kodun kimlikle doğrulanmış telefon numarasına gönderildiğini belirtiyor. Numaranın ekranda gösterilen bölümü güncel değilse kodu tekrar tekrar istemek çözüm olmaz.</li><li><strong>Bekleme süresinin bitmesini bekleyin.</strong> Doğrulama ekranındaki sayaç tamamlanınca “Tekrar Gönder” düğmesi etkinleşir. Süre dolmadan çok sayıda talep göndermeyin; sadece ekrandaki yeniden gönderme seçeneğini kullanın.</li><li><strong>Mesajlar uygulamasındaki filtreleri açın.</strong> SMS engelleyen uygulamayı ve mesajların spam/engellenenler klasörünü kontrol edin. e-Devlet’in yardım sayfası bu kontrolleri öneriyor.</li><li><strong>Telefonun şebekesini ve hattın SMS ayarını doğrulayın.</strong> Şebeke yoksa veya operatör hattın kısa mesaj alımını kısıtladıysa, operatörünüzden SMS ayarlarını kontrol etmesini isteyin.</li><li><strong>Varsa daha önce aldığınız yedek kodu kullanın.</strong> e-Devlet yedek kodları SMS veya kayıtlı cihaza erişilemediğinde kullanılabilen alternatif olarak açıklıyor. Kullanılmamış bir kodunuz yoksa üçüncü taraflardan kod satın almayın veya istemeyin.</li></ol>
<h2 id="sim-block">2. SIM kart blokesi ne zaman oluşur?</h2>
<p>e-Devlet’in açıklamasına göre iki aşamalı girişi açık bir hesapta SIM kart değişikliği yapıldığında güvenlik nedeniyle SIM blokesi uygulanabilir. Ekranda açıkça bloke uyarısı varsa, bu durumu normal SMS gecikmesi gibi değerlendirmeyin ve aynı numaraya tekrar kod gönderme denemeleriyle uğraşmayın.</p>
<h2 id="unblock">3. SIM blokesi için resmî doğrulama yolları</h2>
<p>e-Devlet’in iki aşamalı giriş sayfası blokeyi kaldırmak için aşağıdaki yolları listeliyor. Bunların kullanılabilirliği cihazınıza, hesabınızda önceden tanımlı bilgilere ve elinizdeki kimlik/imza aracına göre değişebilir:</p>
<ul><li><strong>NFC ile kimlik doğrulama:</strong> NFC destekli telefon ve çipli T.C. kimlik kartıyla e-Devlet’in kimlik doğrulama adımlarını tamamlayın.</li><li><strong>Doğrulanmış kurtarma e-postası:</strong> Hesabınıza önceden eklenmiş ve doğrulanmış kurtarma e-posta adresine kod gönderme seçeneği sunuluyorsa onu kullanın. E-posta adresinizi bu aşamada üçüncü taraf bir sayfaya girmeyin.</li><li><strong>İmza veya kimlik kartı:</strong> Mobil imza, elektronik imza ya da çipli kimlik kartı ile resmî giriş ekranının sunduğu doğrulamayı tamamlayın.</li><li><strong>Yüz yüze/ATM seçenekleri:</strong> Resmî sayfa PTT şubelerini ve Garanti BBVA müşterileri için Garanti Bankası ATM’lerini de belirtiyor. Gitmeden önce güncel hizmet ve gerekli belgeleri e-Devlet’in resmî sayfasından teyit edin.</li></ul>
<p>Doğrulama yöntemleri değişebileceği için internetteki eski anlatımlardaki menü sırası veya alternatifleri kesin kabul etmeyin. En güncel liste <a href="{TWO_FACTOR}" target="_blank" rel="noopener">e-Devlet İki Aşamalı Giriş sayfasında</a> ve <a href="{BLOCK_HELP}" target="_blank" rel="noopener">SIM bloke yardım başlığında</a>.</p>
<h2 id="after-login">4. Hesaba yeniden girince neyi güncelleyin?</h2>
<p>Giriş sağlandıktan sonra e-Devlet Kapısı’ndaki “Şifre ve Güvenlik Ayarlarım” bölümünden kayıtlı telefonunuzu ve iki aşamalı giriş ayarınızı kontrol edin. Daha önce oluşturduğunuz yedek kodlar kaybolduysa ya da başkasının eline geçmiş olabileceğini düşünüyorsanız resmî menüden yeni kod üretin ve güvenli yerde saklayın. Her yedek kodu bir kez kullanın; kodları mesajlaşma gruplarında, e-postada veya ekran görüntüsünde açık bırakmayın.</p>
<h2 id="quick-table">Belirtiye göre doğru adım</h2>
<div class="table-wrap"><table><thead><tr><th>Gördüğünüz durum</th><th>İlk yapılacak</th><th>Kaçının</th></tr></thead><tbody>
<tr><th>SMS gelmedi, bloke yazmıyor</th><td>Numara, sayaç, spam/engellenenler, şebeke ve operatör SMS ayarı</td><td>Art arda kod istemek veya kodu başkasına iletmek</td></tr>
<tr><th>SIM bloke uyarısı var</th><td>e-Devlet’in resmî kimlik doğrulama yollarından uygun olanı seçin</td><td>Üçüncü taraf “bloke kaldırma” sitelerine bilgi vermek</td></tr>
<tr><th>Telefon veya numaraya erişemiyorsunuz</th><td>Önceden alınmış yedek kod veya resmî alternatif doğrulama seçenekleri</td><td>Bir başkasının hesabından işlem yapmak</td></tr>
</tbody></table></div>
<h2 id="questions">Sık sorulanlar</h2>
<h3>SMS gecikmesi SIM blokesi anlamına mı gelir?</h3><p>Hayır. Kodun ulaşmaması tek başına SIM blokesi olduğunu göstermez. SIM değişikliğini takiben e-Devlet ekranında bloke uyarısı görmeniz ayrı bir durumdur.</p>
<h3>Yedek kodum yoksa internetten yeni kod alabilir miyim?</h3><p>Yedek kodlar hesap içindeki iki aşamalı giriş ayarlarından oluşturulur. Bir site veya kişi sizden e-Devlet parolanızı, kimlik numaranızı ya da mevcut kodunuzu isterse paylaşmayın; yalnızca resmî e-Devlet bağlantılarını kullanın.</p>
<h3>Destek sayfasına nasıl ulaşırım?</h3><p>Önce <a href="{TWO_FACTOR}" target="_blank" rel="noopener">İki Aşamalı Giriş sayfasını</a>, ardından <a href="{FAQ}" target="_blank" rel="noopener">e-Devlet’in iki aşamalı giriş sık sorulan sorularını</a> açın. Resmî giriş ekranındaki bilgi ve seçenekler, üçüncü taraf rehberlerdeki ekran görüntülerinden daha güncel olabilir.</p>
<section class="source-note"><h2>Resmî kaynaklar</h2><ul><li><a href="{TWO_FACTOR}" target="_blank" rel="noopener">e-Devlet Kapısı — İki Aşamalı Giriş Nedir? (yedek kod ve SIM blokesi)</a></li><li><a href="{FAQ}" target="_blank" rel="noopener">e-Devlet Kapısı — İki aşamalı giriş sıkça sorulanlar</a></li><li><a href="{SMS_HELP}" target="_blank" rel="noopener">e-Devlet Hızlı Çözüm Merkezi — Doğrulama kodu gelmiyor</a></li><li><a href="{BLOCK_HELP}" target="_blank" rel="noopener">e-Devlet Hızlı Çözüm Merkezi — SMS ve SIM bloke yardımı</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu rehberde</h2><a class="side-link" href="#sms-check">SMS kontrolü</a><a class="side-link" href="#sim-block">SIM blokesi</a><a class="side-link" href="#unblock">Blokeyi kaldırma</a><a class="side-link" href="#after-login">Hesaba girince</a><a class="side-link" href="#quick-table">Hızlı sorun tablosu</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/rehberler/">Diğer rehberler →</a><a class="side-link" href="/teknoloji/">Teknoloji haberleri →</a></section></aside></div></article></div></main>'''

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
