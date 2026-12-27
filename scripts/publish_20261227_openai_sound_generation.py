"""Publish an original, sourced explainer on sound generation in ChatGPT and Codex."""
from html import escape
from pathlib import Path
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SLUG = "openai-chatgpt-codex-ses-uretimi-sinirlar"
TITLE = "OpenAI, ChatGPT ve Codex’e ses üretimi ekledi: sınırlar neler?"
DESCRIPTION = (
    "ChatGPT ve Codex, metin komutlarıyla efekt, ortam sesi, enstrümantal müzik ve konuşma üretebiliyor. "
    "Erişim koşullarını, geliştirici akışını ve API ile ses düzenleme sınırlarını inceledik."
)
IMAGE = "/assets/magazine/openai-sound-generation-mixing-console.jpg"
DATE = "2026-12-27"
DATE_ISO = "2026-12-27T21:00:00+03:00"
DATE_LABEL = "27 Aralık 2026"
SOUND_CARD = "https://deploymentsafety.openai.com/sound"
HELP = "https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex"
RELEASES = "https://help.openai.com/en/articles/6825453-chatgpt-release-notes"
ANNOUNCEMENT = "https://community.openai.com/t/sound-generation-in-chatgpt-and-codex/1447015"
PHOTO_PAGE = "https://commons.wikimedia.org/wiki/File:Mixing_console_setup_in_a_modern_studio_showcasing_professional_sound_equipment_and_controls_undefined.jpg"
PHOTO_LICENSE = "https://creativecommons.org/licenses/by/2.0/"

asset = PUBLIC / IMAGE.lstrip("/")
asset.parent.mkdir(parents=True, exist_ok=True)
source_photo = Path.home() / "AppData" / "Local" / "Temp" / "sound-console-small.jpg"
if not source_photo.exists():
    raise FileNotFoundError(f"Expected downloaded source photo at {source_photo}")
shutil.copy2(source_photo, asset)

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
head = re.sub(r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="https://acartechs.com{IMAGE}">', head)
head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
head = head.replace(' class="active"', "")
schema = {
    "@context": "https://schema.org", "@type": "NewsArticle", "headline": TITLE,
    "description": DESCRIPTION, "mainEntityOfPage": f"https://acartechs.com/{SLUG}/",
    "image": f"https://acartechs.com{IMAGE}", "inLanguage": "tr-TR",
    "author": {"@type": "Organization", "name": "Acartechs Editör", "url": "https://acartechs.com/yazar/acartechs-editor/"},
    "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"},
    "datePublished": DATE_ISO,
}
head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yapay-zeka/">Yapay Zekâ</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="{DATE_ISO}">{DATE_LABEL}</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Haber · Üretken yapay zekâ</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1200" height="798" fetchpriority="high" alt="Ses tasarımında kullanılan bir ses mikseri ve kontrol düğmeleri"><figcaption>Temsili fotoğraf: Nenad Stojković / Wikimedia Commons, <a href="{PHOTO_LICENSE}" target="_blank" rel="noopener">CC BY 2.0</a>. OpenAI arayüzünün ekran görüntüsü değildir.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>OpenAI, 23 Aralık’ta ChatGPT ve Codex’e metin komutlarından ses üretip katmanlama özelliği ekledi. Kullanıcı; bir oyun sahnesi, animasyon veya video için efekt, ortam sesi, enstrümantal müzik ya da yazdığı metne bağlı konuşma tarif edebiliyor. Geliştirici açısından öne çıkan yenilik, ses taslağını proje üzerinde çalışırken aynı akışta istemek; önemli sınır ise özelliğin henüz API üzerinden sunulmaması.</strong></p>
<p>OpenAI’nin duyurusuna göre istek yalnızca “bir ses üret” demekle kalmıyor: komutta sesin nasıl duyulacağı ve ne zaman devreye gireceği de tarif edilebiliyor. Örneğin kapı açılırken kısa bir gıcırtı, sahne boyunca düşük seviyede yağmur veya belirli bir hareketten sonra gök gürültüsü istenebiliyor. İlk sonucu beğenmeyen kullanıcı, yağmuru kısmak ya da gök gürültüsünü iki saniye geciktirmek gibi yeni talimatlarla düzenleme isteyebiliyor.</p>
<h2 id="workflow">Bir oyun veya videoda pratikte ne değişiyor?</h2>
<p>Bağımsız geliştirici, prototipinde her geçiş ve etkileşim için geçici bir ses bankası hazırlamak zorunda kalmadan sahneye uygun taslaklar deneyebilir. Örneğin menü açılışına kısa bir tık, orman sahnesine rüzgâr ve uzaktaki kuşlar, oyuncu hasar aldığında tek bir belirgin uyarı sesi tarif edilebilir. Animasyon veya videoda da zaman işaretleri, olay sırası ve katmanlar komutta belirtilebilir. Bu, fikir denemeyi hızlandırabilir; ancak Acartechs bu yazıda ses kalitesini bağımsız biçimde ölçmüş değildir. “Yüksek kaliteli stereo” ifadesi OpenAI’nin ürün tanımıdır.</p>
<p>Ses aynı üretim akışında istenebilse de son teslim dosyasının proje gereksinimlerine uygunluğu ayrıca kontrol edilmeli. Ses seviyeleri, kesim noktaları, döngüye girerken oluşan tık sesi, diyalog anlaşılırlığı ve farklı hoparlörlerdeki denge insan kulağıyla dinlenmeli. Bir prototipte işe yarayan ses; yayın, oyun mağazası veya reklam teslimi için otomatik olarak hazır kabul edilemez.</p>
<h2 id="availability">Kimler kullanabiliyor?</h2>
<p>OpenAI’nin yardım sayfası, ses üretiminin web ve masaüstünde tüm ücretli ChatGPT planlarına küresel olarak açıldığını belirtiyor. ChatGPT içinde “Work” kullanımında daha yüksek akıl yürütme seçeneği gerekiyor; Instant modunda çalışmıyor ve kullanım sınırları uygulanıyor. Codex tarafındaki erişim, uygun ücretli plan ve masaüstü/web deneyimi üzerinden tanımlanıyor. Ekranında görünmüyorsa hesap planı, uygulamanın güncelliği ve çalışma modu ilk kontrol noktaları.</p>
<h2 id="limits">Özellik neleri yapamıyor?</h2>
<div class="table-wrap"><table><thead><tr><th>İstek</th><th>Durum</th><th>Pratik karşılığı</th></tr></thead><tbody>
<tr><th>Sahne için efekt ve ortam sesi</th><td>Destekleniyor</td><td>Ses türü, katman ve zamanlama metinle tarif edilebiliyor.</td></tr>
<tr><th>Enstrümantal müzik</th><td>Destekleniyor</td><td>Yaratıcı projeler için müzik üretilebiliyor; ayrı bir şarkı üreticisi değil.</td></tr>
<tr><th>Şarkı sözü, vokalli şarkı veya sanatçı tarzı</th><td>Desteklenmiyor</td><td>OpenAI, bağımsız şarkı, söz, şarkı söyleme ve belirli sanatçı tarzını taklit etme isteklerinin kapsam dışında olduğunu söylüyor.</td></tr>
<tr><th>Ses klonlama</th><td>Desteklenmiyor</td><td>Yazılan metin sentetik sesle seslendirilebilir; mevcut bir kişinin sesi kopyalanamaz.</td></tr>
<tr><th>Yüklenmiş kaydı düzenleme veya API</th><td>Şimdilik yok</td><td>Yüklenen kayıttan gürültü temizleme, ses referansı alma ve API entegrasyonu sunulmuyor.</td></tr>
</tbody></table></div>
<p>Bu ayrım özellikle üretim hattı kuran ekipler için önemli. Araca “oyunumdaki bu WAV dosyasını temizle” demek mevcut bilgilere göre desteklenen kullanım değil; yeni bir sesin metinden üretilmesi hedefleniyor. API olmadığından da ses üretimini kendi uygulamasının içine doğrudan bağlamak isteyen geliştirici, bu özelliği bugün otomatik üretim sunucusu gibi kullanamıyor. Üretilen taslakları projeye alma ve son miksaj akışı ayrıca planlanmalı.</p>
<h2 id="safety">Konuşma üretiminde güvenlik ve köken</h2>
<p>OpenAI’nin yayımladığı Sound System Card, sistemin kullanıcı tarafından sağlanan metni seslendirmek üzere tasarlandığını ve metin olmadan güvenilir konuşma üretmediğini anlatıyor. Şirket, üretim öncesinde isteği; teslimden önce de çıkan sesi politika ihlalleri açısından denetleyen iki aşamalı bir güvenlik katmanı kullandığını bildiriyor. Aynı belgede, ses kliplerine Google DeepMind SynthID ile algılanması güç bir filigran eklendiği belirtiliyor; çok kısa veya başka seslerle karıştırılmış kliplerde filigranın tespiti zorlaşabilir.</p>
<p>Dolayısıyla üreticiler yine de gerçek kişilerin adını, sesini veya rızası olmadan taklit edilen bir kimliği kullanmamalı. Sentetik konuşmayı gerçek bir açıklama ya da kayıt gibi sunmak da izleyiciyi yanıltabilir. Sesin nerede yayımlanacağına, kişisel veri ve izin şartlarına göre insan kontrolü ve gerekli açıklama sorumluluğu devam ediyor.</p>
<h2 id="developer">Geliştirici için kısa deneme akışı</h2>
<ol><li>Sahnedeki olayı ve sesin görevini belirtin: “Kapı açılırken tek, kısa ve ahşap bir gıcırtı.”</li><li>Zamanlamayı sahneye bağlayın: “Kapı kolu hareketinden hemen sonra başlasın, açılış tamamlanınca bitsin.”</li><li>Katmanları ayrı tarif edin: “Arka planda düşük seviyede yağmur; gök gürültüsü yalnızca ışık çakmasından sonra.”</li><li>İlk sonucu kulaklıkta dinleyip tek değişkeni hedefleyin: “Yağmuru azalt, gıcırtıyı daha kısa yap.”</li><li>Dosyayı asıl projede deneyin; döngü, seviye, lisans ve sahne senkronunu yayın öncesi kontrol edin.</li></ol>
<p>Bu beş adım, OpenAI’nin tarif ettiği metinle ses isteme ve yinelemeli düzenleme yaklaşımını pratik bir prototip akışına çeviriyor. Gerçek üretim için API ve yüklenmiş sesi düzenleme seçenekleri bulunmadığından, bu özellik bugün tek başına profesyonel bir ses düzenleme yazılımının yerine geçmiyor.</p>
<section class="quick-answer"><strong>Kısa cevap: ChatGPT ve Codex, ücretli kullanıcıların metinle yeni efekt, ortam sesi, enstrümantal müzik ve konuşma üretmesine izin veriyor.</strong><p>Şimdilik API, yüklenmiş kaydı düzenleme ve ses klonlama yok. Geliştirici için en uygun ilk kullanım prototip ve sahne taslağı; son miksajı ve yayın kontrolünü yine proje içinde yapmak gerekiyor.</p></section>
<section class="source-note"><h2>Kaynaklar</h2><ul><li><a href="{RELEASES}" target="_blank" rel="noopener">OpenAI — ChatGPT sürüm notları, 23 Aralık</a></li><li><a href="{HELP}" target="_blank" rel="noopener">OpenAI Yardım Merkezi — ChatGPT ve Codex’te ses üretimi</a></li><li><a href="{SOUND_CARD}" target="_blank" rel="noopener">OpenAI — Sound System Card</a></li><li><a href="{ANNOUNCEMENT}" target="_blank" rel="noopener">OpenAI Developer Community — Sound duyurusu</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu haberde</h2><a class="side-link" href="#workflow">Üretim akışı</a><a class="side-link" href="#availability">Erişim koşulları</a><a class="side-link" href="#limits">Desteklenen ve desteklenmeyenler</a><a class="side-link" href="#safety">Güvenlik ve filigran</a><a class="side-link" href="#developer">Geliştirici deneme akışı</a></section><section class="side-panel"><h2>Yapay zekâ</h2><a class="side-link" href="/yapay-zeka/">Yapay zekâ haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")

def card(cls: str = "card") -> str:
    return f'''<article class="{cls}" data-post data-category="yapay-zeka"><a class="photo" href="/{SLUG}/" aria-hidden="true" tabindex="-1"><img src="{IMAGE}" alt="" width="800" height="500" loading="lazy"></a><div><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="{DATE_ISO}">{DATE_LABEL}</time></div><h3><a href="/{SLUG}/">{escape(TITLE)}</a></h3><p>{escape(DESCRIPTION)}</p></div></article>'''

for rel in ("index.html", "haberler/index.html"):
    path = PUBLIC / rel
    html = path.read_text("utf-8")
    if f'href="/{SLUG}/"' not in html:
        html = re.sub(r'(<div class="feed">)', r'\1' + card(), html, count=1)
    if rel == "index.html":
        ticker = f'<a href="/{SLUG}/" class="is-active">{escape(TITLE)}</a>'
        if f'href="/{SLUG}/"' not in html.split('data-news-ticker', 1)[1].split('</div>', 1)[0]:
            html = re.sub(r'(<div class="pulse-links" data-news-ticker[^>]*>)', r'\1' + ticker, html, count=1)
        start = html.index('<div class="front-carousel-track"')
        a = html.index("<article", start)
        b = html.index("</article>", a) + len("</article>")
        lead = f'''<article class="front-slide front-slide-lead" role="group" data-carousel-slide aria-roledescription="slide" data-post data-category="yapay-zeka"><a class="photo" href="/{SLUG}/" aria-hidden="true" tabindex="-1"><img src="{IMAGE}" alt="" width="800" height="500" loading="eager" fetchpriority="high"></a><div><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="{DATE_ISO}">{DATE_LABEL}</time></div><h2><a href="/{SLUG}/">{escape(TITLE)}</a></h2><p>{escape(DESCRIPTION)}</p></div></article>'''
        html = html[:a] + lead + html[b:]
    path.write_text(html, "utf-8")

category = PUBLIC / "yapay-zeka" / "index.html"
html = category.read_text("utf-8")
if f'href="/{SLUG}/"' not in html:
    html = re.sub(r'(<div class="feed">)', r'\1' + card(), html, count=1)
category.write_text(html, "utf-8")

sitemap = PUBLIC / "wp-sitemap.xml"
xml = sitemap.read_text("utf-8")
if f"https://acartechs.com/{SLUG}/" not in xml:
    xml = xml.replace("</urlset>", f"  <url><loc>https://acartechs.com/{SLUG}/</loc></url>\n</urlset>")
    sitemap.write_text(xml, "utf-8")

print(f"Published article, cover and listings: /{SLUG}/")
