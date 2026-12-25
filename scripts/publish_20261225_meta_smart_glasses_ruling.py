"""Publish an original report on the Dutch interim ruling about Meta smart glasses."""
from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SLUG = "hollanda-meta-akilli-gozluk-satis-yasagi-mahkeme-karari"
TITLE = "Amsterdam mahkemesinden Meta gözlüklerine geçici satış yasağı"
DESCRIPTION = "Amsterdam’daki iki ayrı geçici tedbir kararı, Meta gözlüklerinin Hollanda’da sunulmasını ve ülkede yaşayanlara ait kayıtların hukuki dayanak olmadan işlenmesini hedefliyor."
IMAGE = "/assets/magazine/meta-smart-glasses-dutch-ruling.svg"
DATE = "2026-12-25"
DATE_LABEL = "25 Aralık 2026"
COURT = "https://www.rechtspraak.nl/organisatie-en-contact/organisatie/rechtbanken/rechtbank-amsterdam/nieuws/2026/12/verkoop-meta-bril-in-nederland-verboden"
JUDGMENT = "https://deeplink.rechtspraak.nl/uitspraak?id=ECLI:NL:RBAMS:2026:12601"
JUDGMENT_DATA = "https://deeplink.rechtspraak.nl/uitspraak?id=ECLI:NL:RBAMS:2026:12602"
AP = "https://apnews.com/article/netherlands-meta-glasses-ban-18dbbeb3bfd5f4401945d70ae9c43b5f"
META = "https://about.fb.com/news/2026/07/metas-ai-glasses-your-questions-answered/"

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
    "@context": "https://schema.org", "@type": "NewsArticle", "headline": TITLE,
    "description": DESCRIPTION, "mainEntityOfPage": f"https://acartechs.com/{SLUG}/",
    "image": f"https://acartechs.com{IMAGE}", "inLanguage": "tr-TR",
    "author": {"@type": "Organization", "name": "Acartechs Editör", "url": "https://acartechs.com/yazar/acartechs-editor/"},
    "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"},
    "datePublished": DATE,
}
head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")

body = f"""<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/teknoloji/">Teknoloji</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/teknoloji/">Teknoloji</a><time datetime="{DATE}">{DATE_LABEL}</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Haber · Gizlilik</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1600" height="900" fetchpriority="high" alt="Kamera ve kayıt ışığı bulunan akıllı gözlüğü, mahremiyet ve veri işleme simgeleriyle gösteren özgün Acartechs çizimi"></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Amsterdam’daki mahkeme, 24 Aralık’ta iki ayrı geçici tedbir kararında Meta akıllı gözlüklerinin Hollanda’da halka sunulmasını yasakladı ve Hollanda’da yaşayan kişilere ait kayıtların hukuki dayanak olmadan işlenmesine sınır koydu. Kararlar, gizli kayıt riski ile görüntü ve ses verisinin kullanımı üzerine. Bu, Avrupa genelinde verilmiş nihai bir yasak değil.</strong></p>
<p>Dosyalardan biri Offlimits ve Firewall kuruluşlarının, diğeri Consumentenbond’un başvurusuyla açıldı. İlk karar, gözlüğün Hollanda’da sunulmasını ve kişisel verilerin işlenmesini; ikinci karar ise Meta Ireland’ın kayıtları geçerli hukuki dayanak olmadan işlemesini ele alıyor. Bu nedenle tarihleri ve para cezası tavanlarını tek bir hüküm gibi toplamak yanıltıcı olabilir.</p>
<h2 id="what">Mahkeme tam olarak neye karar verdi?</h2>
<p>Offlimits ve Firewall dosyasındaki karar, Meta’nın gözlükleri Hollanda’da halka sunmasını derhâl yasaklıyor. Aynı dosyada Meta Ireland’a, gözlükle kaydedilen ve Hollanda’da yaşayan kişilere bağlanabilen görüntü ya da ses verisini geçerli yasal dayanak olmadan işlememe ve yeniden işlememe emri verildi. Mahkeme bu kapsama yapay zekâ modeli eğitimi kullanımını da dâhil etti.</p>
<p>Consumentenbond dosyasındaki kişisel veri işleme yasağı ise karar tarihinden iki hafta sonra, 7 Ocak 2027’de yürürlüğe giriyor. Her iki dosyada da karara uyulmaması hâlinde para cezası 18 Ocak’tan itibaren işletilebiliyor; karar metinleri farklı hükümler için ayrı ayrı günlük 100 bin avro ve 10 milyon avroluk tavanlar belirliyor. Bunları tek bir “toplam 10 milyon avro” sınırı gibi okumamak gerekir. Yaptırım için ilgili kararın usulüne uygun tebliği de gerekiyor.</p>
<p>Bu kararlar hızlandırılmış yargılamada verilmiş geçici tedbirler. Ana davadaki nihai karar değiller. Satışa sunma yasağı Meta ve ilgili satıcı şirketlere yöneltilmiş; karar metninde mevcut kullanıcıların gözlüklerini kullanmayı bırakmasına yönelik genel bir emir bulunmuyor. Mahkeme, ilk dosyada gözlük üreticisi Luxottica’ya karşı açılan talepleri de yeterince temellendirilmediği için reddetti.</p>
<h2 id="reason">Gerekçe: kayıt ışığı ve çevredeki kişilerin verisi</h2>
<p>Mahkeme, gözlüğün sıradan bir gözlük gibi görünen tasarımı ile kayıt sırasında yanıp sönen LED göstergesinin fark edilmesindeki güçlüğün, çevredeki kişilerin habersiz kaydedilmesini kolaylaştırabileceği sonucuna vardı. Karar, sorumluluğun yalnızca gözlüğü takan kişide olmadığını; ürünü yeterli koruma önlemleri olmadan sunmanın da değerlendirildiğini söylüyor.</p>
<p>İkinci başlık kişisel veriler. Mahkeme, Instagram veya Facebook’a yüklenen kayıtların işlenmesini ve gözlüğün yapay zekâ asistanı kullanılırken çevrenin görüntüsünden yararlanılmasını ele aldı. Bu değerlendirme her çekimin mutlaka model eğitiminde kullanıldığı anlamına gelmiyor; kararın odağı, kişiyi belirlenebilir kılan verinin hangi hukuki dayanakla işlendiği.</p>
<h2 id="meta">Meta ne diyor, LED göstergesi neyi çözüyor?</h2>
<p>Associated Press’in aktardığına göre Meta karara katılmıyor ve itiraz edeceğini söylüyor. Şirket, ürünlerinde gizlilik önlemleri bulunduğunu ve geçerli düzenlemelere uyduğunu savunuyor. Meta’nın kendi açıklamasında, kayıt LED’inin fotoğraf veya video çekilirken yanıp söndüğü; ikinci nesil gözlüklerde ışık kapatılmaya çalışıldığında kameranın devre dışı bırakıldığı belirtiliyor.</p>
<p>Mahkeme, LED’in varlığını tek başına yeterli güvence saymadı: gözlüğün normal gözlüklerden kolay ayırt edilememesi ve ışığın çevredeki kişilerce fark edilmesinin garanti olmaması gerekçeler arasında. 12602 numaralı karar ayrıca, Meta AI’a “ne görüyorum?” gibi bir soru sorulurken görüntünün işlenebileceğini ve bu kullanımda kayıt LED’inin yanmadığına ilişkin dosyadaki bulguları ele alıyor. Bu, her AI isteğinin aynı biçimde kayıt yaptığı anlamına gelmiyor; mahkemenin incelediği senaryo, çevre görüntüsü gerektiren görsel sorular.</p>
<h2 id="turkey">Türkiye’deki kullanıcılar açısından anlamı</h2>
<p>Kararlar Hollanda’daki satışa ve ülkede yaşayan kişilerin verilerine ilişkin; Türkiye’de ürün satışının durduğunu göstermez ve Türkiye mevzuatının yerine geçmez. Yine de kamera taşıyan, sesle çalışan giyilebilir cihazlar için ortak bir soruyu görünür kılıyor: çevredeki kişi kaydedildiğini nasıl anlayacak, görüntü daha sonra hangi hizmette ve hangi amaçla işlenecek?</p>
<p>Gözlük veya benzeri cihaz kullananlar çekime başlamadan önce mekân kurallarını kontrol etmeli, çevredeki kişileri gözetmeli ve hassas ortamlarda kayıt yapmaktan kaçınmalı. Ürünü değerlendirenler de yalnızca kamera göstergesine değil, sesli asistanın çevreyi algılama biçimine, yüklenen medyanın saklanmasına, paylaşım ayarlarına ve üreticinin veri politikalarına bakmalı.</p>
<section class="quick-answer"><strong>Kısa cevap: Amsterdam mahkemesi Meta gözlüklerinin Hollanda’da satışa sunulmasını geçici olarak durdurdu; iki ayrı kararda ayrıca kişisel veri işleme yasakları getirdi.</strong><p>Kararlar Hollanda kapsamlı ve kesinleşmiş ana dava hükmü değil. Meta, AP’ye kararlara itiraz edeceğini söyledi; bu ifade, itirazın zaten yapıldığı anlamına gelmiyor.</p></section>
<section class="source-note"><h2>Kaynaklar</h2><ul><li><a href="{COURT}" target="_blank" rel="noopener">Amsterdam Bölge Mahkemesi — İki kararın resmî özeti</a></li><li><a href="{JUDGMENT}" target="_blank" rel="noopener">Rechtspraak.nl — Offlimits ve Firewall kararı (ECLI:NL:RBAMS:2026:12601)</a></li><li><a href="{JUDGMENT_DATA}" target="_blank" rel="noopener">Rechtspraak.nl — Consumentenbond kararı (ECLI:NL:RBAMS:2026:12602)</a></li><li><a href="{AP}" target="_blank" rel="noopener">Associated Press — Meta’nın itiraz açıklaması</a></li><li><a href="{META}" target="_blank" rel="noopener">Meta — Akıllı gözlüklerde kayıt LED’i ve gizlilik önlemleri</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu haberde</h2><a class="side-link" href="#what">Kararın kapsamı</a><a class="side-link" href="#reason">Mahkemenin gerekçesi</a><a class="side-link" href="#meta">Meta’nın yanıtı ve LED</a><a class="side-link" href="#turkey">Türkiye’deki kullanıcılar</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/mobil/">Mobil haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>"""

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
