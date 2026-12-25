"""Publish an original practical guide to Facebook deactivation and deletion."""
from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SLUG = "facebook-hesabi-nasil-dondurulur-ve-kalici-silinir"
TITLE = "Facebook hesabı nasıl dondurulur veya kalıcı olarak silinir?"
DESCRIPTION = "Facebook hesabını geçici olarak dondurma ve kalıcı silme farkı; telefondan ve bilgisayardan izlenecek Hesaplar Merkezi adımları, veri yedeği ve dikkat edilmesi gerekenler."
IMAGE = "/assets/magazine/facebook-deactivate-delete-guide.svg"
DATE = "2026-12-25"
DATE_LABEL = "25 Aralık 2026"
SOURCE_DEACTIVATE = "https://www.facebook.com/help/214376678584711"
SOURCE_DELETE = "https://www.facebook.com/help/224562897555674"
SOURCE_DOWNLOAD = "https://www.facebook.com/help/212802592074644"
SOURCE_RECOVERY = "https://www.facebook.com/login/identify"
SOURCE_AP = "https://apnews.com/article/de2f6bd8bfc4fb0626c952e48117d16c"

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
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>7 dk okuma</span><span>Nasıl yapılır · Sosyal medya</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1600" height="900" fetchpriority="high" alt="Facebook hesabını geçici dondurma ile kalıcı silme seçeneklerini karşılaştıran özgün rehber çizimi"></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Facebook’a ara vermek istiyorsanız hesabı geçici olarak dondurabilirsiniz; platformdan tamamen ayrılmaya karar verdiyseniz hesabı silme talebi verebilirsiniz. İki seçenek aynı yerde bulunsa da sonuçları farklıdır: dondurulan profil yeniden girişle etkinleştirilebilir, silme talebi ise Meta’nın gösterdiği iptal süresinden sonra kalıcı hâle gelir.</strong></p>
<p>Meta, bu işlemleri Hesaplar Merkezi’nde topluyor. Menülerin adı ve görünümü uygulama sürümüne, dile ve hesabınızın yapısına göre değişebilir. Bu nedenle aşağıdaki yol görünmüyorsa ayarlarda “Hesaplar Merkezi” ve “Devre dışı bırakma veya silme” ifadelerini arayın; son onay ekranındaki açıklamayı esas alın. [Son kontrol: {DATE_LABEL}]</p>
<div class="table-wrap"><table><thead><tr><th>Seçenek</th><th>Profil ve içerikler</th><th>Geri dönüş</th></tr></thead><tbody>
<tr><th>Hesabı dondurma</th><td>Profiliniz başkalarına görünmez; bazı bilgiler, örneğin daha önce gönderdiğiniz mesajlar, karşı tarafın gelen kutusunda kalabilir.</td><td>Facebook’a yeniden giriş yaparak hesabı etkinleştirebilirsiniz. Messenger’ı kullanmaya devam etme tercihi ayrıca gösterilebilir.</td></tr>
<tr><th>Hesabı silme</th><td>Silme süreci tamamlandığında profil, gönderiler ve eklediğiniz diğer içerikler kalıcı olarak kaldırılır. Başkalarına gönderilen bazı mesajlar görünmeye devam edebilir.</td><td>Meta’nın verdiği iptal süresi içinde talebi durdurabilirsiniz. Süre dolduktan sonra verileri geri almak mümkün olmayabilir.</td></tr>
</tbody></table></div>
<h2 id="before">Başlamadan önce kontrol edin</h2>
<ol><li><strong>Doğru profili seçtiğinizi doğrulayın.</strong> Bir Facebook hesabına ek profiller bağlıysa işlem ekranında kapatmak istediğiniz profilin seçili olduğuna bakın.</li><li><strong>Fotoğraf ve gönderilerinizi saklayın.</strong> Silme talebinden önce Facebook bilgilerinizin dışa aktarma talebini oluşturun. Dosya hazır bildirimi gelince indirin ve açıldığını kontrol edin; kopya elinizde olmadan silme onayı vermeyin. Hazırlanması zaman alabilir.</li><li><strong>Facebook ile giriş yaptığınız uygulamaları bulun.</strong> Oyun, alışveriş veya başka hizmetlerde “Facebook ile giriş yap” kullanıyorsanız, silmeden önce o hizmetlerde e-posta/parola gibi ayrı bir giriş yöntemi ekleyin. Facebook hesabı kapandığında bu oturumlara erişiminiz etkilenebilir.</li><li><strong>Sayfalar ve işletme varlıklarını kontrol edin.</strong> Bir Sayfanın tek tam yetkilisi sizseniz hesabın kapatılması Sayfaya erişimi etkileyebilir. Önce başka bir güvendiğiniz kişiye gerekli erişimi verin veya rol durumunu Meta ayarlarından doğrulayın.</li><li><strong>Messenger ve Meta Quest bağlantısını değerlendirin.</strong> Hesap silme, Messenger’a ve Facebook hesabıyla kullanılan bazı Meta hizmetlerine erişimi de etkileyebilir. Size gösterilen silme açıklamasını okuyun.</li></ol>
<p><a class="more-link" href="{SOURCE_DOWNLOAD}" target="_blank" rel="noopener">Facebook bilgilerinin kopyasını indirme yönergesi →</a></p>
<h2 id="mobile">Telefondan Facebook hesabını dondurma</h2>
<ol><li>Facebook uygulamasında sağ üstteki profil fotoğrafına veya menü düğmesine dokunun.</li><li><strong>Ayarlar ve gizlilik → Ayarlar</strong> bölümünü açın; ardından <strong>Hesaplar Merkezi</strong>’ne girin.</li><li><strong>Kişisel detaylar → Hesap sahipliği ve kontrolü → Devre dışı bırakma veya silme</strong> yolunu izleyin. Bazı sürümlerde önce “Daha fazlasını gör” ya da profil yönetimi seçilebilir.</li><li>İşlem yapılacak Facebook profilini seçin ve <strong>Hesabı devre dışı bırak</strong> seçeneğine dokunun.</li><li>Devam edin, istenen parola veya güvenlik doğrulamasını tamamlayın; son ekranda dondurma sonucunu okuyup onaylayın.</li></ol>
<p>Dondurma, hesabınızı silmez. Profil ve paylaşımlarınız yeniden etkinleştirene kadar başkalarına görünmez; daha önce gönderdiğiniz mesajların bazıları karşı tarafta kalabilir. Messenger için ayrıca devam etme seçeneği gösteriliyorsa tercihinizi dikkatle seçin. Ara verdiğiniz sırada başka uygulamalarda Facebook ile oturum açmanın hesabı yeniden etkinleştirmeye etkisini Meta’nın güncel yardım ekranında kontrol edin.</p>
<h2 id="desktop">Bilgisayardan hesabı dondurma</h2>
<ol><li>Facebook’ta profil fotoğrafınıza tıklayın ve <strong>Ayarlar ve gizlilik → Ayarlar</strong>’ı açın.</li><li>Ayarlar sayfasındaki <strong>Hesaplar Merkezi</strong> bağlantısına girin.</li><li><strong>Kişisel detaylar → Hesap sahipliği ve kontrolü → Devre dışı bırakma veya silme</strong> bölümünü açın.</li><li>Facebook profilini seçin, <strong>Hesabı devre dışı bırak</strong> seçeneğini işaretleyin ve ekrandaki adımları tamamlayın.</li></ol>
<p>Menü sırası hesabınızda farklıysa Meta’nın yardım sayfasını açın. Arayüzdeki son onay ve açıklamalar, hesabınız için geçerli seçenekleri gösterir.</p>
<h2 id="delete">Facebook hesabını kalıcı olarak silme</h2>
<ol><li>Telefon veya bilgisayarda <strong>Hesaplar Merkezi → Kişisel detaylar → Hesap sahipliği ve kontrolü → Devre dışı bırakma veya silme</strong> bölümüne gidin.</li><li>Silmek istediğiniz Facebook profilini seçin ve <strong>Hesabı sil</strong> seçeneğini işaretleyin. “Hesabı devre dışı bırak” geçici dondurmadır.</li><li>Facebook’un veriler, Messenger, bağlı hizmetler ve hesap erişimi hakkındaki uyarılarını okuyun. Gerekirse önce bilgi kopyanızı indirin.</li><li>İstenen parola veya güvenlik doğrulamasını tamamlayın. Son ekranda gösterilen talep iptal tarihini not edin.</li><li>Kararınızdan eminseniz onay verin. İptal süresi bitmeden fikrinizi değiştirirseniz Meta’nın hesabınıza giriş yaparak talebi iptal etme yönergesini izleyin.</li></ol>
<p>Meta’nın yardım içeriğinde iptal süresi ve silme işleminin tamamlanma zamanı açıklanır; bu değerler değişebileceğinden burada sabit gün sayısı vermiyoruz. Hesabınıza gösterilen tarih ve güncel yardım sayfası belirleyicidir. Silme başladıktan sonra bazı yedek kopyaların sistemlerden kaldırılması ek süre alabilir.</p>
<h2 id="messenger">Messenger, Sayfalar ve diğer girişler ne olur?</h2>
<p>Hesabı dondurmak Facebook profilinizi gizler, ancak Messenger’ı ayrı kullanmayı sürdürme seçeneği bulunabilir. Hesabı silmek Messenger erişimini de sona erdirebilir; daha önce gönderilmiş mesajlar alıcılarda görünmeye devam edebilir. Facebook ile giriş yaptığınız uygulamalar için de ilgili hizmetin kendi giriş ve hesap kurtarma seçeneklerini önceden kurun.</p>
<p>Yönettiğiniz Facebook Sayfalarının erişimini ayrıca gözden geçirin. Sayfanın tek tam yetkilisi sizseniz, hesap değişikliğinden önce yetkiyi başka bir yöneticiyle güvenli biçimde paylaşmak erişim kaybını önleyebilir. Bu adımların sonucu Sayfa türüne ve hesabınızdaki yetkilere bağlıdır; işletme varlıkları için Meta Business ayarlarını kontrol edin.</p>
<h2 id="forgot">Şifremi hatırlamıyorsam?</h2>
<p>Dondurma veya silme işlemini başlatmak için hesaba giriş yapmanız ve güvenlik doğrulamasını geçmeniz gerekebilir. Şifrenizi bilmiyorsanız önce Meta’nın resmi hesap bulma akışından e-posta adresi veya telefon numarasıyla hesabınızı bulun. Bu bağlantı erişim sorunları içindir; süresi dolmuş kalıcı silme talebini geri almaz. Giriş bağlantısı ya da doğrulama kodunu başka kişilerle paylaşmayın; benzer görünen üçüncü taraf sitelere Facebook parolanızı yazmayın.</p>
<p><a class="more-link" href="{SOURCE_RECOVERY}" target="_blank" rel="noopener">Facebook hesabını bulma ve giriş yardımı →</a></p>
<h2 id="questions">Sık sorulan sorular</h2>
<h3>Facebook hesabını dondurunca her şey silinir mi?</h3><p>Hayır. Dondurma geçici bir görünürlük ve kullanım tercihidir. Meta’ya göre profil ve içerikler yeniden etkinleştirene kadar gizlenir; bazı mesajlar alıcılarda görünmeye devam edebilir.</p>
<h3>Silme talebini geri alabilir miyim?</h3><p>Meta’nın hesabınız için tanıdığı iptal süresi içinde talebi durdurma seçeneği vardır. Bu sürenin bitiş tarihini son ekranda kontrol edin; süre geçtikten sonra içerikler geri getirilemeyebilir.</p>
<h3>Facebook hesabımı silersem Facebook ile açtığım hesaplar kapanır mı?</h3><p>Diğer hizmetlerdeki hesapların durumu hizmete göre değişir. Ancak Facebook ile giriş yöntemi kaybolabileceği için önce her hizmete ayrı giriş yöntemi ekleyin ve kurtarma e-postanızı doğrulayın.</p>
<section class="quick-answer"><strong>Kısa cevap: Geçici ara için “Hesabı devre dışı bırak”; Facebook’tan kalıcı olarak ayrılmak için “Hesabı sil” seçeneğini kullanın.</strong><p>Silmeden önce bilgilerinizi indirin, Facebook ile giriş yaptığınız hizmetleri ve yönettiğiniz Sayfaları kontrol edin, son ekrandaki iptal tarihini not edin.</p></section>
<section class="source-note"><h2>Resmî kaynaklar</h2><ul><li><a href="{SOURCE_DEACTIVATE}" target="_blank" rel="noopener">Facebook — Hesabı geçici olarak dondurma</a></li><li><a href="{SOURCE_DELETE}" target="_blank" rel="noopener">Facebook — Hesabı kalıcı silme</a></li><li><a href="{SOURCE_DOWNLOAD}" target="_blank" rel="noopener">Facebook — Bilgilerinizin kopyasını indirme</a></li><li><a href="{SOURCE_RECOVERY}" target="_blank" rel="noopener">Facebook — Hesap bulma ve giriş yardımı</a></li><li><a href="{SOURCE_AP}" target="_blank" rel="noopener">Associated Press — Meta hesaplarını devre dışı bırakma ve silme açıklaması</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu rehberde</h2><a class="side-link" href="#before">İşlem öncesi kontrol listesi</a><a class="side-link" href="#mobile">Telefondan dondurma</a><a class="side-link" href="#desktop">Bilgisayardan dondurma</a><a class="side-link" href="#delete">Kalıcı silme adımları</a><a class="side-link" href="#messenger">Messenger ve Sayfalar</a></section><section class="side-panel"><h2>İlgili rehber</h2><a class="side-link" href="/instagram-hesabi-nasil-dondurulur-ve-kalici-silinir/">Instagram hesabı nasıl dondurulur veya silinir? →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
