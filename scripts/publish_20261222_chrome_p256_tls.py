"""Publish an original, source-checked report about Chrome's planned P-256 CA change."""
from html import escape
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "chrome-mart-2027-p256-ca-zincirlerini-reddetmeyi-planliyor"
TITLE = "Chrome, Mart 2027’de P-256 CA zincirlerini reddetmeyi planlıyor"
DESCRIPTION = (
    "Chrome’un 15 Mart 2027 planı, 90 günlük sertifikalar için 15 Aralık eşiği ve site sahiplerinin CA zincirinde kontrol etmesi gerekenler."
)
IMAGE = "/assets/magazine/chrome-p256-ca-chain-2026.webp"
CHROME_NOTICE = "https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o"
GOOGLE_BLOG = "https://blog.google/security/keeping-https-connections-safe-in-chrome/"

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

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yazilim/">Yazılım</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/yazilim/">Yazılım</a><time datetime="2026-12-22T16:00:00+03:00">22 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><span>Acartechs Editör</span><span>5 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1200" height="750" fetchpriority="high" alt="Web sitesi sertifikasından ara sertifikaya ve kök sertifikaya uzanan TLS zincirinin özgün illüstrasyonu"/><figcaption>TLS zincirinde son kullanıcı sertifikası ile CA sertifikalarının farkını gösteren özgün illüstrasyon.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Chrome, 15 Mart 2027 00.00 UTC’den (Türkiye saatiyle 03.00) itibaren zincirinde ECDSA P-256 anahtarlı bir CA bulunan genel web sertifikalarını reddetmeyi planlıyor. Takvim şimdiden önemli: Etkilenen bir CA’dan 15 Aralık 2026 veya sonrasında verilen 90 günlük sertifika, süresi dolmadan Chrome’da çalışmaz hâle gelebilir.</strong></p>
<p>Chrome Root Program’ın 4 Aralık duyurusu uygulama başlangıcını 15 Mart 2027 00.00 UTC olarak veriyor; Türkiye saatiyle bu 03.00’e denk geliyor. Google’ın 3 Aralık tarihli güvenlik yazısı 11 Aralık’ta güncellendi ve yerel olarak güvenilen özel PKI’ların bu değişiklik kapsamında olmadığını netleştirdi. Chrome tarih ve kapsamı değiştirebileceğini de söylüyor; bu nedenle geçiş planı kesin tarihli bir hazırlık olarak ele alınmalı, fakat bugünden olmuş bir tarayıcı kesintisi gibi anlatılmamalı.</p>
<h2 id="what-changes">Kural CA anahtarına bakıyor, yalnızca sertifika adına değil</h2>
<p>Bir TLS bağlantısında sitenin son kullanıcı sertifikası (leaf), onu imzalayan ara CA ve bu zincirin bağlandığı kök CA bulunabilir. Chrome’un duyurusunda kök, ara ve çapraz imzalı CA sertifikaları dahil zincirin tamamı değerlendiriliyor. Dolayısıyla yalnızca adres çubuğunda görülen site sertifikasının türüne bakmak yeterli değil.</p>
<p>Önemli ayrım şu: Son kullanıcı sertifikasının açık anahtarı P-256 olsa bile, CA zincirinde P-256 anahtarlı bir CA yoksa sertifika bu planın kapsamına bu nedenle girmiyor. Tersi durumda, leaf başka bir anahtar kullansa dahi CA zincirindeki P-256 anahtarı sorun yaratabilir. Duyuru, sertifikaların ne zaman verildiğinden veya son kullanma tarihinden bağımsız olacağını belirtiyor. “SHA-256” imza ifadesi de “ECDSA P-256” ile aynı şey değil; birinde hash algoritması, diğerinde eliptik eğri anahtar türü anlatılıyor.</p>
<div class="table-wrap"><table><thead><tr><th>Görülen bilgi</th><th>Ne ifade ediyor?</th></tr></thead><tbody>
<tr><th>Leaf / site sertifikası: P-256</th><td>Tek başına bu değişiklik için yeterli değil; CA zincirini ayrıca kontrol edin.</td></tr>
<tr><th>Ara veya kök CA: P-256</th><td>Chrome Root Store’a uzanan zincirdeyse duyurudaki planın kapsamına girebilir.</td></tr>
<tr><th>SHA-256 imza</th><td>P-256 anahtarla aynı bilgi değildir; algoritma adlarını karıştırmayın.</td></tr>
<tr><th>Yerel özel PKI</th><td>Yalnızca yerel olarak güvenilen özel PKI bu değişikliğin dışında bırakıldı.</td></tr>
</tbody></table></div>
<h2 id="timeline-data">15 Aralık eşiği ve sertifika sayıları</h2>
<p>Chrome Root Program’ın 2 Aralık tarihli değerlendirmesinde, planın kapsamına girebilecek anahtarları taşıyan yaklaşık 330 alt CA sertifikası ile üç kök sertifika ve sekiz CA sahibi sayılıyor. O tarihte Chrome’un güvendiği, süresi dolmamış TLS sertifikalarının yaklaşık dörtte biri bu CA’larla ilişkiliydi. Ancak bu oran, web sitelerinin dörtte birinin 15 Mart’ta kesin olarak kesileceği anlamına gelmiyor: program, etkilenen sertifikaların yüzde 99’dan fazlasının bu tarihten önce zaten sona ereceğini belirtiyor.</p>
<div class="quick-answer"><strong>15 Aralık eşiği neden önemli?</strong><p>15 Aralık 2026 veya sonrasında etkilenen bir P-256 CA’dan alınan 90 günlük sertifika, 15 Mart 2027’de hâlâ geçerli olabilir. CA zinciri o zamana kadar değişmezse Chrome sertifikayı süresi dolmadan reddedebilir. Bu nedenle otomatik yenilemenin uygun zinciri seçtiği sağlayıcıyla önceden doğrulanmalı.</p></div>
<h2 id="site-owner-checklist">Site sahibi şimdi ne yapabilir?</h2>
<ol>
<li><strong>Her HTTPS alan adını envantere alın.</strong> Ana alan adı yanında <code>www</code>, API ve kullanıcıya açık alt alan adlarını da kontrol edin. Farklı uç noktalar farklı sertifika zinciri sunabilir.</li>
<li><strong>CA zincirinin tamamını sorun veya inceleyin.</strong> Sertifika ayrıntılarında leaf’i değil, ara ve kök CA sertifikalarının açık anahtar eğrisini kontrol edin. Çıktıda <code>secp256r1</code> ya da P-256 görürseniz bunun CA sertifikasına mı, leaf’e mi ait olduğunu ayırın.</li>
<li><strong>Barındırma, CDN veya sertifika sağlayıcısına açık soru yöneltin:</strong> “Sunulan zincirde, Chrome Root Store’daki köke kadar herhangi bir P-256 CA anahtarı var mı? Varsa hangi CA zinciriyle, hangi tarihte değişecek?”</li>
<li><strong>Gerekirse yeni zinciri erkenden kurun.</strong> Sadece sertifikayı yeniden almak aynı P-256 CA’yı kullanabilir. Sağlayıcıdan CA zincirinin tamamının değiştiğini ve otomatik yenilemenin de yeni zinciri seçeceğini teyit edin.</li>
<li><strong>Geçişten sonra yeniden test edin.</strong> Aynı host ve alt alan adlarını farklı ağlardan kontrol edin; sertifika zinciri, yönlendirmeler ve otomatik yenileme sonrasında da değişmeden kaldı mı bakın.</li>
</ol>
<h2 id="why-now">Bu, P-256’nın bugün kırıldığı anlamına gelmiyor</h2>
<p>Google, adımı kuantum sonrası kriptografiye geçiş ve daha güçlü klasik seçeneklere yönelim bağlamında anlatıyor. Duyuru, P-384’ün kuantum bilgisayarlara karşı koruma sağladığını söylemiyor; bu nedenle “P-384’e geçince kuantum riski bitti” sonucu çıkarılamaz. CA anahtarı geçişi, Chrome’un daha uzun vadeli Merkle Tree Certificates planından ayrı ve ara bir adım olarak sunuluyor.</p>
<p>Günlük kullanıcı için pratik kural değişmiyor: HTTPS sertifika uyarısı çıkarsa, tanımadığı siteye devam etmek yerine adresi kontrol edip site sahibinin düzeltmesini beklemek daha güvenli. Site işletmecileri içinse asıl iş, sunucu sertifikasının eğrisini tek başına okumak değil, tüm sertifika zincirini sağlayıcıyla doğrulamak.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{CHROME_NOTICE}" target="_blank" rel="noopener">Chrome Root Program — P-256 CA anahtarları içeren zincirlerin planlanan reddi (4 Aralık 2026)</a></li>
<li><a href="{GOOGLE_BLOG}" target="_blank" rel="noopener">Google Security Blog — Chrome’da HTTPS bağlantılarını koruma (3 Aralık; 11 Aralık güncellemesi)</a></li>
</ul></section>
<p class="article-note" data-reviewed="2026-12-22">İçerik 22 Aralık 2026’da gözden geçirildi.</p>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#what-changes">CA anahtarı ve sertifika farkı</a><a class="side-link" href="#timeline-data">Sertifika sayıları ve tarih</a><a class="side-link" href="#site-owner-checklist">Site sahibi kontrol listesi</a><a class="side-link" href="#why-now">Değişikliğin amacı</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yazilim/">Yazılım haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
