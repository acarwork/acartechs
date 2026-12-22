"""Generate Acartechs' sourced December 9, 2026 technology story."""
from html import escape
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "samsung-modexus-veri-merkezi-sogutma-satin-alma-2026"
TITLE = "Samsung, Modexus’u 14,5 milyar dolara almak için anlaştı"
DESCRIPTION = (
    "Samsung, veri merkezlerinde kullanılan hava ve sıvı soğutma çözümleri geliştiren "
    "ABD’li Modexus’u yaklaşık 14,5 milyar dolara satın almak üzere anlaşma imzaladı. "
    "İşlemin 2027 ortasında gerekli onayların ardından tamamlanması bekleniyor."
)
PHOTO = "https://www.modexussolutions.com/wp-content/uploads/2026/09/Data-Center-Hallway.webp"
PHOTO_PAGE = "https://www.modexussolutions.com/sustainability/"
SAMSUNG = "https://news.samsung.com/global/samsung-electronics-to-acquire-modexus-solutions-expanding-ai-data-center-cooling-solutions-for-future-growth"
MODEXUS = "https://investors.modexussolutions.com/news/news-details/2026/Modexus-Solutions-and-Samsung-Announce-Definitive-Agreement-for-Samsung-to-Acquire-Modexus-for-267-35-Per-Share-in-Cash/default.aspx"
AP = "https://apnews.com/article/6f897850e8d41fbd6f91d18fe3371768"
MODEXUS_COOLING = "https://www.modexussolutions.com/"

home = (PUBLIC / "index.html").read_text("utf-8")
head = home[:home.index("<main")]
footer = home[home.index("<footer"):]
head = re.sub(r"<title>.*?</title>", f"<title>{escape(TITLE)} · Acartechs</title>", head)
head = re.sub(
    r'<meta name="description" content="[^"]*">',
    f'<meta name="description" content="{escape(DESCRIPTION, quote=True)}">',
    head,
)
head = re.sub(
    r'<link rel="canonical"[^>]+>',
    f'<link rel="canonical" href="https://acartechs.com/{SLUG}/">',
    head,
)
head = head.replace(' class="active"', "")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/teknoloji/">Teknoloji</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/teknoloji/">Teknoloji</a><time datetime="2026-12-09">9 Aralık 2026</time></div>
<h1>{TITLE}</h1><p>{DESCRIPTION}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>5 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" style="height:auto;max-height:none" src="{PHOTO}" width="1600" height="864" fetchpriority="high" alt="Mavi ışıklı donanım kabinleriyle uzanan veri merkezi koridoru"><figcaption>Görsel: <a href="{PHOTO_PAGE}" rel="noopener">Modexus Solutions</a></figcaption></figure>
<div class="article-layout"><div class="article-text">
<p>Samsung Electronics, ABD merkezli Modexus Solutions’ın tamamını yaklaşık 14,5 milyar dolara satın almak üzere kesin anlaşma imzaladı. Şirketin açıklamasına göre hisse değerine dayalı bu tutar, Samsung’un veri merkezi soğutma ve ticari iklimlendirme alanındaki varlığını büyütme planının parçası. Satın alma henüz tamamlanmadı; taraflar işlemin gerekli onayların ardından 2027 ortasında kapanmasını bekliyor.</p>
<h2 id="strateji">Samsung, soğutma işini kıtalar arasında genişletiyor</h2>
<p>Samsung, Modexus’u Avrupa’daki FläktGroup ile birlikte küresel veri merkezi soğutma portföyünün iki dayanağından biri olarak konumlandırıyor. Şirket, Modexus’un hava ve sıvı soğutma çözümleri ile chiller teknolojisini; üretim kapasitesini ve Kuzey Amerika’daki müşteri tabanını bu genişlemenin unsurları olarak gösteriyor.</p>
<p>Modexus duyurusunda işlem tamamlandıktan sonra şirketin Samsung’un ayrı bir iştiraki olarak çalışacağı, mevcut yönetimin ve Wisconsin’deki merkezinin korunacağı belirtiliyor. Bu, açıklanan plan; kapanış öncesinde işletme yapısının değiştiği anlamına gelmiyor.</p>
<h2 id="sogutma">Veri merkezi soğutmasında hava, sıvı ve chiller ne yapıyor?</h2>
<p>Sunucular ve hızlandırıcılar çalışırken ısı üretir. Soğutma sistemi bu ısıyı donanımın güvenli çalışma aralığında tutmak için sunucu odasından ve binadan uzaklaştırır. Kullanılan mimari; raf yoğunluğuna, donanıma ve tesisin tasarımına göre değişebilir.</p>
<ul><li><strong>Hava soğutma:</strong> Fanlar ve hava akışı ısıyı sunucu bileşenlerinden alıp koridorlara ve soğutma ekipmanına taşır.</li><li><strong>Sıvı soğutma:</strong> Kapalı bir akışkan devresi, ısıyı donanıma daha yakın noktadan taşıyabilir. Bu yaklaşım, yüksek ısı yoğunluğuna sahip bazı kurulumlarda kullanılan seçeneklerden biridir; hava sistemlerinin her yerde yerini almış değildir.</li><li><strong>Chiller:</strong> Tesisin soğutma devresinde dolaşan akışkanı hedef sıcaklıkta tutmaya yarayan merkezi ekipmandır. Chiller tek başına tüm sunucu soğutmasını yapmaz; bina içi hava veya sıvı devreleri ve ısıyı dışarı atan diğer bileşenlerle birlikte çalışır.</li></ul>
<p>Modexus’un resmî ürün tanımında hava ve sıvı soğutma sistemleri birlikte yer alıyor. Samsung’un duyurusu da chiller teknolojisini özellikle anıyor. Anlaşma açıklaması belirli bir tesisin performansını, enerji tasarrufunu veya Samsung’un bu ürünlerle elde edeceği pazar payını vermiyor.</p>
<h2 id="kosullar">14,5 milyar dolarlık anlaşma hangi koşullara bağlı?</h2>
<p>Modexus’un işlem duyurusuna göre hissedarlara hisse başına 267,35 dolar nakit ödenecek ve finansman için ayrıca bir koşul öngörülmüyor. İşlem, Modexus hissedarlarının en az üçte ikisinin onayı, rekabet ve diğer düzenleyici izinler ile olağan kapanış koşullarına bağlı. Bu nedenle duyurulan tarih bir hedef; anlaşmanın tamamlandığı anlamına gelmiyor.</p>
<p>Samsung açısından duyurunun öne çıkardığı konu, yapay zekâ altyapısına yatırımı yalnızca çip ve bellekle sınırlamayıp tesisleri soğutan sistemlere de genişletmek. FläktGroup ve Modexus’un coğrafi ayak izleri bu stratejiyi destekleyebilir; ancak şirketlerin açıklamaları gelecekteki satış, verimlilik veya liderlik sonucunu garanti etmiyor.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{SAMSUNG}" rel="noopener">Samsung Global Newsroom — Satın alma duyurusu</a></li>
<li><a href="{MODEXUS}" rel="noopener">Modexus Solutions — Anlaşma koşulları</a></li>
<li><a href="{MODEXUS_COOLING}" rel="noopener">Modexus Solutions — Veri merkezi soğutma çözümleri</a></li>
<li><a href="{AP}" rel="noopener">Associated Press — Bağımsız haber</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#strateji">Satın alma planı</a><a class="side-link" href="#sogutma">Veri merkezi soğutması</a><a class="side-link" href="#kosullar">Kapanış koşulları</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/teknoloji/">Diğer teknoloji haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
