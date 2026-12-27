"""Publish a source-checked UYAP Vatandaş access and troubleshooting guide."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SLUG = "uyap-vatandas-giris-ve-dosya-gorunmeme-sorunlari"
TITLE = "UYAP Vatandaş’a giriş ve dosya görünmeme sorunları nasıl çözülür?"
DESCRIPTION = "UYAP Vatandaş’a güvenli giriş, sayfa açılmaması ve dosyanın listede görünmemesi için resmî kaynaklara dayalı teknik kontrol adımları."
IMAGE = "/assets/magazine/uyap-vatandas-portal-rehber.jpg"
DATE = "2026-12-27T20:06:00+03:00"
DATE_LABEL = "27 Aralık 2026"
EDEVLET = "https://www.turkiye.gov.tr/uyap-portali-vatandas-girisi"
UYAP = "https://vatandas.uyap.gov.tr/main/vatandas.jsp"
FAQ = "https://vatandas.uyap.gov.tr/main/vatandas/sss.jsp"
PHOTO = "https://commons.wikimedia.org/wiki/File:Man_uses_laptop.jpg"
LICENSE = "https://creativecommons.org/publicdomain/mark/1.0/"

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
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>7 dk okuma</span><span>Nasıl yapılır · Dijital hizmetler</span></div></header>
<figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{IMAGE}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{IMAGE}" width="1280" height="834" fetchpriority="high" alt="Bir kullanıcının dizüstü bilgisayardan çevrim içi portala erişmesi"></div><figcaption>Fotoğraf: Bill Branson, National Cancer Institute / <a href="{PHOTO}" target="_blank" rel="noopener">Wikimedia Commons</a>, <a href="{LICENSE}" target="_blank" rel="noopener">kamu malı</a>.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>UYAP Vatandaş’a giremiyorsanız önce adresi ve giriş yolunu doğrulayın; dosyanız listede görünmüyorsa bunun her zaman tarayıcı arızası olmadığını bilin. Aşağıdaki sıra, parola veya kişisel bilgi paylaşmadan temel teknik kontrolleri yapmanıza yardımcı olur.</strong></p>
<p>UYAP, Adalet Bakanlığının vatandaşların taraf oldukları adli ve idari yargı dosyalarını takip etmesi için sunduğu portaldır. e-Devlet şifresiyle erişimde görülebilen bilgi kapsamı, e-imza veya mobil imza kullanılan erişimle aynı olmayabilir. Bu yazı teknik kullanım rehberidir; dosyanızın hukuki durumu hakkında yorum veya hukuki danışmanlık değildir.</p>
<div class="quick-answer"><strong>Kısa yol:</strong><p>Giriş için e-Devlet’teki <a href="{EDEVLET}" target="_blank" rel="noopener">Adalet Bakanlığı UYAP Vatandaş Portal Girişi</a> hizmetini ya da <a href="https://vatandas.uyap.gov.tr/" target="_blank" rel="noopener">resmî UYAP Vatandaş portalını</a> kullanın. Sayfa açılmıyorsa güncel tarayıcı ve JavaScript’i kontrol edin; dosya görünmüyorsa önce hangi erişim yöntemiyle hangi bilgilerin gösterildiğini doğrulayın.</p></div>
<h2 id="official-address">1. Önce doğru ve resmî adrese gidin</h2>
<p>Arama sonuçlarındaki reklamlara, üçüncü taraf “UYAP giriş” uygulamalarına veya benzer alan adlarına tıklamak yerine adresi kendiniz yazın ya da bu sayfadaki resmî bağlantıları kullanın. e-Devlet hizmeti <strong>turkiye.gov.tr</strong>, vatandaş portalı ise <strong>vatandas.uyap.gov.tr</strong> alan adındadır. Kimlik numaranızı ve parolanızı yalnızca doğruladığınız resmî giriş ekranında kullanın.</p>
<p>UYAP’a erişmek için Acartechs veya başka bir aracı sitede hesabınızla oturum açmanız gerekmez. Hiç kimseyle e-Devlet parolanızı, SMS doğrulama kodunuzu, e-imza PIN’inizi veya ekran paylaşımı erişiminizi paylaşmayın.</p>
<h2 id="login">2. e-Devlet üzerinden giriş sırası</h2>
<ol><li><a href="{EDEVLET}" target="_blank" rel="noopener">UYAP Vatandaş Portal Girişi</a> hizmetini açın.</li><li>e-Devlet hesabınızda sunulan kimlik doğrulama seçeneklerinden size uygun olanla oturum açın. Hizmet sayfası e-Devlet şifresi, mobil imza, elektronik imza, T.C. kimlik kartı ve internet bankacılığı seçeneklerini listeliyor.</li><li>Kimlik doğrulaması tamamlanınca UYAP hizmetine geri döndüğünüzü ve adres çubuğunda resmî alan adının kaldığını kontrol edin.</li><li>Hizmete geçiş tamamlanmıyorsa aynı işlemi art arda çok sayıda sekmede denemeyin; açık UYAP/e-Devlet sekmelerini kapatıp resmî bağlantıdan yeniden başlayın.</li></ol>
<h2 id="page-not-opening">3. Sayfa açılmıyor, boş kalıyor veya giriş geri dönüyorsa</h2>
<ul><li>Tarayıcıyı güncelleyin ve cihazın tarih-saat ayarının otomatik olduğuna bakın. Eski bir sekmedeki oturum bağlantısı zaman aşımına uğramış olabilir.</li><li>Tarayıcı ayarlarında JavaScript’in kapalı olmadığını kontrol edin. e-Devlet hizmet sayfası JavaScript’in etkin olmasını istiyor.</li><li>Yalnızca UYAP ve e-Devlet için kayıtlı site verisi/çerezler bozulmuş olabilir. Önce gizli pencerede resmî adresi deneyin; sonuç değişirse ilgili sitelerin verisini temizleyip yeniden giriş yapın. Bu işlem oturumu kapatır.</li><li>Gizli pencerede çalışan sayfa bir eklentinin etkisini düşündürebilir. Reklam/izleme engelleyiciyi sadece resmî alan adında kısa süreli kapatıp deneyin; güvenlik korumasını tüm cihazda kapatmayın.</li><li>Başka güncel tarayıcıda veya güvendiğiniz başka bir ağda deneyerek sorunun tek tarayıcıda mı sürdüğünü ayırın. Kamuya açık Wi‑Fi’da kimlik bilgisi girmeyin.</li><li>e-İmza veya mobil imza kullanıyorsanız yalnızca o yöntemin resmî destek yönergelerini izleyin. Eski UYAP belgelerinde geçen Java, eklenti veya sürücü adımlarını e-Devlet şifresiyle yapılan standart girişe uygulamayın; yöntemler farklıdır.</li></ul>
<p>Hata mesajı sürüyorsa ekran görüntüsü paylaşmadan önce ad, T.C. kimlik numarası, dosya numarası, taraf bilgisi ve bildirimleri kapatın. Sorun tüm cihazlarda tekrarlanıyorsa UYAP’ın kendi yardım masasına başvurun; resmî portalda <strong>444 89 27</strong> ve <strong>vatandas@adalet.gov.tr</strong> iletişim bilgileri yayımlanıyor.</p>
<h2 id="file-missing">4. Dosya listede görünmüyorsa</h2>
<p>Önce doğru UYAP hizmetinde ve doğru hesapta olduğunuzu, dosyanın bulunduğu portal/mahkeme türünün seçili olduğunu kontrol edin. e-Devlet şifresiyle girişte, UYAP’ın açıklamasına göre vatandaşlar dosyaların belirli safahat/kapak bilgilerini görebilir; evrak içeriği veri güvenliği nedeniyle gösterilmeyebilir. E-imza veya mobil imza kullanan erişimle görülen kapsam farklı olabilir.</p>
<p>Bir dosyanın listede olmaması tek başına “dosya silindi”, “dava bitti” ya da “sistem bozuk” sonucunu vermez. Taraf veya vekil kaydı, dosyanın türü, kayıtların işlenme zamanı ve hizmetin sunduğu erişim kapsamı gibi farklı nedenler olabilir. Bu rehberden dosyanızın hukuki durumunu çıkarmayın; teknik kontroller sonuç vermiyorsa resmî UYAP yardım masasına, dosyanın esasına ilişkin sorular için ilgili yargı birimine başvurun.</p>
<h2 id="method">Hızlı sorun ayırma tablosu</h2>
<div class="table-wrap"><table><thead><tr><th>Belirti</th><th>İlk kontrol</th><th>Sonraki adım</th></tr></thead><tbody>
<tr><th>Resmî sayfa hiç açılmıyor</th><td>Alan adı, bağlantı ve güncel tarayıcı</td><td>Başka güncel tarayıcı/ağda deneyin; devam ederse UYAP destek</td></tr>
<tr><th>e-Devlet’ten geri dönüyor</th><td>JavaScript, oturum ve eski sekmeler</td><td>Resmî giriş bağlantısından temiz oturum başlatın</td></tr>
<tr><th>Dosya listede yok</th><td>Hesap, hizmet ve dosyanın bulunduğu yargı birimi</td><td>Erişim kapsamını kontrol edin; teknik değilse ilgili resmî birime sorun</td></tr>
<tr><th>Evrak açılmıyor</th><td>e-Devlet ile e-imza/mobil imza erişimi farkı</td><td>UYAP’ın güncel yöntem açıklamasına ve destek kanalına bakın</td></tr>
</tbody></table></div>
<h2 id="questions">Sık sorulanlar</h2>
<h3>UYAP Vatandaş için Java yüklemem gerekiyor mu?</h3><p>e-Devlet şifresiyle yapılan standart web girişini eski e-imza kılavuzlarıyla karıştırmayın. UYAP’ın eski destek belgelerinde e-imza uygulaması, sürücü veya Java ile ilgili yönergeler bulunabilir; bunlar her giriş yöntemine uygulanmaz. Kullandığınız e-imza/mobil imza yöntemi için güncel resmî talimatı izleyin.</p>
<h3>e-Devlet’te dosyanın evrakları neden görünmüyor?</h3><p>UYAP, e-Devlet şifresiyle erişimde kişisel veri güvenliği nedeniyle evrak içeriğinin görünmeyebileceğini açıklıyor. Görünen bilgi kapsamı giriş yöntemine göre değişebilir; dosyanız hakkında hukuki sonuç çıkarmayın.</p>
<h3>UYAP destek hattı nedir?</h3><p>UYAP Vatandaş portalının yayımladığı iletişim bilgileri: 444 89 27 ve vatandaş@adalet.gov.tr. Numarayı aramadan önce resmî UYAP portalındaki iletişim sayfasından tekrar doğrulayın.</p>
<section class="source-note"><h2>Resmî kaynaklar</h2><ul><li><a href="{EDEVLET}" target="_blank" rel="noopener">e-Devlet — UYAP Vatandaş Portal Girişi</a></li><li><a href="{UYAP}" target="_blank" rel="noopener">UYAP — Vatandaş Portalı ve erişim kapsamı</a></li><li><a href="{FAQ}" target="_blank" rel="noopener">UYAP — Sıkça Sorulan Sorular</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu rehberde</h2><a class="side-link" href="#official-address">Resmî adres</a><a class="side-link" href="#login">e-Devlet ile giriş</a><a class="side-link" href="#page-not-opening">Sayfa açılmıyor</a><a class="side-link" href="#file-missing">Dosya görünmüyor</a><a class="side-link" href="#method">Sorun ayırma tablosu</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/rehberler/">Diğer rehberler →</a><a class="side-link" href="/teknoloji/">Teknoloji haberleri →</a></section></aside></div></article></div></main>'''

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
