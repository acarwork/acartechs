"""Publish an original, source-attributed TCL CES 2027 display story."""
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
    "slug": "tcl-ces-2027-115-inc-sqd-mini-led-tv-monitor",
    "category": "teknoloji",
    "label": "Teknoloji",
    "title": "TCL, CES 2027’de 115 inç SQD-Mini LED TV ve yeni monitörünü gösterecek",
    "description": "TCL, 115 inç SQD-Mini LED TV’nin fuar prömiyerini ve kendi tanımıyla ilk SQD-Mini LED monitörünü duyurdu. Parlaklık, yenileme hızı, fiyat ve Türkiye satışı henüz açıklanmadı.",
    "image": "/assets/magazine/tcl-ces-2027-display-preview.jpg",
    "width": 1920,
    "height": 1080,
    "alt": "TCL’in CES 2027 ürün ön izleme görselinde SQD-Mini LED TV ve farklı tüketici ürünleri",
    "caption": 'Görsel: TCL’in CES 2027 fuar ön izlemesi.',
    "stamp": "2027-01-01T20:30:00+03:00",
    "aside": [("TCL neyi duyurdu?", "#announcement"), ("SQD-Mini LED ne demek?", "#sqd"), ("Monitör tarafında ne belirsiz?", "#monitor"), ("Fiyat ve Türkiye satışı", "#availability")],
    "sources": [
        ("TCL — CES 2027 ürün ve teknoloji ön izlemesi", "https://www.tcl.com/levant/en/news/tcl-to-showcase-ai-for-real-at-ces-2027"),
        ("TCL — SQD-Mini LED teknolojisi", "https://www.tcl.com/global/en/sqd-mini-led-tv"),
        ("CES — CES 2027 tarihleri", "https://www.ces.tech/press-releases/cta-announces-expanded-official-ces-2027-media-days-schedule"),
    ],
    "body": '''<p><strong>TCL, CES 2027’de 115 inçlik yeni bir SQD-Mini LED televizyonun dünya prömiyerini yapacağını ve kendi tanımıyla dünyanın ilk SQD-Mini LED monitörünü göstereceğini duyurdu. Açıklama yeni ürünlerin sergileneceğini doğruluyor; ancak model adları, monitörün ekran boyutu, parlaklık ve yenileme hızı gibi teknik değerler, fiyat ve satış takvimi paylaşılmış değil.</strong></p>
<p>Bu duyurudaki haber değeri, televizyonlarda kullanılan SQD-Mini LED yaklaşımının bir monitör ürününe de taşınacağının söylenmesi. Fakat fuar öncesi bilgi, ürünleri karşılaştırıp satın alma kararı vermeye yetmiyor: kritik teknik tablo ve bölgesel erişim hâlâ eksik. O yüzden “yeni ekran sınıfı geliyor” diye kesin hüküm vermektense, TCL’in sahneye çıkaracağını söylediği ürünlerle açıklanmamış ayrıntıları birbirinden ayırmak gerekiyor.</p>
<h2 id="announcement">CES’te tanıtılacak iki ekran ürünü</h2>
<p>TCL’in 18 Aralık tarihli duyurusuna göre fuarda sergilenecek televizyon 115 inçlik bir SQD-Mini LED model. Şirket ayrıca SQD-Mini LED monitörünü bu teknoloji için “dünyanın ilk” örneği olarak nitelendiriyor. Bu ifade TCL’in duyurusuna dayanıyor; bağımsız bir pazar taramasının doğruladığı bir sıralama gibi sunulmamalı.</p>
<p>CES 2027’nin fuar alanı 6–9 Ocak’ta Las Vegas’ta açık olacak. TCL’in ön izlemesi televizyon ve monitör dışında NXTPAPER tablet ve telefonlardan, akıllı gözlüklerden, ev ürünlerinden ve AiMe adlı eğitim robotundan da söz ediyor. Acartechs’in haberini bu geniş ürün listesini tekrarlamak yerine iki ekrana odaklamak daha anlamlı: NXTPAPER tarafındaki tablet haberi ayrı bir ürün ailesi.</p>
<h2 id="sqd">SQD-Mini LED, Mini LED’den nasıl ayrılıyor?</h2>
<p>Mini LED televizyonlarda küçük LED’ler LCD panelin arkasındaki ışık kaynağını oluşturur. Ekran, görüntüyü LCD katmanıyla üretirken arka aydınlatmayı bölgelere ayırıp farklı düzeylerde kısabilir. Bu düzen parlak ve karanlık alanların aynı sahnede kontrol edilmesine yardımcı olur; ancak bölge sayısı, panel yapısı ve görüntü işleme sonucu etkiler. “Mini LED” adı tek başına görüntü kalitesi ölçüsü değildir.</p>
<p>TCL, SQD kısaltmasını Super Quantum Dot olarak açıyor. Şirketin teknik anlatımında mavi Mini LED arka ışık, Super Quantum Dot katmanı ve Ultra Color Filter birlikte kullanılıyor; yerel karartma sistemi de ışık kontrolünün parçası. Bu, TCL’in kendi teknolojisi için yaptığı açıklama. Duyuru sayfası yeni 115 inç modelin veya monitörün tam panel mimarisini ve ölçülebilir performans değerlerini açıklamadığından, önceki SQD ürünlerinin rakamlarını bu yeni ürünlere taşımak doğru olmaz.</p>
<p>Bir başka önemli ayrım da OLED ile ilgili: Mini LED, arka aydınlatmalı LCD yaklaşımıdır. Dolayısıyla OLED’deki gibi her pikselin kendi ışığını üretmesiyle aynı çalışma biçimine sahip değildir. Ürün sınıfı ve teknik tablo görülmeden “OLED’den daha iyi” ya da “halo etkisini tamamen bitiriyor” gibi sonuçlar çıkarılamaz.</p>
<h2 id="monitor">Monitörde hangi bilgiler satın alma kararını belirleyecek?</h2>
<p>Monitör haberi özellikle oyun ve masaüstü kullanımını takip edenler için ilginç, ama şu anda yalnızca teknoloji ve sergileme duyurusu düzeyinde. TCL; ekran boyutunu, çözünürlüğü, yenileme hızını, giriş gecikmesini, bağlantı noktalarını, HDR sertifikasını veya renk doğruluğu değerlerini paylaşmadı. Bunlar açıklanmadan ekranı oyuncu monitörü, profesyonel tasarım monitörü ya da büyük ekran televizyona alternatif diye sınıflandırmak mümkün değil.</p>
<p>Bir monitörün Mini LED aydınlatma kullanması da tek başına masa başında daha iyi sonuç garantilemez. Yerel karartma bölgelerinin sayısı ve tepkisi, parlak arayüzlerde karanlık çevrede oluşabilecek ışık halkaları, yazı keskinliği ve ekranın çalışma mesafesine uygunluğu önem taşır. CES’te ürünü görmek bu soruların hepsini yanıtlamayabilir; test ölçümü ve nihai ürün bilgisi ayrıca gerekir.</p>
<h2 id="availability">Fiyat, model kodu ve Türkiye satışı açıklanmadı</h2>
<p>TCL’in ön duyurusunda 115 inçlik televizyon ile monitör için model kodu, fiyat, satışa çıkış tarihi veya Türkiye’ye özel bulunabilirlik bilgisi yok. Bu nedenle ürünlerin Türkiye’de satışa sunulacağını ya da mevcut TCL X11L modellerinin yerini alacağını söylemek için dayanak bulunmuyor. CES gösterimi, perakende lansmanı anlamına gelmiyor.</p>
<p>Fuar sırasında gelecek teknik açıklamalarda özellikle panel ölçüleri, yerel karartma ve HDR değerleri, bağlantı seçenekleri, güç tüketimi ve fiyatı izlemek gerekecek. TCL bu bilgileri paylaşırsa televizyon ile monitör arasındaki farkı ve serinin pazardaki yerini daha somut değerlendirmek mümkün olacak.</p>
<section class="quick-answer"><strong>Kısa cevap: TCL, CES 2027’de 115 inç SQD-Mini LED TV’yi ve kendi tanımıyla ilk SQD-Mini LED monitörünü sergileyecek.</strong><p>Şirketin duyurusunda ekranların model kodu, parlaklığı, yenileme hızı, fiyatı ve Türkiye satış tarihi yok. SQD-Mini LED’in gerçek performansı için fuardaki teknik bilgiler ve bağımsız ölçümler beklenmeli.</p></section>''',
}

template = ast.parse((ROOT / "scripts/publish_20261228_gemini_five_news.py").read_text("utf-8"))
helpers = [n for n in template.body if isinstance(n, ast.FunctionDef) and n.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())

if not (PUBLIC / ARTICLE["image"].lstrip("/")).is_file():
    raise FileNotFoundError(ARTICLE["image"])

paths = [PUBLIC / "index.html", PUBLIC / "haberler" / "index.html", PUBLIC / f'{ARTICLE["category"]}/index.html']
for path in paths:
    html = path.read_text("utf-8")
    path.write_text(html.replace(card(ARTICLE), ""), "utf-8")

home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
article_dir = PUBLIC / ARTICLE["slug"]
article_dir.mkdir(parents=True, exist_ok=True)
(article_dir / "index.html").write_text(make_page(ARTICLE, home), "utf-8")
for path in paths:
    html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(ARTICLE), path.read_text("utf-8"), count=1)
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
    links = ticker.group(2)
    links = re.sub(r' class="is-active"', "", links)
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
print("Added the TCL CES 2027 display story to its article page, homepage, archive, technology category, carousel, ticker and sitemap.")
