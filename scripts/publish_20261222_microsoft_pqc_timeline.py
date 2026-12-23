"""Publish an original report on Microsoft's accelerated PQC target."""
from html import escape
from pathlib import Path
import json
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "microsoft-kuantum-sonrasi-sifreleme-hedefini-2027-sonuna-cekti"
TITLE = "Microsoft kuantum sonrası şifreleme hedefini 2027 sonuna çekti"
DESCRIPTION = (
    "Microsoft kritik ürün ve hizmetler için hibrit kriptografi hedefini iki yıl öne aldı. "
    "Kurumların bugün çıkarabileceği envanter ve öncelik adımları."
)
IMAGE = "/assets/magazine/microsoft-cryptography-readiness.webp"
MICROSOFT = "https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/"
NIST = "https://csrc.nist.gov/projects/post-quantum-cryptography"
CHROME = "/chrome-mart-2027-p256-ca-zincirlerini-reddetmeyi-planliyor/"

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
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yazilim/">Yazılım</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/yazilim/">Yazılım</a><time datetime="2026-12-22">22 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>7 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="2000" height="1124" fetchpriority="high" alt="Şifreleme anahtarını ve dijital devreleri simgeleyen Microsoft güvenlik görseli"></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Microsoft, kritik ürün ve hizmetlerini kuantum sonrası algoritmalarla birlikte çalışan hibrit kriptografiye geçirme hedefini 2029’dan 2027 sonuna çekti. Şirketin gerekçesi, yapay zekâ araştırmalarının klasik kriptografinin matematiğine yeni saldırılar bulma riskini artırması. Bu açıklama, yapay zekânın veya bugünkü kuantum bilgisayarların yaygın şifrelemeyi kırdığı anlamına gelmiyor; Microsoft bunu hızlandırılmış bir risk hazırlığı olarak sunuyor.</strong></p>
<p>İki yıllık öne çekme, ilk bakışta bir Windows güncellemesi ya da müşterilerin tek tarihte geçmek zorunda kalacağı yeni bir ayar gibi görünebilir. Microsoft’un duyurduğu hedef ise daha dar: kendi kritik ürün ve hizmetlerinde hibrit kriptografiye geçiş. Müşterilerin bütün uygulamaları için aynı son gün ilan edilmiş değil; şirket ayrıntılı planını Ocak 2027’nin sonlarında paylaşacağını söylüyor.</p>
<h2 id="what-changed">2029 hedefi 2027 sonuna alındı</h2>
<p>Microsoft’un Azure CTO’su Mark Russinovich, Haziran ayında kritik ürün ve hizmetler için 2029 hedefini açıklamıştı. 18 Aralık tarihli güvenlik yazısında hedefi 2027 sonuna çekti. Şirket bunu kuantum bilişim çalışmalarının yanı sıra, ileri yapay zekâ sistemlerinin mevcut kriptografik algoritmaların dayandığı matematiğe yönelik yeni saldırı yolları keşfetme ihtimaliyle gerekçelendiriyor.</p>
<div class="table-wrap"><table><thead><tr><th>Duyurulan adım</th><th>Şu an bilinen</th><th>Henüz söylenmeyen</th></tr></thead><tbody>
<tr><th>Hedef tarih</th><td>Kritik Microsoft ürün ve hizmetlerinde hibrit kriptografi için 2027 sonu</td><td>Bütün Windows kurulumlarının veya tüm müşterilerin aynı tarihte geçişi değil</td></tr>
<tr><th>Yeni hazırlık araçları</th><td>Security Exposure Management ve Microsoft Perception içinde 2027 başında yeni girişimler planlanıyor</td><td>Henüz genel kullanıma açılmış, tamamlanmış bir envanter hizmeti değil</td></tr>
<tr><th>Yol haritası</th><td>Microsoft ayrıntıları Ocak 2027’nin sonlarında paylaşmayı planlıyor</td><td>Ürün bazında tam geçiş takvimi şu an verilmiş değil</td></tr>
</tbody></table></div>
<h2 id="hybrid">Hibrit kriptografi ne demek?</h2>
<p>Post-kuantum kriptografi (PQC), gelecekteki kuantum bilgisayarların bazı mevcut açık anahtarlı yöntemleri etkileyebilmesi ihtimaline karşı tasarlanan algoritmaları kapsıyor. NIST, anahtar kurma ve dijital imzalar için ilk standartlarını 2024’te yayımladı. Kurumların bunları büyük ürün ve ağlara taşımak için önce hangi protokol, sertifika, kod kitaplığı ve bağımlılığa sahip olduğunu bulması gerekiyor.</p>
<p>Hibrit yaklaşımda klasik algoritma ile PQC algoritması aynı güvenlik akışında birlikte kullanılıyor. Microsoft bunu yeni risklere karşı dayanıklılık ve algoritmalar değiştiğinde daha kolay güncelleme yapabilme hedefiyle açıklıyor. Bu, iki algoritmanın yan yana kullanıldığı her kurulumun otomatik olarak güvenli olduğu veya geçişin tamamlandığı anlamına gelmiyor: uygulama, protokol ve birlikte çalışabilirlik ayrıntıları önemli.</p>
<p>Şirket, PQC desteğinin bir bölümünün zaten SymCrypt adlı kriptoğrafi kütüphanesinde bulunduğunu; bu kütüphanenin Windows, Azure Linux ve .NET dahil ürünlerde kullanıldığını belirtiyor. Yeni duyuru daha çok geçişi hızlandırma ve kriptografik varlıkları bulma planını kapsıyor; müşterilerin tüm sistemlerinde hibrit korumanın şimdiden etkin olduğu iddiası değil.</p>
<h2 id="why-now">Microsoft neden takvimi öne aldı?</h2>
<p>Microsoft’un açıkladığı neden, yapay zekânın kriptografik matematiğe yönelik yeni araştırmaları hızlandırabilmesi. Şirket olası kritik zayıflıkların keşfedilmesi riskini daha ciddiye aldığını söylüyor; kullanılabilir bir saldırının ortaya çıktığını bildirmiyor. Bu nedenle haberin doğru çerçevesi “şifreleme kırıldı” değil, “sağlayıcı geçiş hazırlığına daha erken başlıyor”.</p>
<p>Verilerin bugün ele geçirilip ileride çözülebileceği “şimdi topla, sonra çöz” senaryosu da geçiş planlarının arka planındaki kaygılardan biri. Özellikle gizliliğinin uzun süre korunması gereken arşivler ve hassas bilgiler için kurumların hangi veriyi, nerede ve ne kadar süre sakladığını bilmesi önem taşıyor. Ancak bu risk her kullanıcının bugün bütün şifrelerini değiştirmesi gerektiği anlamına gelmiyor; modern ve güncel ürünleri kullanmak, tedarikçi planlarını izlemek ve kurumsal bağımlılıkları envanterlemek daha uygulanabilir ilk adımlar.</p>
<h2 id="inventory">Küçük kurumlar bugünden ne çıkarabilir?</h2>
<p>Microsoft, kurumların şifreleme kullandığı sistemleri canlı bir envanterde toplamasını; internete açık altyapı, hassas verinin geçtiği bağlantılar ve uzaktan erişim yollarını önceliklendirmesini öneriyor. Başlangıç için büyük bir keşif platformu şart değil. Bilgi işlem ekibi basit bir tabloyla sahiplik ve tedarikçi bilgisini görünür hâle getirebilir:</p>
<div class="table-wrap"><table><thead><tr><th>Envanter alanı</th><th>Kaydedilecek bilgi</th><th>Öncelik sorusu</th></tr></thead><tbody>
<tr><th>Sistem ve iş sahibi</th><td>Sunucu, uygulama, ağ cihazı; içeride sorumlu ekip</td><td>Bu sistem durursa müşteriye veya temel operasyona etkisi nedir?</td></tr>
<tr><th>Kriptografik bağımlılık</th><td>TLS, sertifika, algoritma, kütüphane ve sürüm</td><td>Kullanım nerede ve ne zamandır devam ediyor?</td></tr>
<tr><th>Açığa maruz kalma</th><td>İnternete açık mı, uzaktan erişim alıyor mu, hassas veri taşıyor mu?</td><td>Dışarıdan erişilebilen veya uzun süre gizli kalması gereken veri var mı?</td></tr>
<tr><th>Tedarikçi geçiş planı</th><td>Sağlayıcının PQC/hibrid desteği ve yol haritası</td><td>Eski ürün yükseltilemiyorsa erişim kısıtlanabilir ya da ağda ayrıştırılabilir mi?</td></tr>
</tbody></table></div>
<p>Microsoft ayrıca yükseltilemeyen sistemleri ağın geri kalanından ayırma, erişimi kısıtlama ve yakından izleme tavsiyesi veriyor. TLS 1.3’ü güncel bağlantı temeli olarak anıyor; fakat yalnızca TLS 1.3 kullanmak, belirli bir bağlantıda PQC veya hibrit anahtar kurulumunun etkin olduğunu kanıtlamaz. Barındırma, CDN ve ağ sağlayıcısına hangi algoritmaların gerçekten sunulduğunu ve geçiş takvimini sormak gerekir.</p>
<section class="quick-answer"><strong>Chrome’un P-256 planıyla aynı değişiklik mi?</strong><p>Hayır. Chrome haberi belirli CA sertifika zincirlerinin tarayıcıdaki güven durumuyla ilgiliydi. Microsoft’un duyurusu ise kendi kritik ürün ve hizmetlerinde daha geniş kriptografik geçiş planını anlatıyor. İki gelişme aynı güvenlik gündeminde olsa da teknik kapsamları ve uygulanacak adımlar farklı.</p></section>
<p>Microsoft’un duyurusu, değişimin tamamlandığı bir ürün lansmanı değil; hedefin ve hazırlık programının güncellenmesi. Kurumlar için bugün yapılabilecek en somut iş, kullanılan şifreleme bağımlılıklarını ve sağlayıcıların yol haritasını kayda geçirmek. Ürün bazında ayrıntılar, Microsoft’un Ocak sonu için belirttiği yol haritasıyla netleşecek.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{MICROSOFT}" target="_blank" rel="noopener">Microsoft Security Blog — Daha güçlü kriptografiye geçişi hızlandırma</a></li>
<li><a href="{NIST}" target="_blank" rel="noopener">NIST — Post-kuantum kriptografi standartları</a></li>
<li><a href="{CHROME}">Acartechs — Chrome’un P-256 CA zincirleri planı</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#what-changed">Hedefte ne değişti?</a><a class="side-link" href="#hybrid">Hibrit kriptografi</a><a class="side-link" href="#why-now">Takvimin gerekçesi</a><a class="side-link" href="#inventory">Kurumlar için başlangıç listesi</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yazilim/">Yazılım haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
