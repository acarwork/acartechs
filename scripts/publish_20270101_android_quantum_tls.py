"""Publish an original, source-attributed Android post-quantum network story."""
from __future__ import annotations

from pathlib import Path
from html import escape
import ast
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
DAY = "1 Ocak 2027"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLE = {
    "slug": "android-12-kuantum-sonrasi-ag-korumasi-ocak-2027",
    "category": "mobil",
    "label": "Mobil",
    "title": "Android 12 ve üzeri cihazlara kuantum-sonrası bağlantı koruması geliyor: Ne değişecek?",
    "description": "Google, desteklenen Android 12 ve üzeri cihazlarda uygulama bağlantıları için hibrit kuantum-sonrası TLS yöntemini ocak boyunca dağıtmayı planlıyor. Sunucu ve uygulama desteği de gerekiyor.",
    "image": "/assets/magazine/android-quantum-resistant-network-2027.webp",
    "width": 2000,
    "height": 1000,
    "alt": "Android uygulamalarının ağ bağlantıları için kuantum-sonrası şifreleme geçişini anlatan Android Developers görseli",
    "caption": "Görsel: Android Developers Blog.",
    "stamp": "2027-01-01T21:15:00+03:00",
    "aside": [("Ocak ayında ne değişiyor?", "#change"), ("Hangi uygulamalar etkileniyor?", "#apps"), ("Bu koruma neyi kapsamıyor?", "#limits"), ("Kullanıcılar ne yapmalı?", "#users")],
    "sources": [
        ("Android Developers Blog — Android ağ bağlantılarının kuantum çağına hazırlanması", "https://developer.android.com/blog/posts/securing-androids-network-connections-for-the-quantum-era"),
        ("Google Security Blog — Android’de kuantum-sonrası güvenlik", "https://blog.google/security/post-quantum-security-on-android/"),
    ],
    "body": '''<p><strong>Google, desteklenen Android 12 ve üzeri cihazlarda uygulamaların internet bağlantıları için hibrit kuantum-sonrası TLS anahtar değişimini tercih edilen yöntem hâline getirmeyi planlıyor. Android Developers Blog’daki 29 Aralık tarihli teknik duyuruya göre dağıtım ocak boyunca Google Play sistem güncellemeleriyle yapılacak. Bu, telefonun bütün içeriğinin yeni şifrelemeye geçtiği anlamına gelmiyor: değişiklik uygulamaların ağ bağlantılarını ve Android’in varsayılan ağ bileşenlerini hedefliyor.</strong></p>
<p>Günlük kullanımda yeni bir düğme açmak gerekmeyecek. Ancak “Android 12 var, bütün uygulamalarım artık kuantuma dayanıklı” sonucu da çıkarılamaz. Cihazın ilgili sistem bileşeni güncellemesini alması, uygulamanın Android’in varsayılan TLS yapılandırmasını kullanması ve karşıdaki sunucunun yeni anahtar değişimini desteklemesi gerekiyor. Google, desteklenen telefon modellerinin listesini ve Türkiye için ayrı dağıtım gününü açıklamadı.</p>
<h2 id="change">Ocakta Android ağ katmanında ne değişecek?</h2>
<p>Android’in Conscrypt adlı güvenlik sağlayıcısı TLS bağlantısı kurulurken istemci ve sunucunun ortak anahtar yöntemini seçmesine yardımcı oluyor. Google, desteklenen Android 12 ve üzeri cihazlarda X25519MLKEM768 adlı hibrit yöntemi TLS 1.3 için ilk tercih yapmayı ve klasik yöntemlerin sırasını da değiştirmeyi planlıyor. Yeni sıra X25519MLKEM768, P-384, X25519 ve P-256 olacak. “Hibrit” denmesinin nedeni, güncel bir yöntemle kuantum-sonrası tasarımın aynı el sıkışmada birlikte sunulması.</p>
<p>Bu yaklaşım, bugün kaydedilen şifreli trafiğin gelecekte daha güçlü kuantum bilgisayarlarla çözülmeye çalışılması riskini azaltmaya yönelik. Google’ın yazısı mevcut telefonları kıran bir kuantum bilgisayardan veya bugün gerçekleşen bir saldırıdan söz etmiyor; bu, uzun vadeli bir geçiş hazırlığı. TLS bağlantısında cihaz ile sunucu yeni yöntemi ortaklaşa kullanabilirse, bağlantı içeriğinin gizliliği için ek koruma sağlanması amaçlanıyor.</p>
<h2 id="apps">Hangi uygulamalar otomatik yararlanabilir?</h2>
<p>Google, değişikliğin Android’in varsayılan ağ yığınını kullanan uygulamalara ulaşmasını hedefliyor. Duyuruda Conscrypt tabanlı HttpsURLConnection ve varsayılan TLS ayarlarıyla çalışan OkHttp örnek olarak anılıyor. Chrome, WebView, Cronet ve HttpEngine için ML-KEM desteğinin daha önce dağıtıldığı da aynı teknik yazıda belirtiliyor; ocak planı özellikle Conscrypt tabanlı yüzeylerdeki desteği ve P-384 sıralamasını kapsıyor.</p>
<p>Sunucu tarafı da önemli. Uygulamanın bağlandığı hizmet, CDN, yük dengeleyici ve TLS bağlantısını sonlandıran uç nokta yeni anahtar değişimini doğru karşılayabilmeli. Sunucu desteklemiyorsa bağlantı uyumlu klasik seçeneklere geri dönebilir. Bu nedenle güncelleme, her bağlantının her koşulda kuantum-sonrası koruma kullanacağı garantisi değil.</p>
<p>Kendi BoringSSL veya OpenSSL kopyasını uygulamaya gömen, ham TLS soketi açan ya da özel SSLSocketFactory ve X509TrustManager kullanan uygulamalar da platformun varsayılan ayarlarını otomatik devralmayabilir. Google bu tür uygulamaların geliştiricilerine kendi ağ kodlarını ve sunucu uyumluluğunu ayrıca test etmelerini öneriyor. Bu ayrım, son kullanıcıya yönelik bir ayar değil; uygulama geliştiricileri ve sunucu ekipleri için geçiş işi.</p>
<h2 id="limits">Kuantum-sonrası ağ koruması neyi kapsamıyor?</h2>
<p>Bu değişiklik, telefonda kayıtlı fotoğraf, belge veya yedekleri şifreleyen yeni bir özellik değil. Cihaz depolamasının mevcut şifrelemesini, mesajlaşma uygulamasının uçtan uca şifrelemesini ya da bir hesabın parolasını tek başına değiştirmiyor. Hedef, uygulama ile internet hizmeti arasında kurulan bazı TLS bağlantılarının anahtar değişimi.</p>
<p>Uygun cihaz ve uygulama bulunsa bile sunucu yeni yöntemi desteklemiyorsa bağlantı klasik yöntemlerden biriyle kurulabilir. Ayrıca özel ağ kütüphanesi kullanan uygulamalar ayrı güncelleme gerektirebilir. Google’ın “desteklenen cihazlar” ifadesi model listesi vermediği için belirli bir Samsung, Xiaomi, Pixel veya başka üretici modeline kesin kapsam atfetmek doğru olmaz.</p>
<p>Android’in daha geniş sertifika geçişi de ayrı bir takvim maddesi. Google, Chrome’un Mart 2027’deki geçişinden kısa süre sonra Android’in kamuya açık sertifika otoritelerinden gelen bazı P-256 kök ve ara sertifikalara güveni bırakmayı planladığını yazıyor; yaprak sertifikalar bu değişiklikte kabul edilmeye devam edecek. Bu plan, geliştiricilerin sertifika zincirlerini ve eski cihazlarla uyumu önceden sınamasını gerektiriyor. Ocak ayındaki ağ anahtar değişimiyle aynı anda bütün sertifikaların kaldırıldığı anlamına gelmiyor.</p>
<h2 id="users">Android kullanıcıları şimdi ne yapmalı?</h2>
<p>Kullanıcı tarafında Google yeni bir ayar açılmasını istemiyor. Telefonunuzun Android sürümünü ve Google Play sistem güncellemesini Ayarlar’daki sistem bilgileri bölümünden kontrol edebilirsiniz; menü adları üreticiye göre değişebilir. Güncellemenin görünmemesi tek başına cihazın kesin olarak kapsam dışında olduğunu göstermez, çünkü Google model bazında bir liste yayımlamadı ve dağıtım cihazlara kademeli ulaşabilir.</p>
<p>Güncelleme, uygulamaları güvenli indirme alışkanlığının yerine geçmiyor. Bilinmeyen APK’ları kurmamak, beklenmeyen izinleri sorgulamak ve telefonu üreticinin güvenlik güncellemeleriyle güncel tutmak önemini koruyor. Google Play sistem güncellemesi, üreticinin işletim sistemi ve donanım güvenlik yamalarının alternatifi değil.</p>
<section class="quick-answer"><strong>Kısa cevap: Google, desteklenen Android 12 ve üzeri cihazlarda uygulama ağ bağlantıları için hibrit kuantum-sonrası TLS yöntemini ocak boyunca dağıtmayı planlıyor.</strong><p>Koruma varsayılan Android ağ bileşenlerini ve sunucu desteğini gerektiriyor; özel TLS kullanan uygulamalar otomatik yararlanmayabilir. Bu, cihazdaki tüm dosyaları şifrelemiyor ve belirli telefon modelleri için henüz kesin kapsam listesi yok.</p></section>''',
}

template = ast.parse((ROOT / "scripts/publish_20261228_gemini_five_news.py").read_text("utf-8"))
helpers = [n for n in template.body if isinstance(n, ast.FunctionDef) and n.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())

if not (PUBLIC / ARTICLE["image"].lstrip("/")).is_file():
    raise FileNotFoundError(ARTICLE["image"])

article_dir = PUBLIC / ARTICLE["slug"]
article_dir.mkdir(parents=True, exist_ok=True)
home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
(article_dir / "index.html").write_text(make_page(ARTICLE, home), "utf-8")

paths = [home_path, PUBLIC / "haberler" / "index.html", PUBLIC / f'{ARTICLE["category"]}/index.html']
for path in paths:
    html = path.read_text("utf-8").replace(card(ARTICLE), "")
    html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(ARTICLE), html, count=1)
    if count != 1:
        raise RuntimeError(f"No feed container in {path.relative_to(PUBLIC)}")
    path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track:], re.S))
if not slides:
    raise RuntimeError("No homepage carousel slides found")
match = slides[0]
start, end = track + match.start(), track + match.end()
home = home[:start] + card(ARTICLE, slide=True, lead=True) + home[end:]
ticker = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker:
    links = re.sub(r' class="is-active"', "", ticker.group(2))
    if f'href="/{ARTICLE["slug"]}/"' not in links:
        links = f'<a href="/{ARTICLE["slug"]}/">{escape(ARTICLE["title"])}</a>' + links
    links = re.sub(rf'(<a href="/{ARTICLE["slug"]}/")', r'\1 class="is-active"', links, count=1)
    home = home[:ticker.start(2)] + links + home[ticker.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
sitemap = sitemap_path.read_text("utf-8")
url = f'https://acartechs.com/{ARTICLE["slug"]}/'
if url not in sitemap:
    sitemap = sitemap.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(sitemap, "utf-8")
print("Added the Android quantum-resistant network story to its article page, homepage, archive, mobile category, carousel, ticker, and sitemap.")
