"""Publish an original update on Google's Android developer verification rollout."""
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
    "slug": "android-gelistirici-dogrulamasi-ocak-2027-kuresel-yayilim",
    "category": "mobil",
    "label": "Mobil",
    "title": "Android geliştirici doğrulaması ocakta küresel yayılıma başlıyor: Türkiye’de ne değişecek?",
    "description": "Google, Android geliştirici doğrulamasını Ocak 2027’de yeni ülke ve kurulum kaynaklarına kademeli genişletiyor. Türkiye için kesin tarih açıklanmadı; APK yükleme tamamen kalkmıyor.",
    "image": "/assets/magazine/android-developer-verification-global-rollout-2027.webp",
    "width": 4001,
    "height": 2001,
    "alt": "Android uygulamalarının geliştirici kaydını ve doğrulama işaretlerini anlatan Google Android Developers çizimi",
    "caption": "Görsel: Android Developers’ın geliştirici doğrulamasına ilişkin resmî görseli.",
    "stamp": "2027-01-01T21:10:00+03:00",
    "aside": [("Ocak ayında ne başlıyor?", "#rollout"), ("APK yüklemek yasaklanıyor mu?", "#sideloading"), ("Türkiye’de kullanıcıyı ne bekliyor?", "#turkey"), ("Geliştiriciler neyi kontrol etmeli?", "#developers")],
    "sources": [
        ("Android Developers — 2027’de geliştirici doğrulamasının küresel genişlemesi", "https://developer.android.com/blog/posts/android-developer-verification-2027"),
        ("Android Developers — doğrulama programı ve resmî takvim", "https://developer.android.com/developer-verification"),
        ("Android Developer Console Help — doğrulama hakkında sık sorulan sorular", "https://support.google.com/android-developer-console/answer/16561738?hl=en"),
    ],
    "body": '''<p><strong>Google’ın Android geliştirici doğrulaması için küresel yayılım planı Ocak 2027’de başlıyor. Şirketin 19 Kasım tarihli açıklamasına göre değişiklik; Google Play, Galaxy Store, Honor, Oppo, Xiaomi, Transsion ve Vivo ile başlayacak, ardından sertifikalı Android cihazlarda ülkelere ve diğer kurulum kaynaklarına kademeli biçimde genişleyecek. Google Türkiye için ayrı bir uygulama günü vermedi.</strong></p>
<p>Bu, Android’de APK yüklemenin bütünüyle kaldırıldığı anlamına gelmiyor. Asıl değişiklik, kaydı olmayan bir geliştiriciden gelen uygulamanın sertifikalı cihazlara kurulurken ek güvenlik denetimleriyle karşılaşabilmesi. Google, deneyimli kullanıcıların riski kabul ederek doğrulanmamış uygulama kurmasına izin veren bir “gelişmiş akış” da sunuyor. Takvimin ocakta başlaması, korumaların aynı gün bütün ülkelerde ve telefonlarda devreye gireceği anlamına gelmiyor.</p>
<h2 id="rollout">Ocakta hangi aşama başlıyor?</h2>
<p>Google, geliştirici doğrulama araçlarını 2026 boyunca Play Console ve Android Developer Console üzerinden açtı. Kasım 2026’da paylaşılan plana göre kullanıcı korumalarının küresel yayılımı Ocak 2027’de yedi uygulama dağıtıcısıyla başlayacak. Google, korumaların önümüzdeki aylarda tüm ülkelere ve sertifikalı cihazlardaki tüm kurulum kaynaklarına aşamalı olarak ulaşacağını belirtiyor.</p>
<p>İlk uygulama Eylül 2026’da Brezilya, Endonezya, Singapur ve Tayland’da katılımcı mağazalardan yapılan yüklemelerle başlamıştı. Ocak planı bu ilk bölgesel uygulamadan daha geniş; yine de “dünya çapında aynı gün zorunlu oldu” şeklinde okunmamalı. Android’in resmî takvimi yayılımın kademeli olacağını söylüyor, Türkiye için kesin gün veya model listesi yayımlamıyor.</p>
<h2 id="sideloading">APK yüklemek tamamen sona mı eriyor?</h2>
<p>Hayır. Google, kullanıcının uygulamayı hangi kaynaktan alabileceği seçimini koruyacağını ve doğrulanmamış uygulamalar için deneyimli kullanıcılara yönelik gelişmiş bir kurulum yolu sağlayacağını söylüyor. Bu yol, kayıtlı geliştiricilerden kurulum kadar basit olmayabilir ve kullanıcıdan risk konusunda bilinçli bir tercih isteyebilir. Google’ın açıklamasında doğrulama, uygulamanın içeriğinin veya güvenliğinin onaylandığı anlamına da gelmiyor; kontrol geliştirici kimliği ve uygulama kaydı üzerinde.</p>
<p>Bu nedenle internetten bulunan her APK’yı açmak için bir istisna varmış gibi davranmak doğru değil. Gelişmiş kurulum seçeneği bulunsa bile kaynağı bilinmeyen dosya, sahte uygulama ve gereksiz erişim izni riski devam eder. Uygulamanın bilinen geliştirici sayfasından geldiğini kontrol etmek, mümkün olduğunda güvenilir mağaza sürümünü tercih etmek ve SMS, erişilebilirlik ya da cihaz yöneticisi izni isteyen uygulamalara temkinli yaklaşmak kullanıcı için hâlâ önemli.</p>
<h2 id="turkey">Türkiye’deki Android kullanıcıları ne yapmalı?</h2>
<p>Google’ın duyurusu Türkiye’de hangi gün, hangi Android sürümünde veya hangi üretici modellerinde korumanın başlayacağını açıklamıyor. Kademeli dağıtım nedeniyle kullanıcıların telefonunda bugün görülen kurulum ekranı başka bir cihazda veya birkaç hafta sonra farklı olabilir. Play Store’dan yüklenen uygulamaların büyük bölümünün geliştirici kaydının zaten tamamlandığını söyleyen Google, küresel uygulama yüklemelerinin yüzde 99’undan fazlasının kayıtlı uygulamalara ait olduğunu belirtiyor; bu oran şirketin kendi verisi ve her uygulama için garanti değil.</p>
<p>Sıradan kullanıcı için duyurudan çıkarılabilecek pratik sonuç, telefon ayarlarında önceden değişiklik yapması gerektiği değil. Kurulum sırasında yeni bir uyarı çıkarsa ekranın kaynağını okuyun; yalnızca uygulama geliştiricisini tanıyor ve indirme bağlantısının resmî olduğundan eminseniz devam edin. “Doğrulanmış geliştirici” ifadesini uygulamanın Google tarafından içerik ve davranış yönünden test edildiği biçiminde yorumlamayın.</p>
<h2 id="developers">Play dışından uygulama dağıtan geliştiriciler neyi kontrol etmeli?</h2>
<p>APK’yı kendi sitesi, açık kaynak deposu veya başka bir mağaza üzerinden dağıtan geliştiriciler Android Developer Console’da kimlik ve paket adı kayıt durumlarını kontrol etmeli. Google Play’de yayımlanan uygulamaların çoğunun otomatik kaydedildiğini belirten Google, geliştiricilerden Play Console’da kalan paketleri ve Play dışından dağıttıkları sürümleri ayrıca gözden geçirmelerini istiyor.</p>
<p>Öğrenci ve hobi projeleri için Google’ın sınırlı dağıtım hesapları, devlet kimliği ve kayıt ücreti olmadan en fazla 50 yetkili cihazla paylaşım olanağı sunuyor. Bu seçenek geniş kitleye açık mağaza dağıtımının eşdeğeri değil; küçük test ve paylaşım senaryolarıyla sınırlı. Uygulama paket adını, imzalama anahtarını ve dağıtım hesabını birlikte yönetmek, sonraki güncellemelerin doğru geliştiriciye bağlanması açısından önemli.</p>
<p>Acartechs’in Haziran 2026’da yayımladığı <a href="/android-gelistirici-dogrulamasi-uygulama-dagitiminda-yeni-donem-baslatiyor/">Android geliştirici doğrulaması genel bakışında</a> programın temel mantığı anlatılmıştı. Bu haber, Google’ın daha sonra paylaştığı küresel yayılım takvimini ve kullanıcı tarafındaki etkileri güncelliyor. Ocak başlangıç ayı; Türkiye’deki kesin uygulama tarihi ise Google yeni bilgi paylaşana kadar açık değil.</p>
<section class="quick-answer"><strong>Kısa cevap: Android’de APK yükleme tamamen bitmiyor. Google’ın doğrulama korumaları Ocak 2027’de küresel yayılıma başlayacak ve sertifikalı cihazlarda aşamalı olarak genişleyecek; Türkiye için kesin tarih açıklanmış değil.</strong><p>Play dışından uygulama dağıtan geliştiriciler kayıt durumunu Android Developer Console’da, Play uygulamaları ise Play Console’da kontrol etmeli. Doğrulama geliştirici kimliğini ve uygulama kaydını kapsar; uygulamanın güvenlik onayı anlamına gelmez.</p></section>''',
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
print("Added Android verification rollout update to its story page, homepage, archive, mobile category, carousel, ticker, and sitemap.")
