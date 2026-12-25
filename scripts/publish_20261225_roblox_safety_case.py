"""Publish an original, sourced report on the FTC and states' Roblox suit."""
from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SLUG = "roblox-abd-cocuk-guvenligi-ebeveyn-denetimi-davasi"
TITLE = "Roblox’a ABD’de çocuk güvenliği davası: Ebeveyn denetimi tartışılıyor"
DESCRIPTION = "FTC, Pennsylvania ve Utah Roblox ile CEO’suna çocuk güvenliği, ebeveyn denetimleri ve çocukların gizliliği konusunda dava açtı. Şirket iddiaları reddediyor; dosyada henüz mahkeme kararı yok."
IMAGE = "/assets/magazine/roblox-ftc-parental-controls.svg"
DATE = "2026-12-25"
DATE_LABEL = "25 Aralık 2026"
DATE_ISO = "2026-12-25T20:23:25+03:00"
FTC = "https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-states-sue-roblox-putting-children-risk-online-sexual-predation-deceiving-users-about-safety"
COMPLAINT = "https://www.ftc.gov/legal-library/browse/cases-proceedings/2523015-roblox-corporation"
AP = "https://apnews.com/article/roblox-federal-trade-commission-ftc-pennsylvania-utah-lawsuit-4af35fed5926734a21ffcd0747815f82"
PARENTAL = "https://en.help.roblox.com/hc/en-us/articles/30428310121620-Parental-Controls-Overview"
FAQ = "https://en.help.roblox.com/hc/en-us/articles/30428248050068-Parental-Controls-FAQ"

home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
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
head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', '', head, flags=re.S)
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
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/oyun/">Oyun</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/oyun/">Oyun</a><time datetime="{DATE_ISO}">{DATE_LABEL}</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Haber · Çocuk güvenliği</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1600" height="900" fetchpriority="high" alt="Çevrimiçi oyunlarda ebeveyn denetimi, sohbet ayarları ve çocuk güvenliği konularını anlatan özgün Acartechs çizimi"></figure>
<div class="article-layout"><div class="article-text">
<p><strong>ABD Federal Ticaret Komisyonu (FTC), Pennsylvania ve Utah yetkilileriyle birlikte Roblox ve şirketin CEO’su David Baszucki’ye karşı dava açtı. Kurumlar platformun çocukları koruma önlemleri ve ebeveynlere verdiği güvenlik bilgileri hakkında çeşitli iddialar ileri sürüyor. Roblox bu iddiaları reddediyor. Dosya henüz mahkemenin ihlal tespit ettiği anlamına gelmiyor.</strong></p>
<p>Dava 21 Aralık’ta Utah federal mahkemesine sunuldu; FTC duyuruyu 22 Aralık’ta yayımladı. Bu gelişme, çevrimiçi oyunlarda sohbet, ebeveyn denetimi ve çocukların kişisel bilgilerinin nasıl işlendiği konusundaki tartışmayı yeniden gündeme taşıyor.</p>
<h2 id="case">FTC ve eyaletler ne iddia ediyor?</h2>
<p>FTC, Pennsylvania başsavcılığı ve Utah Tüketici Koruma Birimi tarafından sunulan şikâyet, Roblox’un çocuklar için güvenli bir ortam sunduğunu anlatırken ebeveynlerin denetim imkânlarını olduğundan güçlü gösterdiğini öne sürüyor. Kurumlara göre, aileler çocuklarının platform kullanımı ve iletişim özellikleri hakkında yeterince bilgilendirilmiyor; bazı kontrol ve hesap silme ayarlarını bulmak da zor olabiliyor. Bunlar davacıların iddialarıdır, mahkemece verilmiş hükümler değildir.</p>
<p>Şikâyetin bir başka bölümü, sohbet filtrelerinin ve iletişim sınırlamalarının platformun her yerinde aynı kapsamda işlemediği iddiasına odaklanıyor. FTC, bazı sohbet alanlarının ebeveynlerin açtığı kısıtlamaların dışında kalabildiğini ve kişisel bilgilerin paylaşılmasını önlemeye yönelik korumaların tüm deneyimlerde geçerli olmadığını savunuyor. Dosyada ayrıca 13 yaş altındaki çocukların kişisel verileri için ebeveyn bildirimi ve doğrulanabilir izin gerekliliklerine ilişkin COPPA iddiaları da bulunuyor.</p>
<h2 id="legal">Dava hangi yasaları ve sonuçları kapsıyor?</h2>
<p>FTC, federal tüketici koruma hükümleri ve Çocukların Çevrimiçi Gizliliğini Koruma Kuralı (COPPA) kapsamında; Pennsylvania ve Utah ise kendi tüketici koruma yasaları kapsamında başvuruda bulunuyor. FTC’nin açıklamasına göre COPPA, 13 yaş altındaki çocuklara yönelen veya bu yaştaki çocuklardan kişisel bilgi topladığını bilen çevrimiçi hizmetlere ebeveyn bilgilendirmesi ve doğrulanabilir ebeveyn izni yükümlülükleri getiriyor.</p>
<p>Kurumlar mahkemeden davranış değişikliği ve yasal yaptırımlar talep ediyor. Ancak başvuru yapılmış olması ceza verildiği veya Roblox’un suçlu bulunduğu anlamına gelmez. FTC’nin kısmen gizli sunduğu şikâyetin halka açık kopyası da bazı bölümleri karartılmış bir dosya; bu nedenle kurumların ileri sürdüğü her ayrıntıyı bağımsız biçimde doğrulanmış olay gibi yazmak doğru olmaz.</p>
<h2 id="roblox">Roblox davaya nasıl yanıt verdi?</h2>
<p>Associated Press’in aktardığı açıklamada Roblox, iddiaları “hatalı” bulduğunu ve platformda güçlü güvenlik önlemleri bulunduğunu savunuyor. Şirketin CEO’su David Baszucki, FTC’nin istediği koşulların yalnızca Roblox’a uygulanmasının çocukları daha az korunan başka platformlara yöneltebileceğini ileri sürdü. Baszucki ayrıca yaş doğrulaması ve yetişkinlerle çocuklar arasındaki iletişimi sınırlayan kuralların sektör genelinde benimsenmesi gerektiğini söyledi.</p>
<p>Bu açıklama şirketin savunma pozisyonunu yansıtıyor; davadaki iddiaların doğru ya da yanlış olduğuna dair mahkeme kararı değil. FTC’nin şikâyeti ile Roblox’un yanıtı bu yüzden ayrı tutulmalı. Yargılama ilerledikçe tarafların sunduğu kanıtlar ve mahkemenin değerlendirmesi sonucu belirleyecek.</p>
<h2 id="parents">Ebeveynler bugün hangi ayarları gözden geçirebilir?</h2>
<p>Dava, ailelerin kendi hesaplarında hangi ayarların açık olduğunu kontrol etmesinin yerine geçmiyor. Roblox’un güncel ebeveyn denetimi belgeleri; oyun içeriği, sohbet ve iletişim, harcama, ekran süresi, arkadaşlar ve gizlilik için yönetim seçenekleri tarif ediyor. Şirketin yardım sayfasına göre ayarların kapsamı çocuğun yaşına ve hesabın ebeveyn hesabıyla bağlanıp bağlanmadığına göre değişebiliyor.</p>
<ul><li>Çocuğun hesabını ebeveyn hesabına bağlama seçeneğini ve mevcut hesap izinlerini kontrol edin.</li><li>İletişim ayarlarında kimin mesaj gönderebildiğini ve çocukla sohbet edebildiğini gözden geçirin. Oyun geliştiricilerinin kendi eklediği bazı sohbet özellikleri, platformun genel sohbet ayarlarının dışında kalabilir.</li><li>Çocuğun oynayabildiği deneyimleri, arkadaş listesini, engelleme ve bildirme araçlarını inceleyin.</li><li>Robux harcamaları ve ekran süresi için hesabınızda mevcut olan sınırları ve bildirimleri değerlendirin.</li></ul>
<p>Menü isimleri, yaşa bağlı seçenekler ve özelliklerin kullanıma sunulması zamanla veya bölgeye göre değişebilir. Bu liste dava sonucunu tahmin etmez; ailelerin Roblox’un kendi yardım merkezindeki güncel ayarları kontrol etmesi için başlangıç noktasıdır.</p>
<h2 id="turkey">Türkiye’deki okur için ne anlama geliyor?</h2>
<p>Bu dava ABD’deki federal mahkemede açıldı ve FTC ile iki eyalet makamının başvurusunu kapsıyor. Tek başına Türkiye’deki Roblox erişimi, Türkiye’de yürürlükteki kurallar veya platformun bütün ülkelerdeki güvenlik uygulamaları hakkında yeni bir karar oluşturmuyor. Türkiye’de erişim durumuna dair ayrıca doğrulanmış bir açıklama olmadan “Roblox açıldı” ya da “kapatıldı” sonucu çıkarmamak gerekir.</p>
<p>Okur açısından somut başlık, ailelerin çocuk hesaplarında yaşa uygun içerik, sohbet, arkadaş ve harcama ayarlarını nereden yönettiğini bilmesi; ayrıca platformun açıkladığı kontrollerin her oyun ve iletişim alanında aynı sonucu verip vermediğini sorgulaması. Davanın ilerleyen aşamalarında mahkeme kayıtları, Roblox’un yanıtı ve uygulamada yapılabilecek değişiklikler takip edilmeli.</p>
<section class="quick-answer"><strong>Kısa cevap: FTC ile Pennsylvania ve Utah, Roblox’un çocuk güvenliği ve ebeveyn denetimleri konusundaki uygulamalarına dava açtı.</strong><p>İddialar henüz mahkeme kararı değil. Roblox suçlamaları reddediyor; aileler mevcut hesaplarında sohbet, içerik, harcama ve süre ayarlarını Roblox’un güncel yardım sayfasından kontrol edebilir.</p></section>
<section class="source-note"><h2>Kaynaklar</h2><ul><li><a href="{FTC}" target="_blank" rel="noopener">ABD Federal Ticaret Komisyonu — Dava duyurusu ve iddiaların özeti</a></li><li><a href="{COMPLAINT}" target="_blank" rel="noopener">ABD Federal Ticaret Komisyonu — Roblox Corporation dava dosyası</a></li><li><a href="{AP}" target="_blank" rel="noopener">Associated Press — Roblox’un yanıtı ve davanın kapsamı</a></li><li><a href="{PARENTAL}" target="_blank" rel="noopener">Roblox Destek — Ebeveyn denetimleri</a></li><li><a href="{FAQ}" target="_blank" rel="noopener">Roblox Destek — Ebeveyn denetimleri sık sorulan sorular</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu haberde</h2><a class="side-link" href="#case">Davacıların iddiaları</a><a class="side-link" href="#legal">Yasalar ve dava süreci</a><a class="side-link" href="#roblox">Roblox’un yanıtı</a><a class="side-link" href="#parents">Ebeveyn ayarları</a><a class="side-link" href="#turkey">Türkiye’deki okur için kapsam</a></section><section class="side-panel"><h2>Oyun haberleri</h2><a class="side-link" href="/oyun/">Oyun dünyasından diğer gelişmeler →</a><a class="side-link" href="/haberler/">Son haberlerin tamamı →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")

# Original editorial illustration: no platform screenshot or third-party logo.
art = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" role="img" aria-labelledby="title desc">
<title id="title">Çevrimiçi oyunlarda ebeveyn denetimi</title><desc id="desc">Oyun pencereleri, sohbet kontrolleri ve bir kalkan simgesiyle çocuk güvenliği tartışmasını anlatan özgün çizim.</desc>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#071528"/><stop offset="1" stop-color="#123b58"/></linearGradient><linearGradient id="cyan" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#77e1db"/><stop offset="1" stop-color="#2d9ad2"/></linearGradient><pattern id="grid" width="64" height="64" patternUnits="userSpaceOnUse"><path d="M64 0H0V64" fill="none" stroke="#d7efff" stroke-opacity=".07"/></pattern></defs>
<rect width="1600" height="900" fill="url(#bg)"/><rect width="1600" height="900" fill="url(#grid)"/>
<rect x="88" y="82" width="12" height="72" rx="6" fill="#4ed8bd"/><text x="128" y="128" fill="#b8dcf5" font-family="Arial,sans-serif" font-size="25" font-weight="700" letter-spacing="4">ACARTECHS · OYUN VE GÜVENLİK</text>
<text x="90" y="270" fill="#f5f9ff" font-family="Arial,sans-serif" font-size="68" font-weight="700">Ebeveyn denetimi</text><text x="90" y="350" fill="#f5f9ff" font-family="Arial,sans-serif" font-size="68" font-weight="700">ve çevrimiçi oyun</text><text x="94" y="414" fill="#bed1e2" font-family="Arial,sans-serif" font-size="27">Roblox davasında iddialar, yanıt ve aile ayarları</text>
<rect x="92" y="505" width="475" height="230" rx="22" fill="#102844" stroke="#3f7eaa" stroke-width="3"/><rect x="116" y="529" width="427" height="42" rx="12" fill="#183d5b"/><circle cx="142" cy="550" r="8" fill="#56d7bf"/><circle cx="169" cy="550" r="8" fill="#68aee2"/><circle cx="196" cy="550" r="8" fill="#c398e9"/><rect x="124" y="594" width="170" height="115" rx="14" fill="#173a58"/><rect x="312" y="594" width="211" height="24" rx="12" fill="#214965"/><rect x="312" y="634" width="171" height="16" rx="8" fill="#1e5273"/><rect x="312" y="665" width="190" height="16" rx="8" fill="#1e5273"/>
<path d="M905 410 1100 485v145c0 142-99 216-195 260-96-44-195-118-195-260V485z" fill="#102d49" stroke="url(#cyan)" stroke-width="12"/><path d="m810 624 64 64 131-150" fill="none" stroke="#69dfcb" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="1190" y="518" width="315" height="190" rx="20" fill="#102844" stroke="#4c9bc3" stroke-width="3"/><text x="1223" y="565" fill="#d5eafa" font-family="Arial,sans-serif" font-size="24" font-weight="700">AİLE AYARLARI</text><rect x="1224" y="590" width="226" height="20" rx="10" fill="#244f6d"/><rect x="1224" y="630" width="194" height="20" rx="10" fill="#244f6d"/><circle cx="1450" cy="600" r="15" fill="#50d6bd"/><circle cx="1418" cy="640" r="15" fill="#6ab0e3"/>
</svg>'''
(PUBLIC / "assets" / "magazine" / "roblox-ftc-parental-controls.svg").write_text(art, "utf-8")

def latest_card() -> str:
    return f'''<article class="card" data-post data-category="oyun"><a class="photo" href="/{SLUG}/" aria-hidden="true" tabindex="-1"><img src="{IMAGE}" alt="" width="800" height="500" loading="lazy"></a><div><div class="meta"><a class="category" href="/oyun/">Oyun</a><time datetime="{DATE_ISO}">{DATE_LABEL}</time></div><h3><a href="/{SLUG}/">{escape(TITLE)}</a></h3><p>{escape(DESCRIPTION)}</p></div></article>'''

card = latest_card()
for rel in ("index.html", "haberler/index.html"):
    path = PUBLIC / rel
    html = path.read_text("utf-8")
    if f'href="/{SLUG}/"' not in html:
        # A fresh story appears at the start of the home/archive cards.
        html = re.sub(r'(<div class="feed">)', r'\1' + card, html, count=1)
    if rel == "index.html":
        ticker = f'<a href="/{SLUG}/" class="is-active">{escape(TITLE)}</a>'
        html = re.sub(r'(<div class="pulse-links" data-news-ticker[^>]*>)', r'\1' + ticker, html, count=1)
        # Keep the six-slide carousel intact and make the current lead the new story.
        start = html.index('<div class="front-carousel-track"')
        a = html.index("<article", start)
        b = html.index("</article>", a) + len("</article>")
        lead = f'''<article class="front-slide front-slide-lead" role="group" data-carousel-slide aria-roledescription="slide" data-post data-category="oyun"><a class="photo" href="/{SLUG}/" aria-hidden="true" tabindex="-1"><img src="{IMAGE}" alt="" width="800" height="500" loading="eager" fetchpriority="high"></a><div><div class="meta"><a class="category" href="/oyun/">Oyun</a><time datetime="{DATE_ISO}">{DATE_LABEL}</time></div><h2><a href="/{SLUG}/">{escape(TITLE)}</a></h2><p>{escape(DESCRIPTION)}</p></div></article>'''
        html = html[:a] + lead + html[b:]
    path.write_text(html, "utf-8")

category = PUBLIC / "oyun" / "index.html"
html = category.read_text("utf-8")
if f'href="/{SLUG}/"' not in html:
    html = re.sub(r'(<div class="feed">)', r'\1' + card, html, count=1)
category.write_text(html, "utf-8")

news_sitemap = PUBLIC / "wp-sitemap.xml"
sitemap_html = news_sitemap.read_text("utf-8")
sitemap_entry = f"  <url><loc>https://acartechs.com/{SLUG}/</loc></url>\n"
if f"https://acartechs.com/{SLUG}/" not in sitemap_html:
    sitemap_html = sitemap_html.replace("</urlset>", sitemap_entry + "</urlset>")
    news_sitemap.write_text(sitemap_html, "utf-8")

print(f"Published page source, original cover, home lead/ticker, archive and Oyun category: /{SLUG}/")
