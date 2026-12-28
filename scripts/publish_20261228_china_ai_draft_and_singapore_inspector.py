"""Publish two sourced, distinct technology news stories for Dec. 28, 2026."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2026-12-28T18:03:00+03:00"
DAY = "28 Aralık 2026"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "cin-yapay-zeka-yasa-taslagi-ilk-inceleme-81-madde",
        "category": "yapay-zeka", "label": "Yapay Zekâ",
        "title": "Çin’in yapay zekâ yasa taslağı ilk incelemeye sunuldu: 81 madde, 6 bölüm",
        "description": "Çin’in Ulusal Halk Kongresi Daimî Komitesi, 28 Aralık’ta yapay zekâ alanına yönelik kapsamlı yasa taslağını ilk incelemeye aldı. Taslak henüz kabul edilmiş ya da yürürlüğe girmiş bir yasa değil.",
        "image": "/assets/magazine/china-great-hall-people-cc-by-4.jpg", "width": 1600, "height": 1200,
        "alt": "Pekin’de Ulusal Halk Kongresi toplantılarına ev sahipliği yapan Büyük Halk Salonu",
        "caption": 'Pekin’deki Büyük Halk Salonu. Fotoğraf: Philip Nalangan / <a href="https://commons.wikimedia.org/wiki/File:Great_Hall_of_the_People_Beijing_China.jpg" target="_blank" rel="noopener">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>. Fotoğraf 2006 tarihlidir; yasa taslağının toplantısından bir kare değildir.',
        "aside": [("Taslak hangi aşamada?", "#stage"), ("81 maddede hangi başlıklar var?", "#scope"), ("Gelişim ve güvenlik dengesi", "#balance"), ("Şirketler için bugün ne değişti?", "#impact")],
        "sources": [
            ("Dijital Çin / Xinhua — Yapay zekâ yasası taslağı ilk incelemeye sunuldu (28 Aralık 2026)", "https://www.digitalchina.gov.cn/2026/xwzx/szkx/202612/t20261228_5409280.htm"),
            ("Wikimedia Commons — fotoğraf ve CC BY 4.0 lisansı", "https://commons.wikimedia.org/wiki/File:Great_Hall_of_the_People_Beijing_China.jpg"),
        ],
        "body": '''
<p><strong>Çin’in yapay zekâya yönelik kapsamlı yasa taslağı, 28 Aralık 2026’da Ulusal Halk Kongresi Daimî Komitesi’nin ilk incelemesine sunuldu. Xinhua’nın aktardığı resmî özete göre metin altı bölüm ve 81 maddeden oluşuyor; yapay zekâ gelişimi, yönetişim, uluslararası iş birliği ve güvenlik sorumluluklarına yer veriyor. Taslak bu aşamada kabul edilmiş bir yasa değil; yürürlük tarihi de açıklanmış değil.</strong></p>
<p>Haberin kritik ayrımı “yeni kurallar yürürlüğe girdi” değil, “bir yasa taslağı yasama incelemesine girdi.” İlk inceleme, metnin yasama organındaki değerlendirme sürecinin başlangıç adımlarından biri. Taslağın son biçimi, görüşmelerin sonucu ve olası yürürlük takvimi bu duyuruda yer almıyor. Dolayısıyla şirketlere bugün itibarıyla bu taslak nedeniyle yeni bir yükümlülük başladı demek doğru olmaz.</p>
<h2 id="stage">Taslak hangi aşamada?</h2>
<p>Çin’in resmî devlet portalındaki Xinhua kaynaklı habere göre “Yapay Zekâ Yasası (Taslak)” 14. Ulusal Halk Kongresi Daimî Komitesi’nin 26. oturumunda ilk incelemeye sunuldu. Bu, bir kanun teklifinin değerlendirme gündemine girdiğini gösteriyor; kabul, yayımlanma ve yürürlüğe girme aşamalarının tamamlandığını göstermiyor.</p>
<p>Yasama sürecinde taslak üzerinde değişiklik yapılabilir. Bu nedenle kamuya yansıyan özet, nihai madde metni gibi okunmamalı. Haberin yayımlandığı tarihte erişilebilir resmî açıklama taslağın genel kapsamını anlatıyor; tam metnin hangi tarihte yayımlanacağı, komite değerlendirmelerinin ne zaman tamamlanacağı veya metnin kaç tur görüşüleceği açıklanmıyor.</p>
<h2 id="scope">81 maddede hangi başlıklar var?</h2>
<p>Resmî özet, düzenlemeyi beş geniş eksende anlatıyor. İlk olarak genel ilkeler ve devletin yapay zekâ koordinasyonu tarif ediliyor. İkinci eksen, araştırma ve geliştirme kapasitesi ile uygulamaların ve sektör ekosisteminin desteklenmesi. Üçüncü başlık, sınıflandırma ve kademeli yönetişim yaklaşımı; “kritik yapay zekâ” olarak nitelenen sistemler için özel kuralların taslakta yer alması.</p>
<p>Dördüncü bölüm uluslararası kurallar ve iş birliğine, beşinci eksen ise güvenlik yükümlülükleri ve hukuki sorumluluğa odaklanıyor. Özet, güvenlik yükümlülüklerinin yerine getirilmemesiyle risk veya ciddi sonuç doğması gibi durumlar için sorumluluk öngörüldüğünü belirtiyor. Fakat açıklama, sınıflandırma ölçütlerini, hangi aktörün hangi yükümlülüğü taşıyacağını veya yaptırımların nasıl uygulanacağını madde madde vermiyor.</p>
<h2 id="balance">Gelişim ve güvenlik dengesi nasıl kuruluyor?</h2>
<p>Taslak özeti, yapay zekâ gelişimi ile güvenliğin birlikte ele alınacağını söylüyor. Bu yaklaşım, yalnızca model sağlayıcılarını değil araştırma, ürünleştirme, kullanım ve uluslararası iş birliği gibi farklı alanları kapsayabilecek geniş bir çerçeve çiziyor. Ancak özet üzerinden hangi ürünlerin “kritik” sınıfına gireceği veya yükümlülüklerin risk seviyesine göre nasıl ayrılacağı sonucunu çıkarmak mümkün değil.</p>
<p>Bu tür kapsamlı çerçeve yasalarında tanımlar ve ikincil düzenlemeler belirleyici olabilir. “Yüksek risk”, “kritik sistem”, sağlayıcı ve dağıtıcı gibi kavramların nihai tanımı, uygulama kapsamını önemli ölçüde etkileyebilir. Bu haber aşamasında söz konusu tanımların ayrıntıları yayımlanan özet içinde bulunmadığı için, kapsamı kesinleşmiş gibi anlatmıyoruz.</p>
<h2 id="impact">Şirketler ve kullanıcılar için bugün ne değişti?</h2>
<p>Şimdilik kullanıcılar için yeni bir uygulama kuralı veya şirketler için yürürlüğe girmiş bir uyum takvimi duyurulmuş değil. Taslak, devletin yapay zekâ politikasını bir kanun çatısı altında toplama girişimi olarak izlenebilir; fakat bunun ürünlere, eğitim verilerine, algoritma açıklamalarına veya güvenlik testlerine yansıyacak kesin şartları, taslak metnin sonraki sürümleri ve yasama süreci netleştirecek.</p>
<p>Türkiye’deki geliştirici ve kurumlar açısından haberin pratik değeri, Çin pazarına ürün sunan şirketlerin mevzuat takibini erkenden yapması. Yine de bugün bir uyum kontrol listesi çıkarmak için bu özet yeterli değil. Tam taslak, son kabul edilen metin ve yürürlük tarihi görülmeden belirli bir teknik önlem ya da iş takvimi zorunluymuş gibi sunulmamalı.</p>
<section class="quick-answer"><strong>Kısa cevap: Çin’in kapsamlı yapay zekâ yasa taslağı ilk incelemeye sunuldu; metin henüz yasa olarak kabul edilmiş değil.</strong><p>Resmî özete göre taslak altı bölüm ve 81 madde içeriyor. Güvenlik, yönetişim ve uluslararası iş birliği başlıkları var; nihai kurallar ve yürürlük tarihi henüz belli değil.</p></section>
''',
    },
    {
        "slug": "singapur-megaspeed-sunucu-sorusturmasi-mufettis-atandi",
        "category": "bilgisayar", "label": "Bilgisayar",
        "title": "Singapur, Megaspeed ve bağlantılı üç şirketi incelemek için müfettiş atadı",
        "description": "Singapur Maliye Bakanlığı, sunucu alımlarındaki olası yanlış beyanlar ve bağlantılı faaliyetler üzerine dört şirketin işlerini incelemek üzere yasal yetkili müfettiş görevlendirdi. Atama, suçluluk kararı değil.",
        "image": "/assets/magazine/nvidia-gpu-cluster-cc-by-2.jpg", "width": 1200, "height": 1600,
        "alt": "Tesla ve Nvidia GPU birimlerinin bulunduğu tarihî bir sunucu kümesi fotoğrafı",
        "caption": 'Temsili ve tarihî donanım fotoğrafı: Tesla–NVIDIA GPU kümesi (2009). Fotoğraf: Steve Jurvetson / <a href="https://commons.wikimedia.org/wiki/File:Tesla-NVIDIA_GPU_cluster_(3706444821).jpg" target="_blank" rel="noopener">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>. Görsel soruşturmadaki sunucuları göstermiyor.',
        "aside": [("Müfettiş neyi inceleyecek?", "#inspector"), ("Sunucu alımları neden gündemde?", "#servers"), ("ABD dosyasıyla bağlantı", "#us-case"), ("İddia ile karar arasındaki fark", "#status")],
        "sources": [
            ("Singapore Ministry of Finance — Megaspeed ve üç şirket için müfettiş ataması (21 Aralık 2026)", "https://www.mof.gov.sg/news-resources/newsroom/appointment-of-inspector-to-investigate-megaspeed-international-pte-ltd-and-3-other-companies/"),
            ("U.S. Department of Justice — Sunucu ve ihracat kontrolü dosyasındaki iddianame duyurusu (8 Aralık 2026)", "https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china"),
            ("Wikimedia Commons — GPU kümesi fotoğrafı ve CC BY 2.0 lisansı", "https://commons.wikimedia.org/wiki/File:Tesla-NVIDIA_GPU_cluster_(3706444821).jpg"),
        ],
        "body": '''
<p><strong>Singapur Maliye Bakanlığı, Megaspeed International ile bağlantılı üç şirketin faaliyetlerini incelemek üzere Companies Act kapsamında müfettiş atadı. Bakanlığın 21 Aralık tarihli açıklaması, soruşturmanın sunucu satın alımlarına ilişkin olası yanlış beyanlar ve bağlantılı suçlar üzerinde yürüdüğünü; yeni incelemenin şirketlerin işleri, mali işlemleri ve yönetimine daha geniş bakabileceğini söylüyor. Atama bir suçluluk kararı değil.</strong></p>
<p>Gelişme, yüksek performanslı sunucu ve yapay zekâ çiplerinin uluslararası tedarik zincirindeki denetimlerin yalnızca ihracatçı ülkelerde değil, ticaret merkezlerinde de şirket faaliyetlerini kapsayabildiğini gösteriyor. Ancak Singapur’un atama açıklaması, Megaspeed veya diğer şirketlerin suç işlediğine karar vermiyor; devletin ek bilgi toplamak ve şirketlerin daha geniş işleyişini incelemek üzere yasal yetkili bir müfettiş görevlendirdiğini bildiriyor.</p>
<h2 id="inspector">Müfettiş neyi inceleyecek?</h2>
<p>Maliye Bakanlığına göre müfettiş, şirketlerin iş faaliyetleri, mali işlemleri ve yönetimi dâhil daha geniş konuları inceleyebilir. Atama 20 Aralık’ta yapılmış, kamuya 21 Aralık’ta duyurulmuş. Görevlendirilen kişi nTan Corporate Advisory CEO’su Nicky Tan Ng Kuang. Bakanlık, müfettişin bulgularını ikinci maliye bakanına sunacağını ve hükümetin gerektiğinde sonraki adımları değerlendireceğini belirtiyor.</p>
<p>Bu süreç, polisin ceza soruşturmasıyla aynı şey değil. Bakanlık açıklamasında Singapur Polisi ve Gümrük birimlerinin Şubat 2025’ten bu yana Megaspeed ve başka şirketleri, sunucu satın alımlarındaki yanlış beyanlar ve bağlantılı olası suçlar bakımından soruşturduğu yazıyor. Yeni şirketler müfettişi incelemesi ise şirketlerin genel iş ve mali ilişkileri gibi daha geniş kayıtları kapsayabilecek ayrı bir yasal mekanizma.</p>
<h2 id="servers">Sunucu alımları neden gündemde?</h2>
<p>Yüksek performanslı GPU sunucuları, büyük yapay zekâ modellerini eğitmek ve çalıştırmak için kullanılan temel altyapılardan. Bu donanımların nereden satın alındığı, hangi son kullanıcıya teslim edildiği ve ihracat kısıtlarının nasıl uygulandığı, tedarik zinciri denetimlerinde önem taşıyor. Singapur açıklaması, kendi soruşturmasının merkezinde sunucu alımına ilişkin yanlış beyan ihtimalinin bulunduğunu söylüyor; bu aşamada mahkemenin kesinleştirdiği bir ihlal açıklamıyor.</p>
<p>Bakanlık ayrıca Megaspeed’in ACRA’ya sunduğu 2025 mali yılı kayıtlarında gelir ve varlıklarda önemli artış görüldüğünü, bunun faaliyetlerin kapsamı hakkında sorular doğurduğunu belirtiyor. Bu, şirketin mali bildirimlerine dayalı hükûmet açıklamasıdır; tek başına usulsüzlük kanıtı değildir. Gelir ve varlık artışının nedenini veya hangi işlemlerden kaynaklandığını müfettişin incelemesi netleştirebilir.</p>
<h2 id="us-case">ABD dosyasıyla bağlantı ne?</h2>
<p>ABD Adalet Bakanlığı 8 Aralık 2026’da, Nvidia teknolojisi içeren yüksek performanslı sunucuların ihracat kontrollerini ihlal ederek Çin’e yönlendirildiği iddiasıyla güncellenmiş bir iddianame duyurdu. Bakanlık, dosyada Megaspeed ve müşterileri adına hareket edildiğinin öne sürüldüğünü belirtiyor. Bu, ABD savcılarının iddiası; sanıklar hakkında mahkûmiyet kararı anlamına gelmiyor.</p>
<p>İki resmî açıklama farklı yetki ve süreçleri anlatıyor. ABD dosyası, Amerikan ihracat kontrolü yasalarına ilişkin federal ceza davası; Singapur’daki atama ise dört şirketin işlerini şirketler hukuku kapsamında inceleyen müfettiş görevlendirmesi. Bu nedenle “Singapur, ABD’deki suçlamaları doğruladı” ya da “Megaspeed suçlu bulundu” sonucu çıkarılamaz. Singapur hükümeti, kendi soruşturmasının yerel hukuka ilişkin olası ihlalleri ele aldığını söylüyor.</p>
<h2 id="status">İddia ile karar arasındaki fark</h2>
<p>Şirket incelemesi, polis soruşturması, iddianame ve mahkeme kararı farklı aşamalar. Bir iddianamenin açıklanması savcılık makamının suçlama yönelttiğini gösterir; sanığın suçlu bulunduğu anlamına gelmez. Müfettiş atanması da yeni bilgi toplama ve şirketlerin kayıtlarını değerlendirme adımıdır. Bu haber yayımlanırken Singapur açıklaması, atanmış müfettişin bulgularını veya sonuç kararını içermiyor.</p>
<p>Önümüzdeki dönemde takip edilecek somut başlıklar, müfettişin bulgularının ne zaman sunulacağı, Singapur’daki devam eden polis soruşturmasının hangi aşamaya geldiği ve ABD’deki davanın mahkeme takvimi. Kurumlar yeni açıklama yapmadıkça şirketlerin faaliyet kapsamı, olası para cezaları veya sunucuların nihai kullanıcıları hakkında kesin rakam vermek mümkün değil.</p>
<section class="quick-answer"><strong>Kısa cevap: Singapur, Megaspeed ve bağlantılı üç şirketin faaliyetlerini incelemesi için yasal yetkili bir müfettiş atadı.</strong><p>Atama soruşturma ve inceleme adımı; suçluluk kararı değil. Singapur’un sunucu alımlarına ilişkin devam eden soruşturması ile ABD’deki ihracat kontrolü davası ayrı süreçler.</p></section>
''',
    },
]


def article_page(a: dict, home: str) -> str:
    title, desc = escape(a["title"], quote=True), escape(a["description"], quote=True)
    url, image_url = f'https://acartechs.com/{a["slug"]}/', f'https://acartechs.com{a["image"]}'
    head = home[:home.index("<main")]
    for pattern, replacement in [
        (r"<title>.*?</title>", f"<title>{title} · Acartechs</title>"),
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">'),
        (r'<link rel="canonical"[^>]+>', f'<link rel="canonical" href="{url}">'),
        (r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="article">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title} · Acartechs">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">'),
        (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{image_url}">'),
        (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{title} · Acartechs">'),
        (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{desc}">'),
        (r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{image_url}">'),
    ]:
        head = re.sub(pattern, replacement, head, count=1, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
    schema = {"@context":"https://schema.org", "@type":"NewsArticle", "headline":a["title"], "description":a["description"], "mainEntityOfPage":url, "image":image_url, "inLanguage":"tr-TR", "author":{"@type":"Organization","name":"Acartechs Editör","url":"https://acartechs.com/yazar/acartechs-editor/"}, "publisher":{"@type":"Organization","name":"Acartechs","url":"https://acartechs.com"}, "datePublished":STAMP}
    head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>'+json.dumps(schema, ensure_ascii=False)+"</script></head>")
    nav = "".join(f'<a class="side-link" href="{href}">{escape(label)}</a>' for label, href in a["aside"])
    sources = "".join(f'<li><a href="{escape(href, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a></li>' for label, href in a["sources"])
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/{a['category']}/">{escape(a['label'])}</a></nav><article><header class="article-intro"><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{STAMP}">{DAY}</time></div><h1>{escape(a['title'])}</h1><p>{escape(a['description'])}</p><div class="meta">{AUTHOR}<span>5 dk okuma</span><span>Haber · {escape(a['label'])}</span></div></header><figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{a['image']}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{a['image']}" width="{a['width']}" height="{a['height']}" fetchpriority="high" alt="{escape(a['alt'], quote=True)}"></div><figcaption>{a['caption']}</figcaption></figure><div class="article-layout"><div class="article-text">{a['body']}<section class="source-note"><h2>Kaynaklar</h2><ul>{sources}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{nav}</section><section class="side-panel"><h2>{escape(a['label'])}</h2><a class="side-link" href="/{a['category']}/">{escape(a['label'])} haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    return head + body + home[home.index("<footer"):]


def card(a: dict, *, slide: bool = False, lead: bool = False) -> str:
    cls = "front-slide front-slide-lead" if slide and lead else ("front-slide" if slide else "card")
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ""
    heading = "h2" if slide else "h3"
    loading = 'loading="eager" fetchpriority="high"' if lead else 'loading="lazy"'
    return f'''<article class="{cls}"{role} data-post data-category="{a['category']}"><a class="photo" href="/{a['slug']}/" aria-hidden="true" tabindex="-1"><img src="{a['image']}" alt="" width="800" height="500" {loading}></a><div><div class="meta"><a class="category" href="/{a['category']}/">{escape(a['label'])}</a><time datetime="{STAMP}">{DAY}</time></div><{heading}><a href="/{a['slug']}/">{escape(a['title'])}</a></{heading}><p>{escape(a['description'])}</p></div></article>'''


home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
for a in ARTICLES:
    target = PUBLIC / a["slug"] / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(article_page(a, home), "utf-8")
    for rel in ("index.html", "haberler/index.html", f"{a['category']}/index.html"):
        path = PUBLIC / rel
        html = path.read_text("utf-8")
        if f'href="/{a["slug"]}/"' not in html:
            html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(a), html, count=1)
            if count != 1:
                raise RuntimeError(f"No feed insertion point in {rel}")
            path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track_start = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track_start:], re.S))
if len(slides) < 2:
    raise RuntimeError("Expected two existing homepage carousel slots")
for a, match in reversed(list(zip(ARTICLES, slides[:2]))):
    start, end = track_start + match.start(), track_start + match.end()
    home = home[:start] + card(a, slide=True, lead=(a is ARTICLES[0])) + home[end:]
ticker_match = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker_match:
    links = ticker_match.group(2)
    for a in reversed(ARTICLES):
        if f'href="/{a["slug"]}/"' not in links:
            links = f'<a href="/{a["slug"]}/">{escape(a["title"])}</a>' + links
    links = re.sub(r' class="is-active"', "", links)
    links = re.sub(rf'(<a href="/{ARTICLES[0]["slug"]}/")', r'\1 class="is-active"', links, count=1)
    home = home[:ticker_match.start(2)] + links + home[ticker_match.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
xml = sitemap_path.read_text("utf-8")
for a in ARTICLES:
    url = f'https://acartechs.com/{a["slug"]}/'
    if url not in xml:
        xml = xml.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(xml, "utf-8")
print(f"Published {len(ARTICLES)} distinct, sourced stories and updated article, homepage, category, archive and sitemap pages.")
