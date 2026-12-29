"""Publish a sourced report on China's new legged-robot export controls."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re
import requests

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2026-12-29T20:00:00+03:00"
DAY = "29 Aralık 2026"
SLUG = "cin-ayakli-robot-ihracat-kontrolleri-yururluge-girdi"
OLD_SLUG = "google-deepmind-ai-ajanlari-eylem-oncesi-guvenlik-denetimi"
IMAGE = "/assets/magazine/svan-m2-quadruped-robot.jpg"
IMAGE_URL = "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b9/Svan_M2-_A_quadruped_robot.jpg/1280px-Svan_M2-_A_quadruped_robot.jpg"
SOURCE = "https://english.mofcom.gov.cn/News/SpokesmansRemarks/art/2026/art_dc714f8200024c61be27b414570631f4.html"
NOTICE = "https://www.mofcom.gov.cn/cms_files/filemanager/policySummary/viewcore_3dac0e436e0540468103d3b43ce2c6c6.html"
SECONDARY = "https://www.tid.gov.hk/en/tradecircular/2026/ci10522026.html?categoryId=27"
PHOTO_PAGE = "https://commons.wikimedia.org/wiki/File:Svan_M2-_A_quadruped_robot.jpg"
LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"
TITLE = "Çin’in ayaklı robot ihracat kontrolleri yürürlüğe girdi: kapsamı ne?"
DESCRIPTION = "Çin, belirli yüksek performanslı ayaklı robotları, eklemleri, yazılım ve teknolojileri ihracat lisansı kapsamına aldı. Düzenleme tüm robotları yasaklamıyor."
ALT = "Svan M2 adlı dört ayaklı robotun fotoğrafı; Çin’in ihracat kontrolü haberinde konuyu görselleştirmek için kullanılmıştır"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'
BODY = '''
<p><strong>Çin’in belirli ayaklı robotlar ve bunlarla bağlantılı bazı parçalar, yazılım ve teknolojiler için açıkladığı ihracat kontrolleri 29 Aralık’ta yürürlüğe girdi. 30 Kasım tarihli 2026/63 sayılı duyuru, ölçütleri karşılayan ürünlerin ihracatında lisans şartı getiriyor. Bu, bütün robotların ihracatının durduğu anlamına gelmiyor: kurallar belirli teknik eşikleri ve özellikle bu robotlar için tasarlanmış bazı bileşenleri kapsıyor.</strong></p>
<p>Düzenlemenin haber değeri, kontrol listesinin yalnızca robotun kendisine bakmaması. Çin Ticaret Bakanlığı ve Gümrük Genel İdaresi’nin duyurusunda, belirli entegre eklemler, robotlara özel yazılım ve bazı teknik bilgi alanları da yer alıyor. Bakanlığın açıklamasına göre amaç, çift kullanımlı ürünlerde ulusal güvenlik ve yayılmanın önlenmesi yükümlülükleri; Pekin aynı açıklamada kurallara uyan lisans başvurularını inceleyip onaylayacağını da söylüyor.</p>
<h2 id="scope">Hangi robotlar kapsama girebilir?</h2>
<p>Duyuru, “ayaklı robot” başlığı altında ayakla hareket eden robotları ve tekerlek-ayak yapısına sahip sistemleri ayrı ölçütlerle ele alıyor. Belirtilen gruplarda aşağıdaki özelliklerden herhangi birini karşılamak kontrol kapsamına girebilir. Örneğin ayaklı robotlarda azami hız eşiği saatte 20 kilometre; tekerlekli-ayaklı türlerde 25 kilometre. Ağırlık, çalışma sıcaklığı, haberleşme, menzil ve engel aşma kabiliyeti de listede.</p>
<div class="table-scroll"><table><thead><tr><th>Ölçüt</th><th>Ayaklı robot</th><th>Tekerlekli-ayaklı robot</th></tr></thead><tbody><tr><td>Ağırlık</td><td>Bataryayla en az 80 kg veya bataryasız en az 65 kg</td><td>Aynı eşikler</td></tr><tr><td>Hız / menzil</td><td>En az 20 km/sa veya en az 15 km</td><td>En az 25 km/sa veya en az 25 km</td></tr><tr><td>Engel aşma</td><td>En az 60 cm sıçrama veya 30 cm tırmanma</td><td>En az 100 cm sıçrama veya 80 cm tırmanma</td></tr><tr><td>Diğer özellikler</td><td colspan="2">55°C ve üzeri ya da −30°C ve altında çalışabilme; radyo veya uydu haberleşmesi</td></tr></tbody></table></div>
<p>Bu değerler ürün sınıflandırması için mevzuatta verilen eşiklerdir; sıradan bir robotun bu özelliklerden birine yaklaşması tek başına tüm ihracatın yasaklandığını göstermez. Duyuru ayrıca ilgili robota dönüştürülebilen veya kontrollü sistemden ayrılabilen modüler ürünleri de kapsama alıyor. Kontrollü sisteme dönüştürülemeyen tek veya iki ayaklı robotlar için ise açık bir istisna bulunuyor.</p>
<h2 id="parts">Kontrol yalnızca gövdeyle sınırlı değil</h2>
<p>Belirli robotlar için özel tasarlanmış entegre tahrik eklemleri de listede. Bunların hem 200 Nm’den yüksek azami torka hem de kilogram başına 100 Nm’den yüksek tork yoğunluğuna sahip olması gerekiyor. İki şart birlikte aranıyor. Bu modüller motor, redüktör, enkoder ve sürücüyü tek işlevsel birimde bir araya getirebiliyor; ancak kapsam, duyuruda tarif edilen kontrollü robotlara özel tasarımla bağlantılı.</p>
<p>Yazılım başlığında, her türlü genel robot yazılımı değil, tüm tip ayaklı robotlar için özel olarak tasarlanan belirli yazılım sınıfları sayılıyor: robot işletim sistemleri, sanal simülasyon sistemleri, bulut-kenar-cihaz işbirliği platformları ve veri toplama/model eğitimi sistemleri. Teknik bilgi bölümü de robot kolu, hassas el, çoklu algılayıcı birleştirme, konumlama ve çok robotlu eşgüdüm gibi alanlara uzanıyor. Temel araştırma amacı taşıyan hareket ve iş kontrol teknolojisi için istisna belirtilmiş.</p>
<h2 id="license">“Kontrol” ne demek, ne demek değil?</h2>
<p>İhracat kontrolü, doğrudan ve otomatik bir dış satım yasağıyla aynı şey değil. Kapsama giren ürünler için ihracatçının yetkili Çin makamından izin alması gerekiyor; başvuru ve gümrük beyanı kuralları uygulanıyor. Bakanlığın 30 Kasım’da yayımladığı açıklama, uygun başvuruların onaylanabileceğini belirtiyor. Dolayısıyla “Çin tüm robot satışlarını durdurdu” veya “robot teknolojisi tamamen yasaklandı” gibi başlıklar duyurunun söylediğini aşar.</p>
<p>Uygulamanın şirketler üzerindeki etkisi ürün sınıflandırmasına bağlı olacak. İhracatçılar robotun performansını ve modülerliğini, parçaların tasarım amacını, yazılımın kullanım alanını ve teknik aktarımın kapsamını belgelemek zorunda kalabilir. Sınırdaki değerlerde doğru teknik beyanın önemi artıyor; mevzuat, gümrük makamları açıklama isterse inceleme sırasında ürünün serbest bırakılmayabileceğini söylüyor.</p>
<h2 id="why">Robotik ve tedarik zinciri açısından neden önemli?</h2>
<p>Ayaklı robotlar fabrikalarda, depolarda ve tehlikeli alan denetimlerinde kullanılabiliyor. Aynı donanımın keşif veya başka güvenlik amaçlarıyla kullanılabilmesi, ülkelerin “çift kullanımlı” ürün sınıflandırmalarının gerekçelerinden biri. Çin Ticaret Bakanlığı da açıklamasında bu olasılığı öne çıkarıyor; bu, hükümetin gerekçesidir ve tek başına her ürünün askerî amaçla kullanılacağı anlamına gelmez.</p>
<p>Kontrol listesine yazılım ve teknik bilgi eklenmesi, şirketlerin yalnızca fiziksel makine sevkiyatını değil, özel simülasyon, veri toplama ve eğitim sistemleri gibi ihracat kalemlerini de değerlendirmesini gerektirebilir. Ancak uygulama ayrıntıları somut ürün ve işlem bazında ele alınmalı. Bu haber genel kapsamı açıklıyor; ihracat lisansı veya mevzuat uyumu için hukuki danışmanlık yerine geçmiyor.</p>
<h2 id="bottom-line">Kısa cevap</h2>
<p>Çin’in düzenlemesi belirli performans eşiklerini karşılayan ayaklı robotları ve bunlara özel bazı parçaları, yazılım ve teknolojileri ihracat iznine bağlıyor. Tüm robotları kapsayan bir yasak değil. Ürünün hangi kategoriye girdiği, duyurudaki teknik tanımlara ve somut ihracat işlemine göre değerlendirilmelidir.</p>
'''

def make_page(home: str) -> str:
    title, desc = escape(TITLE, quote=True), escape(DESCRIPTION, quote=True)
    url, image_url = f"https://acartechs.com/{SLUG}/", f"https://acartechs.com{IMAGE}"
    head = home[:home.index("<main")]
    pairs = [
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
    ]
    for pattern, value in pairs:
        head = re.sub(pattern, value, head, count=1, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', '', head, flags=re.S)
    schema = {"@context":"https://schema.org","@type":"NewsArticle","headline":TITLE,"description":DESCRIPTION,"mainEntityOfPage":url,"image":image_url,"inLanguage":"tr-TR","author":{"@type":"Organization","name":"Acartechs Editör","url":"https://acartechs.com/yazar/acartechs-editor/"},"publisher":{"@type":"Organization","name":"Acartechs","url":"https://acartechs.com"},"datePublished":STAMP}
    head = head.replace('</head>', '<script type="application/ld+json" data-magazine-schema>'+json.dumps(schema,ensure_ascii=False)+'</script></head>')
    toc = ''.join(f'<a class="side-link" href="#{a}">{t}</a>' for a,t in [("scope","Hangi robotlar kapsama giriyor?"),("parts","Parçalar ve yazılım"),("license","İhracat kontrolü ne demek?"),("why","Tedarik zinciri etkisi")])
    sources = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for u,n in [(SOURCE,"Çin Ticaret Bakanlığı — açıklama"),(NOTICE,"Çin Ticaret Bakanlığı / Gümrük Genel İdaresi — 2026/63 sayılı duyuru"),(SECONDARY,"Hong Kong Trade and Industry Department — duyuru özeti")])
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/teknoloji/">Teknoloji</a></nav><article><header class="article-intro"><div class="meta"><a class="category" href="/teknoloji/">Teknoloji</a><time datetime="{STAMP}">{DAY}</time></div><h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta">{AUTHOR}<span>7 dk okuma</span><span>Haber · Teknoloji</span></div></header><figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{IMAGE}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{IMAGE}" width="1280" height="719" fetchpriority="high" alt="{escape(ALT,quote=True)}"></div><figcaption>Svan M2 dört ayaklı robotu; haber konusu olan Çin düzenlemesiyle bağlantılı bir ürün değildir. Fotoğraf: <a href="{PHOTO_PAGE}" target="_blank" rel="noopener">Manu amritanshu / Wikimedia Commons</a>, <a href="{LICENSE}" target="_blank" rel="noopener">CC BY-SA 4.0</a>.</figcaption></figure><div class="article-layout"><div class="article-text">{BODY}<section class="source-note"><h2>Kaynaklar</h2><ul>{sources}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{toc}</section><section class="side-panel"><h2>Teknoloji</h2><a class="side-link" href="/teknoloji/">Teknoloji haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    return head + body + home[home.index('<footer'):]

def card(slide=False, lead=False):
    cls = 'front-slide front-slide-lead' if slide and lead else ('front-slide' if slide else 'card')
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ''
    tag = 'h2' if slide else 'h3'
    loading = 'loading="eager" fetchpriority="high"' if lead else 'loading="lazy"'
    return f'''<article class="{cls}"{role} data-post data-category="teknoloji"><a class="photo" href="/{SLUG}/" aria-hidden="true" tabindex="-1"><img src="{IMAGE}" alt="" width="800" height="450" {loading}></a><div><div class="meta"><a class="category" href="/teknoloji/">Teknoloji</a><time datetime="{STAMP}">{DAY}</time></div><{tag}><a href="/{SLUG}/">{escape(TITLE)}</a></{tag}><p>{escape(DESCRIPTION)}</p></div></article>'''

asset = PUBLIC / IMAGE.lstrip('/')
asset.parent.mkdir(parents=True, exist_ok=True)
if not asset.exists():
    r = requests.get(IMAGE_URL, headers={'User-Agent':'Acartechs/1.0 (https://acartechs.com; newsroom)'}, timeout=30); r.raise_for_status()
    if not r.headers.get('content-type','').lower().startswith('image/'):
        raise RuntimeError('Wikimedia URL did not return an image')
    asset.write_bytes(r.content)

# Remove the just-added DeepMind duplicate; that announcement already has a Dec. 25 article.
for rel in ('index.html','haberler/index.html','yapay-zeka/index.html'):
    p = PUBLIC / rel
    if p.exists():
        html = p.read_text('utf-8')
        html = re.sub(r'<article\b(?:(?!</article>).)*href="/'+OLD_SLUG+r'/"(?:(?!</article>).)*</article>', '', html, flags=re.S)
        html = re.sub(r'<a\b[^>]*href="/'+OLD_SLUG+r'/"[^>]*>.*?</a>', '', html, flags=re.S)
        p.write_text(html, 'utf-8')

home_path = PUBLIC / 'index.html'
home = home_path.read_text('utf-8')
(PUBLIC / SLUG).mkdir(parents=True, exist_ok=True)
(PUBLIC / SLUG / 'index.html').write_text(make_page(home), 'utf-8')
for rel in ('index.html','haberler/index.html','teknoloji/index.html'):
    p = PUBLIC / rel
    html = p.read_text('utf-8').replace(card(), '')
    if f'href="/{SLUG}/"' not in html:
        html, n = re.subn(r'(<div class="feed">)', lambda m:m.group(1)+card(), html, count=1)
        if n != 1: raise RuntimeError(f'No feed insertion point in {rel}')
    p.write_text(html, 'utf-8')
home = home_path.read_text('utf-8')
track = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track:], re.S))
if slides:
    f = slides[0]
    home = home[:track+f.start()] + card(slide=True, lead=True) + home[track+f.end():]
ticker = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker and f'href="/{SLUG}/"' not in ticker.group(2):
    home = home[:ticker.start(2)] + f'<a href="/{SLUG}/" class="is-active">{escape(TITLE)}</a>' + ticker.group(2) + home[ticker.end(2):]
home_path.write_text(home, 'utf-8')

sitemap = PUBLIC / 'wp-sitemap.xml'
xml = sitemap.read_text('utf-8')
xml = re.sub(r'<url>[^<]*<loc>https://acartechs\.com/'+OLD_SLUG+r'/</loc>.*?</url>\s*', '', xml, flags=re.S)
url = f'https://acartechs.com/{SLUG}/'
if url not in xml: xml = xml.replace('</urlset>', f'  <url><loc>{url}</loc></url>\n</urlset>')
sitemap.write_text(xml, 'utf-8')
print(f'Published {url}; withdrew the duplicate DeepMind post; image attribution kept.')


