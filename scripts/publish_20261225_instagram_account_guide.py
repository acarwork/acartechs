"""Publish the first Acartechs practical guide in the Rehberler section."""
from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SLUG = "instagram-hesabi-nasil-dondurulur-ve-kalici-silinir"
TITLE = "Instagram hesabı nasıl dondurulur veya kalıcı olarak silinir?"
DESCRIPTION = "Instagram hesabına ara vermek ile hesabı kalıcı silmek arasındaki farkı, Hesaplar Merkezi adımlarını ve işlem öncesi veri yedekleme uyarılarını açıklıyoruz."
IMAGE = "/assets/magazine/instagram-accounts-center-meta.png"
DATE = "2026-12-25"
DATE_LABEL = "25 Aralık 2026"
SOURCE_DEACTIVATE = "https://help.instagram.com/728869160569983/"
SOURCE_DELETE = "https://help.instagram.com/139886812848894/"
SOURCE_LOGIN = "https://www.instagram.com/accounts/password/reset/"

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
    "datePublished": DATE,
}
head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/rehberler/">Rehberler</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/rehberler/">Rehberler</a><time datetime="{DATE}">{DATE_LABEL}</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Nasıl yapılır · Mobil</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="960" height="836" fetchpriority="high" alt="Meta Accounts Center uygulama ekranında hesap ayarları menüsü"><figcaption>Ekran görüntüsü: Meta Newsroom (2023). Hesap ayarlarının menü adı ve görünümü güncellenmiş olabilir.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Instagram’a bir süre ara vermek istiyorsanız hesabı geçici olarak dondurabilirsiniz. Hesabı kalıcı silme ise ayrı bir işlemdir ve ekranda belirtilen iptal süresi dolduktan sonra profiliniz ile içerikleriniz geri getirilemeyebilir. Karar vermeden önce hesabın doğru olduğundan emin olun ve saklamak istediğiniz bilgilerin bir kopyasını indirin.</strong></p>
<p>Meta, hesap dondurma ve silme işlemlerini Hesaplar Merkezi’ndeki “Devre dışı bırakma veya silme” bölümünden yönetiyor. Menü adı ve sırası uygulama sürümüne, dile ve hesap ayarlarının gösterimine göre farklılık gösterebilir; aşağıdaki alternatif yolları da kontrol edin. [Son kontrol: {DATE_LABEL}]</p>
<div class="table-wrap"><table><thead><tr><th>Seçenek</th><th>Ne olur?</th><th>Geri dönüş</th></tr></thead><tbody>
<tr><th>Geçici dondurma</th><td>Profil, fotoğraflar, yorumlar ve beğeniler yeniden etkinleştirene kadar gizlenir.</td><td>Hesaba tekrar giriş yaparak yeniden etkinleştirebilirsiniz. Meta, dondurmayı haftada bir kez yapabileceğinizi belirtiyor.</td></tr>
<tr><th>Kalıcı silme</th><td>Silme talebi işleme alınır; iptal süresi geçince profil ve içerikler kalıcı olarak kaldırılır.</td><td>İptal süresi bölgeye göre değişebilir. Son onay ekranında verilen tarihi okuyup not edin.</td></tr>
</tbody></table></div>
<h2 id="before">İşlemden önce bunları kontrol edin</h2>
<ol><li><strong>Doğru Instagram profilinde olduğunuzu doğrulayın.</strong> Hesaplar Merkezi’nde birden fazla profil varsa yanlış hesabı seçmek kolaydır.</li><li><strong>Giriş bilgilerinizi hazır tutun.</strong> Dondurma veya silme adımlarında parola ya da ek doğrulama istenebilir. Şifrenizi hatırlamıyorsanız önce resmî hesap kurtarma akışını kullanın.</li><li><strong>Fotoğraf ve diğer verilerinizi saklamak istiyorsanız kopya indirin.</strong> Silme tamamlandıktan sonra Instagram’ın veri dışa aktarma aracına erişemeyebilirsiniz.</li><li><strong>Dondurma ile silmeyi karıştırmayın.</strong> Birkaç hafta ara vermek istiyorsanız “Hesabı devre dışı bırak”; hesabı kapatmak istiyorsanız “Hesabı sil” seçeneğini seçin.</li></ol>
<h2 id="deactivate">Instagram hesabını geçici olarak dondurma</h2>
<ol><li>Instagram’da profilinize girin ve menüyü açın.</li><li><strong>Hesaplar Merkezi</strong>’ni seçin. Bazı hesaplarda bu alan “Meta Hesabı” veya hesap yönetimi adıyla görünebilir.</li><li>Şu yollardan ekranda bulunanı izleyin: <strong>Kişisel detaylar → Hesap sahipliği ve kontrolü</strong> veya <strong>Hesapları yönet</strong>.</li><li><strong>Devre dışı bırakma veya silme</strong> bölümünü açıp dondurmak istediğiniz Instagram profilini seçin.</li><li><strong>Hesabı devre dışı bırak</strong> seçeneğini işaretleyin, devam edin ve ekrandaki doğrulamaları tamamlayın.</li><li>Son onaydan önce seçili profilin doğru olduğunu tekrar kontrol edin.</li></ol>
<p>Dondurulan profil, fotoğraflar, yorumlar ve beğeniler yeniden giriş yapana kadar gizlenir. Hesabı yeniden açmak için Instagram’a giriş yapın. Dondurmayı yeniden yapmak isterseniz Meta’nın haftalık sınırını göz önünde bulundurun.</p>
<p><a class="more-link" href="{SOURCE_DEACTIVATE}" target="_blank" rel="noopener">Instagram’ın geçici dondurma yönergesini açın →</a></p>
<h2 id="delete">Instagram hesabını kalıcı silme</h2>
<ol><li>Yukarıdaki adımlarla <strong>Hesaplar Merkezi → Devre dışı bırakma veya silme</strong> bölümünü açın ve silmek istediğiniz profili seçin.</li><li><strong>Hesabı sil</strong> seçeneğini işaretleyin. “Hesabı devre dışı bırak” seçeneği geçici dondurmadır; silme amacıyla onu seçmeyin.</li><li>Devam ekranlarında silinecek hesabı ve açıklanan sonuçları okuyun. İstenen parola veya güvenlik doğrulamasını tamamlayın.</li><li>Son ekranda gösterilen iptal/silinme tarihini not edin. Bu süre bölgeye göre değişebildiğinden herkes için sabit bir gün sayısı varsaymayın.</li><li>Hâlâ emin değilseniz son onayı vermeyin; hesabı dondurmak geçici bir seçenektir.</li></ol>
<p>Silme talebini iptal etmek istiyorsanız Meta’nın gösterdiği süre dolmadan hesaba giriş yapıp ekrandaki iptal adımlarını izleyin. Süre geçtikten sonra hesap ve içerikler kalıcı biçimde silinebilir. Başka cihazlarda açık oturumlar veya bağlı Meta profilleri konusunda da silme ekranındaki açıklamayı okuyun.</p>
<p><a class="more-link" href="{SOURCE_DELETE}" target="_blank" rel="noopener">Instagram’ın silme ve dondurma yönergesini açın →</a></p>
<h2 id="forgot-password">Şifremi bilmiyorsam ne yapmalıyım?</h2>
<p>Hesabı dondurmak veya silmek için giriş yapmanız gerekir. Şifrenizi hatırlamıyorsanız Instagram’ın “Şifreni mi unuttun?” akışını kullanın; hesabınıza bağlı e-posta adresi veya telefon numarasına erişiminiz olduğundan emin olun. Parolanızı ya da doğrulama kodunuzu üçüncü taraf bir siteye vermeyin.</p>
<p><a class="more-link" href="{SOURCE_LOGIN}" target="_blank" rel="noopener">Instagram’ın giriş yardımı sayfasını açın →</a></p>
<h2 id="common-questions">Sık sorulanlar</h2>
<h3>Dondurunca fotoğraflarım silinir mi?</h3><p>Meta’ya göre profiliniz, fotoğraflarınız, yorumlarınız ve beğenileriniz yeniden etkinleştirene kadar gizlenir; dondurma kalıcı silme değildir.</p>
<h3>Hesabı silmeden önce içeriklerimi indirebilir miyim?</h3><p>Evet. Meta, silmeden önce Instagram’ın bilgi dışa aktarma aracından bir kopya almanızı öneriyor. İndirme talebini silme işlemini başlatmadan önce verin.</p>
<h3>Silme işlemi tam olarak kaç gün sürer?</h3><p>Meta, iptal süresinin bölgeye göre değişebileceğini belirtiyor. Bu nedenle başka sitelerdeki sabit gün sayıları yerine kendi hesabınızda gösterilen son tarihi esas alın.</p>
<section class="quick-answer"><strong>Kısa cevap: Bir süre ara vermek için “Hesabı devre dışı bırak”, kalıcı kapatmak için “Hesabı sil” seçeneğini kullanın.</strong><p>Silmeden önce verilerinizi indirin ve son onay ekranındaki iptal tarihini not edin. Menü adları değişebileceği için Instagram’ın güncel yardım sayfasını da kontrol edin.</p></section>
<section class="source-note"><h2>Resmî kaynaklar</h2><ul><li><a href="{SOURCE_DEACTIVATE}" target="_blank" rel="noopener">Instagram — Profili geçici olarak dondurma</a></li><li><a href="{SOURCE_DELETE}" target="_blank" rel="noopener">Instagram — Profili kalıcı silme veya dondurma</a></li><li><a href="{SOURCE_LOGIN}" target="_blank" rel="noopener">Instagram — Giriş yapma yardımı</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu rehberde</h2><a class="side-link" href="#before">İşlem öncesi kontrol listesi</a><a class="side-link" href="#deactivate">Geçici dondurma adımları</a><a class="side-link" href="#delete">Kalıcı silme adımları</a><a class="side-link" href="#forgot-password">Şifre ve giriş yardımı</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/mobil/">Mobil haberleri →</a><a class="side-link" href="/rehberler/">Diğer rehberler →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
