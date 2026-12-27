"""Publish two independently sourced Acartechs news articles for 27 Dec 2026.

This script rewrites each article page and inserts each listing only when absent.
It uses real, attributed source media already present in public/assets/magazine.
"""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
DATE_ISO = "2026-12-27T19:33:51+03:00"
DATE_LABEL = "27 Aralık 2026"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "sam-altman-abd-yapay-zeka-denetim-kurumu-onerisi",
        "title": "Sam Altman, ABD’de yapay zekâ denetimi için federal kurum önerdi",
        "description": "OpenAI CEO’su, güçlü yapay zekâ sistemleri için güvenlik eşikleri ve denetim yetkisi olan bir federal kurum istiyor. Öneri henüz yürürlükte bir düzenleme değil.",
        "category": "yapay-zeka",
        "label": "Yapay Zekâ",
        "image": "/assets/magazine/sam-altman-village-global-2022.jpg",
        "image_alt": "OpenAI CEO’su Sam Altman, 2022’de The Grove etkinliğinde",
        "caption": 'Sam Altman, Kasım 2022’de The Grove etkinliğinde. Fotoğraf: Village Global / <a href="https://commons.wikimedia.org/wiki/File:%E2%80%9CSam_Altman%E2%80%9D_by_Village_Global_(Cropped).jpg" target="_blank" rel="noopener">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>.',
        "width": 940,
        "height": 1600,
        "kind": "Yapay zekâ politikası",
        "reading": "6 dk okuma",
        "sources": [
            ("Associated Press — Altman’ın federal denetim çağrısı", "https://apnews.com/article/3d10f19c663c16ac63dac554bcf4830f"),
            ("OpenAI Global Affairs — Advancing at the Pace of Human Control", "https://openaiglobalaffairs.substack.com/p/advancing-at-the-pace-of-human-control"),
            ("Associated Press — ABD görev gücünün mevcut yasalar hakkındaki notu", "https://apnews.com/article/6c095e3a3ca9e7fe69ff90e9dbfdde0c"),
        ],
        "body": '''
<p><strong>OpenAI CEO’su Sam Altman, ABD’de en güçlü yapay zekâ sistemlerini denetleyecek yeni bir federal kurum kurulmasını önerdi. 23 Aralık tarihli açıklamasında ortak kapasite sınırları, bu eşikleri aşmadan önce güvenlik değerlendirmeleri ve gerektiğinde geliştirme süreçlerini inceleme yetkisi istedi. Bu, Altman ile OpenAI’nin politika önerisi; yeni kurum kurulmuş ya da öneri yasalaşmış değil.</strong></p>
<p>Associated Press’in haberine göre Altman, modellerin bazı önemli alanlarda insanlardan daha iyi performans gösterebildiğini söyleyerek konunun federal yönetimce ele alınması gerektiğini savundu. Önerinin odağı tüm yapay zekâ uygulamaları değil, en ileri sistemleri geliştiren sınırlı sayıdaki şirket. Bu kapsamın nasıl tanımlanacağı ise henüz net bir mevzuat metniyle belirlenmiş değil.</p>
<h2 id="what">Altman’ın önerdiği kurum ne yapacak?</h2>
<p>OpenAI’nin 15 Aralık’ta yayımladığı politika metni iki hedefi birlikte sayıyor: yapay zekânın yol açabileceği ciddi zararları önlemek ve insanların teknolojinin faydalarına erişmesini sağlamak. Şirket, en güçlü sistemler için ortak kapasite eşikleri konmasını; geliştiricilerin bir üst seviyeye geçmeden önce güvenlik değerlendirmesi sunmasını; kurumun geliştirme sürecini kendi uzmanlarıyla veya bağımsız uzmanlarla inceleyebilmesini öneriyor.</p>
<p>Altman’ın sonraki açıklaması bu çerçeveyi daha ileri taşıyor: insan kontrolünü korumak amacıyla, gelecekte sistemlerin insanlara kıyasla ne kadar yetenekli olabileceğine sınır koyulabileceğini belirtiyor. Bu söz, bugün için tanımlanmış bir teknik eşik ya da uygulanabilir ölçüm standardı anlamına gelmiyor. “Zekâ”yı tek sayı ile sıralamak da gerçek dünyadaki görev, risk ve kullanım koşullarını tek başına açıklamayabilir.</p>
<h2 id="status">ABD’de şimdi ne değişiyor?</h2>
<p>Okur açısından kısa yanıt: bu açıklama nedeniyle ABD’de geliştiricilerin bugün uyması gereken yeni bir federal izin süreci başlamış değil. AP haberi, Altman ve OpenAI Başkanı Greg Brockman’ın bu ay Washington’da milletvekilleri ve yönetim yetkilileriyle kurum fikrini görüştüğünü aktarıyor. Görüşme yapılması, Kongre’nin bir yasa tasarısını kabul ettiği veya yürütmenin yeni kurumu kurduğu anlamına gelmiyor.</p>
<p>Bağlamı değerlendirirken iki farklı yaklaşımı ayırmak gerekiyor. AP’nin 22 Aralık tarihli haberinde, Beyaz Saray’ın yapay zekâ görev gücünün mevcut federal yasaların uygulanabileceğini savunan bir hukuki not yayımladığı aktarılıyor. Bu not, Altman’ın önerdiği yeni kurumla aynı şey değil: biri mevcut yetkilerin nasıl kullanılabileceğine ilişkin yönetim değerlendirmesi, diğeri ise yeni bir gözetim yapısı kurulmasına yönelik şirket önerisi.</p>
<h2 id="questions">Tartışmanın asıl zor soruları</h2>
<div class="table-wrap"><table><thead><tr><th>Başlık</th><th>Önerideki yön</th><th>Henüz yanıtı olmayan soru</th></tr></thead><tbody>
<tr><th>Kapsam</th><td>En güçlü sistemleri geliştiren az sayıdaki şirket</td><td>Bir modeli “en güçlü” yapan ölçüt, açık ağırlıklı modellerin durumu ve eşiğin kim tarafından belirleneceği</td></tr>
<tr><th>Güvenlik incelemesi</th><td>Kapasite eşiği aşılmadan önce güvenlik kanıtı ve uzman incelemesi</td><td>Testlerin tekrarlanabilirliği, gizli bilgiye erişim ve kararın itiraz yolu</td></tr>
<tr><th>İnsan kontrolü</th><td>İleride sistem yeteneklerine insanlarla kıyaslı sınırlar koyma fikri</td><td>“İnsanlardan daha yetenekli” olmanın hangi görevlerde ve nasıl ölçüleceği</td></tr>
<tr><th>Ekonomik etki</th><td>Güvenlik ile teknolojiye geniş erişimi birlikte koruma hedefi</td><td>Uyum maliyetlerinin yeni girişimleri ve araştırma kurumlarını dışarıda bırakmaması</td></tr>
</tbody></table></div>
<p>Burada OpenAI’nin öneriyi sunan ve olası kuralların muhatabı olabilecek şirketlerden biri olduğu gözden kaçmamalı. Bu durum tek başına kötü niyet kanıtı değildir; ancak kuralların kim tarafından yazılacağı, karar vericilerin bağımsızlığı, kamuya açıklanacak güvenlik kanıtı ve küçük geliştiriciler üzerindeki maliyetler tasarımın merkezinde olmalı. Sektör oyuncularının görüş sunması olağan; nihai kararın demokratik denetime, açık usule ve çıkar çatışmalarını yönetecek güvencelere dayanması ayrı bir gereklilik.</p>
<h2 id="reader">Türkiye’deki geliştirici ve kullanıcılar için anlamı</h2>
<p>Bu öneri doğrudan Türkiye’de yeni bir yükümlülük getirmiyor. Türkiye’deki geliştiriciler için yakın vadede pratik olan, ABD’deki politika tartışmasını yürürlükteki bir kural gibi yorumlamamak ve kullandıkları modellerin hizmet koşulları, veri işleme ve güvenlik belgelerini izlemek. Büyük modellerin denetim rejimi değişirse, API erişimi, değerlendirme şartları ve ürün lansman takvimleri etkilenebilir; bunlar şu an olası sonuçlar, açıklanmış kararlar değil.</p>
<p>Bir gelişmenin teklif aşamasından yürürlüğe girmesine kadar izlemesi gereken yol da önem taşıyor: kurum önerisi, taslak yetki ve kapsam, Kongre’de yasa veya başka bir yasal dayanak, kurumun uygulama kuralları, ardından denetim. Bu aşamalardan hangisinin gerçekleştiği resmi belgelerle doğrulanmadan “ABD yapay zekâyı denetlemeye başladı” demek doğru olmaz.</p>
<section class="quick-answer"><strong>Kısa cevap: Altman, en ileri yapay zekâ sistemlerini federal bir kurumun denetlemesini öneriyor.</strong><p>Güvenlik eşikleri, uzman incelemesi ve ileride yetenek sınırları önerinin parçaları. Ancak 27 Aralık 2026 itibarıyla bunlar bir şirketin politika çağrısı; açıklama tek başına yasa veya kurulmuş bir düzenleyici kurum değil.</p></section>
''',
        "aside": [("Ne öneriliyor?", "#what"), ("Yürürlükte mi?", "#status"), ("Açık sorular", "#questions"), ("Türkiye’ye etkisi", "#reader")],
    },
    {
        "slug": "github-secret-scanning-anthropic-baseten-algi-layicilari",
        "title": "GitHub secret scanning’e Anthropic ve Baseten anahtar algılayıcıları ekledi",
        "description": "Yeni kapsam Anthropic OAuth bilgileri, Baseten API anahtarları ve iki hizmetin daha sırlarını içeriyor. Push protection kapsamı ile plan şartlarını ayırdık.",
        "category": "yazilim",
        "label": "Yazılım",
        "image": "/assets/magazine/github-secret-scanning-push-protection.jpg",
        "image_alt": "GitHub Desktop arayüzünde bir değişiklik hazırlama ekranı; ekran görüntüsü GitHub Blog’dan",
        "caption": 'GitHub Advanced Security ayarlarında secret scanning ve push protection seçenekleri. Ekran görüntüsü: <a href="https://github.blog/news-insights/product-news/push-protection-is-generally-available-and-free-for-all-public-repositories/" target="_blank" rel="noopener">GitHub Blog</a>.',
        "width": 1184,
        "height": 900,
        "kind": "Geliştirici güvenliği",
        "reading": "5 dk okuma",
        "sources": [
            ("GitHub Changelog — yeni secret scanning algılayıcıları", "https://github.blog/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/"),
            ("GitHub Docs — secret scanning için push protection’ı etkinleştirme", "https://docs.github.com/en/code-security/how-tos/secure-your-secrets/prevent-future-leaks/enable-push-protection"),
            ("GitHub Docs — push protection nasıl çalışır?", "https://docs.github.com/en/code-security/concepts/secret-security/push-protection"),
            ("GitHub Blog — push protection’ın herkese açık depolarda ücretsiz olması", "https://github.blog/news-insights/product-news/push-protection-is-generally-available-and-free-for-all-public-repositories/"),
        ],
        "body": '''
<p><strong>GitHub, 26 Aralık tarihli changelog duyurusunda secret scanning kapsamına Anthropic OAuth bilgileri, Baseten API anahtarları, LogicMonitor SCIM token’ları ve Stone Pagamentos Transactional PRD API anahtarlarını ekledi. Push protection açık depolarda Anthropic OAuth token ve client secret türlerini varsayılan olarak engelliyor; duyuru, Baseten anahtarlarının da push sırasında varsayılan blok kapsamına girdiğini söylemiyor.</strong></p>
<p>Bu ayrım önemli: secret scanning bir depoda bilinen sır örüntülerini bulup uyarı üretebilir; push protection ise desteklenen türleri depoya gönderilmeden önce durdurmaya çalışır. Yeni bir algılayıcının “secret scanning’e eklendi” denmesi, o türün bütün planlarda ve her gönderim yolunda bloklanacağı anlamına gelmez.</p>
<h2 id="new-detectors">Hangi anahtar türleri kapsama girdi?</h2>
<p>GitHub’ın changelog’unda listelenen yeni örüntüler şunlar: Anthropic erişim, yenileme ve istemci sırrı OAuth bilgileri; Baseten API anahtarı; LogicMonitor SCIM token’ı; Stone Pagamentos’un Transactional PRD API anahtarı. Bu etiketler, ürünlerin API kullanımında erişim sağlayabilecek hassas bilgileri tanımlıyor. Bir eşleşme bulunduğunda geliştirici veya depo yöneticisi uyarıyı inceleyebiliyor.</p>
<p>GitHub, Anthropic OAuth token’ları ve client secret’ları için push protection varsayılanlarının genişletildiğini ayrıca belirtiyor. Bu özellik etkin olduğunda tanınan değerler gönderim sırasında engellenebiliyor. Baseten için duyurudaki fark şu: genel secret scanning algılaması ve iş ortağı bildirimi belirtiliyor; Baseten anahtarı push protection varsayılan listesinde sayılmıyor. Bu yüzden “GitHub artık tüm Baseten anahtarlarını push sırasında durduruyor” sonucu çıkarılamaz.</p>
<h2 id="baseten">Baseten anahtarı bulunursa ne olur?</h2>
<p>GitHub’ın iş ortağı programına ilişkin duyurusu, herkese açık depoda Baseten API anahtarı saptandığında bilgiyi Baseten’e iletebileceğini; sağlayıcının anahtarı iptal edip yenileme sürecini başlatabileceğini anlatıyor. Bu, anahtarın kendiliğinden güvenli hâle geldiği anlamına gelmez. Depoda yayımlanmış bir credential artık ifşa edilmiş kabul edilmelidir; sağlayıcı tarafında iptal veya rotasyon doğrulanana kadar risk sürer.</p>
<p>GitHub’ın tespiti örüntü ve kapsamla sınırlıdır. Yeni dedektörler belirtilen token ailelerini tanımayı hedefler; bütün gizli değerleri, özel biçimleri veya sonradan değiştirilmiş anahtarları kapsadığı sonucu çıkarılmamalı. Yanlış pozitif ve desteklenmeyen değerler de mümkündür. Güvenlik kontrolü, kod incelemesi ve sağlayıcı hesabındaki anahtar envanterinin yerini tutmaz.</p>
<h2 id="plans">Herkes kullanabilir mi?</h2>
<p>GitHub, secret scanning ve push protection özelliklerini herkese açık depolar için ücretsiz sunduğunu belirtiyor. Kurumların sahibi olduğu özel ve dahili depolarda ise secret protection lisansı ve ilgili depo ayarları gerekebilir; plan ve yönetim seçenekleri kuruluşa göre değişir. Kişisel hesabınızda bir ayarın görünmesi, şirket kuruluşunda aynı özelliğin lisanssız açık olduğu anlamına gelmeyebilir.</p>
<p>Push protection yalnızca etkin olduğu ve algılanan sır türünün desteklendiği yerde gönderimi durdurur. GitHub’ın belgelerine göre komut satırı push’larının yanı sıra GitHub arayüzündeki commit ve dosya yüklemelerinde de kontrol bulunur; API ve diğer akışlardaki kapsamı özellik ve depo türüne göre değişebilir. Bu nedenle ekipler önce ilgili depoda Secret scanning ve Push protection durumunu kontrol etmeli.</p>
<h2 id="if-leaked">Bir anahtar depoya girdiyse yapılacaklar</h2>
<ol><li><strong>Anahtarı sağlayıcı panelinden iptal edin veya yenileyin.</strong> Sadece satırı dosyadan silmek, daha önce sızan anahtarın artık kullanılamadığı anlamına gelmez.</li><li><strong>GitHub uyarısında kapsamı inceleyin.</strong> Hangi token türü, hangi dosya ve hangi commit’lerde göründüğünü belirleyin; kullanım loglarını sağlayıcı tarafında kontrol edin.</li><li><strong>Yeni değeri kod deposu dışında saklayın.</strong> CI/CD’nin secret store’u, ortam değişkeni veya onaylı kasa kullanılabilir. Anahtarı örnek dosyaya, issue’ya ve log çıktısına yeniden eklemeyin.</li><li><strong>Git geçmişini ve dağıtımları gözden geçirin.</strong> Eski commit’te kalan değer hâlâ erişilebilir olabilir; geçmiş temizliği gerekse bile rotasyonun yerine geçmez.</li><li><strong>Push protection’ı etkinleştirip yeniden deneyin.</strong> Engelleme ile karşılaşırsanız uyarıdaki konum ve düzeltme adımlarını okuyun. Güvenli olmayan bir anahtarı “yanlış pozitif” diye geçiştirmeyin.</li></ol>
<h2 id="practical">Geliştirici ekipleri için kısa kontrol</h2>
<div class="table-wrap"><table><thead><tr><th>Kontrol</th><th>Nerede bakılır?</th><th>Beklenen sonuç</th></tr></thead><tbody>
<tr><th>Secret scanning</th><td>Depo → Settings → Security and quality</td><td>Desteklenen plan ve depo türünde açık; mevcut uyarılar sorumlu kişiye atanmış</td></tr>
<tr><th>Push protection</th><td>Secret Protection bölümündeki Push protection ayarı</td><td>Etkin; koruma ve bypass izinleri ekibin politikasına göre sınırlandırılmış</td></tr>
<tr><th>Yeni credential</th><td>Sağlayıcı paneli ve CI secret store</td><td>Eski sızıntı iptal edilmiş, yenisi kaynak koduna girmeden kullanılıyor</td></tr>
<tr><th>Olay kaydı</th><td>GitHub alert, sağlayıcı logları ve ekip olay kaydı</td><td>İlk görülme, olası kullanım ve rotasyon zamanı kaydedilmiş</td></tr>
</tbody></table></div>
<p>Yeni dedektörlerin pratik değeri, bazı sağlayıcı anahtarları için algılama boşluğunu kapatması. Yine de esas güvenlik çizgisi aynı: credential’ı depoya koymamak, push protection’ı mümkün olan yerde açmak ve ifşa edilmiş bir değeri derhâl iptal etmek. Changelog’daki destek listesi, her projede otomatik koruma garantisi değil; depo türü, plan ve ayarlar ayrıca kontrol edilmeli.</p>
<section class="quick-answer"><strong>Kısa cevap: GitHub’ın yeni dedektörleri Anthropic, Baseten, LogicMonitor ve Stone Pagamentos’a ait bazı sır türlerini bulabiliyor.</strong><p>Push protection için duyuruda varsayılan engelleme özellikle Anthropic OAuth değerleri ve client secret’lar için belirtiliyor. Baseten anahtarı sızdıysa uyarıyı beklemeden sağlayıcıdan iptal/rotasyon yapın; depodan silmek tek başına yeterli değildir.</p></section>
''',
        "aside": [("Yeni algılayıcılar", "#new-detectors"), ("Baseten anahtarları", "#baseten"), ("Plan ve erişim", "#plans"), ("Sızıntı olduysa", "#if-leaked"), ("Kontrol listesi", "#practical")],
    },
]


def make_head(article: dict, home: str) -> str:
    head = home[:home.index("<main")]
    title = escape(article["title"], quote=True)
    desc = escape(article["description"], quote=True)
    url = f'https://acartechs.com/{article["slug"]}/'
    image_url = f'https://acartechs.com{article["image"]}'
    head = re.sub(r"<title>.*?</title>", f"<title>{title} · Acartechs</title>", head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', head)
    head = re.sub(r'<link rel="canonical"[^>]+>', f'<link rel="canonical" href="{url}">', head)
    head = re.sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="article">', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title} · Acartechs">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', head)
    head = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{image_url}">', head)
    head = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{title} · Acartechs">', head)
    head = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{desc}">', head)
    head = re.sub(r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{image_url}">', head)
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
    head = head.replace(' class="active"', "")
    schema = {
        "@context": "https://schema.org", "@type": "NewsArticle", "headline": article["title"],
        "description": article["description"], "mainEntityOfPage": url, "image": image_url,
        "inLanguage": "tr-TR", "author": {"@type": "Organization", "name": "Acartechs Editör", "url": "https://acartechs.com/yazar/acartechs-editor/"},
        "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"}, "datePublished": DATE_ISO,
    }
    return head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")


def article_body(article: dict) -> str:
    slug, label = article["slug"], article["label"]
    links = "".join(f'<li><a href="{escape(url, quote=True)}" target="_blank" rel="noopener">{escape(name)}</a></li>' for name, url in article["sources"])
    nav = "".join(f'<a class="side-link" href="{anchor}">{escape(name)}</a>' for name, anchor in article["aside"])
    body = article["body"]
    return f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/{article['category']}/">{escape(label)}</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/{article['category']}/">{escape(label)}</a><time datetime="{DATE_ISO}">{DATE_LABEL}</time></div>
<h1>{escape(article['title'])}</h1><p>{escape(article['description'])}</p><div class="meta">{AUTHOR}<span>{article['reading']}</span><span>Haber · {escape(article['kind'])}</span></div></header>
<figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{article['image']}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{article['image']}" width="{article['width']}" height="{article['height']}" fetchpriority="high" alt="{escape(article['image_alt'], quote=True)}"></div><figcaption>{article['caption']}</figcaption></figure>
<div class="article-layout"><div class="article-text">{body}<section class="source-note"><h2>Kaynaklar</h2><ul>{links}</ul></section></div>
<aside><section class="side-panel"><h2>Bu haberde</h2>{nav}</section><section class="side-panel"><h2>{escape(label)}</h2><a class="side-link" href="/{article['category']}/">{escape(label)} haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''


def card(article: dict, *, slide: bool = False, lead: bool = False) -> str:
    tag = "article"
    cls = "front-slide front-slide-lead" if lead else ("front-slide" if slide else "card")
    title_tag = "h2" if slide else "h3"
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ""
    image_loading = 'loading="eager" fetchpriority="high"' if lead else 'loading="lazy"'
    return f'''<{tag} class="{cls}"{role} data-post data-category="{article['category']}"><a class="photo" href="/{article['slug']}/" aria-hidden="true" tabindex="-1"><img src="{article['image']}" alt="" width="800" height="500" {image_loading}></a><div><div class="meta"><a class="category" href="/{article['category']}/">{escape(article['label'])}</a><time datetime="{DATE_ISO}">{DATE_LABEL}</time></div><{title_tag}><a href="/{article['slug']}/">{escape(article['title'])}</a></{title_tag}><p>{escape(article['description'])}</p></div></{tag}>'''


def insert_into_feed(path: Path, article: dict) -> None:
    html = path.read_text("utf-8")
    if f'href="/{article["slug"]}/"' not in html:
        html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(article), html, count=1)
        if count != 1:
            raise RuntimeError(f"Could not find a feed in {path}")
        path.write_text(html, "utf-8")


home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")

# The preceding article's authored timestamp was later than its actual publish
# commit. Align its visible and structured timestamps to that commit before
# sorting today's new stories into the live feed.
previous_slug = "openai-chatgpt-codex-ses-uretimi-sinirlar"
previous_page = PUBLIC / previous_slug / "index.html"
if previous_page.exists():
    previous_html = previous_page.read_text("utf-8").replace("2026-12-27T21:00:00+03:00", "2026-12-27T19:11:23+03:00")
    previous_page.write_text(previous_html, "utf-8")
home = home.replace("2026-12-27T21:00:00+03:00", "2026-12-27T19:11:23+03:00")
home_path.write_text(home, "utf-8")

for article in ARTICLES:
    folder = PUBLIC / article["slug"]
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(make_head(article, home) + article_body(article) + home[home.index("<footer"):], "utf-8")
    for listing in (PUBLIC / "haberler" / "index.html", PUBLIC / article["category"] / "index.html", home_path):
        insert_into_feed(listing, article)

# Keep six existing slide slots so the carousel controls remain in sync. The newest
# underlying development gets the lead; prior stories stay in the other feeds.
home = home_path.read_text("utf-8")
track_start = home.index('<div class="front-carousel-track"')
matches = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track_start:], re.S))
if len(matches) < 2:
    raise RuntimeError("Expected at least two homepage carousel slides")
featured = [ARTICLES[1], ARTICLES[0]]
for article, match in reversed(list(zip(featured, matches[:2]))):
    start, end = track_start + match.start(), track_start + match.end()
    home = home[:start] + card(article, slide=True, lead=(article is ARTICLES[0])) + home[end:]

# Refresh the ticker's first two entries without adding duplicate anchors.
for article in ARTICLES:
    url = f'/{article["slug"]}/'
    if f'href="{url}"' in home.split('data-news-ticker', 1)[1].split('</div>', 1)[0]:
        continue
    ticker_start = home.index('<div class="pulse-links" data-news-ticker')
    ticker_end = home.index("</div>", ticker_start)
    tag = f'<a href="{url}">{escape(article["title"])}</a>'
    home = home[:ticker_start] + home[ticker_start:home.index(">", ticker_start) + 1] + tag + home[home.index(">", ticker_start) + 1:]
ticker_start = home.index('<div class="pulse-links" data-news-ticker')
ticker_end = home.index("</div>", ticker_start) + len("</div>")
ticker = re.sub(r' class="is-active"', "", home[ticker_start:ticker_end])
first_link = f'<a href="/{ARTICLES[1]["slug"]}/">'
ticker = ticker.replace(first_link, first_link[:-1] + ' class="is-active">', 1)
home = home[:ticker_start] + ticker + home[ticker_end:]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
sitemap = sitemap_path.read_text("utf-8")
for article in ARTICLES:
    url = f'https://acartechs.com/{article["slug"]}/'
    if url not in sitemap:
        sitemap = sitemap.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(sitemap, "utf-8")

print("Published pages and inserted homepage, archive, category, and sitemap entries:")
for article in ARTICLES:
    print(f"https://acartechs.com/{article['slug']}/")
