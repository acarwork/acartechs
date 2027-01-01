"""Publish a sourced Samsung CES 2027 AI companion preview."""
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
    "slug": "samsung-ces-2027-ai-companion-bilinenler-belirsizler",
    "category": "teknoloji",
    "label": "Teknoloji",
    "title": "Samsung, CES 2027’de yeni bir “AI companion” tanıtacak: Neler biliniyor?",
    "description": "Samsung, 4 Ocak’taki The First Look 2027’de yeni bir AI companion tanıtacağını söylüyor. Ürünün türü, cihaz desteği, fiyatı ve Türkiye erişimi henüz açıklanmadı.",
    "image": "/assets/magazine/samsung-first-look-2027-ai-companion.jpg",
    "width": 1000,
    "height": 563,
    "alt": "Samsung The First Look 2027 etkinliği için hazırlanan resmî tanıtım görseli",
    "caption": "Görsel: Samsung Newsroom.",
    "stamp": "2027-01-01T21:25:00+03:00",
    "aside": [("Samsung neyi duyurdu?", "#announcement"), ("Gizlilik ve kontrol vaadi", "#privacy"), ("Hangi ayrıntılar açıklanmadı?", "#unknowns"), ("Etkinlik ne zaman?", "#event")],
    "sources": [
        ("Samsung Newsroom — AI companion için güven ve gizlilik çerçevesi", "https://news.samsung.com/us/samsung-trust-foundation-ai-companion/"),
        ("Samsung Global Newsroom — The First Look 2027", "https://news.samsung.com/global/the-first-look-2027"),
    ],
    "body": '''<p><strong>Samsung, CES 2027 öncesindeki The First Look sunumunda yeni bir “AI companion” tanıtacağını açıkladı. Şirketin duyurusu, ürünün ne biçimde olacağını ve hangi cihazlarda çalışacağını henüz söylemiyor. Bu nedenle şimdilik doğrulanabilen haber, yeni bir telefon veya robot lansmanı değil; Samsung’un yapay zekâ yardımcılarına ilişkin yaklaşımını ve 4 Ocak’ta açıklanması beklenen yeni companion’ı tanıtacağı.</strong></p>
<p>Samsung Electronics’in Device eXperience biriminin başındaki TM Roh imzalı yazı, “companion” fikrini kullanıcının gündelik hayatına yardım eden yapay zekâ deneyimi olarak çerçeveliyor. Metnin odağında kişiselleştirme kadar veri üzerinde görünürlük ve kullanıcının kontrolü de var. Ancak bunlar şirketin açıkladığı hedefler; ürünün gerçek işleyişi, izinleri ve mahremiyet seçenekleri etkinlikte gösterilmeden bağımsızca değerlendirilemez.</p>
<h2 id="announcement">Samsung şu ana kadar ne duyurdu?</h2>
<p>Samsung, 4 Ocak 2027’de Las Vegas’ta yapılacak The First Look 2027 basın toplantısında günlük yaşamı desteklemeyi amaçlayan yeni bir companion’ı tanıtacağını söylüyor. Etkinlik, CES’in genel fuar takviminden önce düzenleniyor. Samsung’un etkinlik sayfası sunum saatini ABD Pasifik saatiyle 19.00 olarak veriyor; Türkiye’de bu, 5 Ocak sabahı 06.00’a denk geliyor.</p>
<p>Şirketin önceki açıklaması bu kavramı tek bir telefon uygulamasıyla sınırlandırmıyor. Samsung’un televizyon, ev aletleri ve SmartThings bağlantılı cihazlardan oluşan ekosistemi var; fakat duyuru, yeni companion’ın bu ürünlerden hangisinde veya nasıl sunulacağını netleştirmiyor. Dolayısıyla mevcut bir cihaz ailesine kesin destek yazmak ya da ayrı bir donanım çıkacağı sonucuna varmak için erken.</p>
<h2 id="privacy">Gizlilik ve kullanıcı kontrolü vaadi ne anlama geliyor?</h2>
<p>Samsung, yapay zekâ daha fazla cihaz ve hizmet arasında bağ kurarken kullanıcıya verisinin nasıl işlendiğini gösterme ve kişisel bilgiler üzerinde kontrol sağlama gereğini vurguluyor. Şirket ayrıca SmartThings’in Kasım 2026 itibarıyla 480 milyondan fazla kayıtlı kullanıcıya ulaştığını belirtiyor. Bu sayı Samsung’un kendi beyanı; etkinlikte açıklanacak companion’ın bu kullanıcıların tamamına açılacağı veya mevcut SmartThings özelliklerinin değişeceği anlamına gelmiyor.</p>
<p>Bir AI yardımcısının gizlilik değerlendirmesi için yalnızca “veri güvende” ifadesi yeterli olmaz. Kullanıcının hangi bilgiyi paylaşacağını seçip seçemediği, işlemin cihazda mı yoksa bulutta mı yapıldığı, kayıtların ne kadar saklandığı, üçüncü taraf hizmetlerin rolü ve özelliğin kapatılma yolu önemlidir. Samsung’un ön duyurusu bu soruların yanıtlarını vermiyor. Etkinlikte somut ayarlar ve veri akışı açıklanırsa haber bu ayrıntılarla güncellenecek.</p>
<h2 id="unknowns">Henüz bilinmeyenler</h2>
<p>Samsung ürünün donanım mı, yazılım mı, yoksa mevcut TV ve ev aletlerine eklenecek bir özellik mi olduğunu açıklamadı. Telefon ve tablet desteği, çalışacağı model listesi, dil seçenekleri, internet bağlantısı gereksinimi, abonelik veya fiyat, çıkış takvimi ve Türkiye’de kullanılabilirlik de duyuruda yer almıyor. “AI companion” ifadesinden hareketle bu başlıklara yanıt uydurmak, ön izlemeyi ürün incelemesi gibi göstermeye yol açar.</p>
<p>Samsung’un farklı bölgelerdeki ürün ve hizmet sayfaları da aynı erişim kapsamını garanti etmiyor. Bu nedenle yeni özellik tanıtılsa bile Türkiye’de hangi cihazlarla ve hangi tarihte sunulacağı ayrıca doğrulanmalı. Bir ürünün sahnede gösterilmesi, hemen satın alınabileceği veya bütün Samsung cihazlarına geleceği anlamına gelmez.</p>
<h2 id="event">Etkinlik ne zaman, haber nasıl güncellenecek?</h2>
<p>The First Look 2027, 4 Ocak saat 19.00 PST’te başlayacak; Türkiye saatiyle 5 Ocak 06.00. Samsung, basın toplantısından sonra fuar alanını 5–7 Ocak tarihlerinde Wynn Las Vegas’ta açık tutacağını belirtiyor. Şirket etkinlik sayfası yeni ürünlerle ilgili ayrıntıları sunum sırasında paylaşacağını söylüyor.</p>
<p>Acartechs, sunum sonrası yalnızca Samsung’un doğruladığı ürün tanımı, cihaz desteği, bölge ve tarih bilgilerini ekleyecek. Bugünkü aşamada en doğru sonuç şu: Samsung yeni bir AI companion vaat ediyor ve güven/kullanıcı kontrolü konularını öne çıkarıyor; bunun kullanıcının eline nasıl bir ürün veya özellik olarak ulaşacağı henüz açıklanmış değil.</p>
<section class="quick-answer"><strong>Kısa cevap: Samsung, 4 Ocak’taki The First Look 2027’de yeni bir AI companion tanıtacağını söylüyor.</strong><p>Ürünün biçimi, telefon ve tablet desteği, fiyatı, abonelik modeli ve Türkiye’deki çıkış tarihi henüz doğrulanmadı. Şirket gizlilik ve kullanıcı kontrolü mesajı veriyor; teknik ayrıntılar sunumda netleşecek.</p></section>''',
}

template = ast.parse((ROOT / "scripts/publish_20261228_gemini_five_news.py").read_text("utf-8"))
helpers = [n for n in template.body if isinstance(n, ast.FunctionDef) and n.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())

image_path = PUBLIC / ARTICLE["image"].lstrip("/")
if not image_path.is_file():
    raise FileNotFoundError(ARTICLE["image"])
article_dir = PUBLIC / ARTICLE["slug"]
article_dir.mkdir(parents=True, exist_ok=True)
home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
(article_dir / "index.html").write_text(make_page(ARTICLE, home), "utf-8")

for path in (home_path, PUBLIC / "haberler" / "index.html", PUBLIC / "teknoloji" / "index.html"):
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
print("Added the Samsung AI companion preview to its article page, homepage, archive, technology category, carousel, ticker, and sitemap.")
