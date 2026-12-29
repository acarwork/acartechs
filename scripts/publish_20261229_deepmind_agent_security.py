"""Publish a sourced Acartechs report on Google DeepMind's agent security layer."""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import re
import requests

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
STAMP = "2026-12-29T19:15:00+03:00"
DAY = "29 Aralık 2026"
SLUG = "google-deepmind-ai-ajanlari-eylem-oncesi-guvenlik-denetimi"
IMAGE = "/assets/magazine/deepmind-agent-security-layers.jpg"
IMAGE_URL = "https://lh3.googleusercontent.com/P2_xao8dkXp8ndiYyiRwOrFnrklJHJLzP2rPOEHLjAA675HNP0Hse6j0R1uFhsSvhWNkbAzqVAs31PzNiVPWYsRsQ8eXe1dKKliEj-_v91CitZA9ZQ=w1440"
SOURCE = "https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/"
PAPER = "https://deepmind.google/documents/63/SecurityOversightAgent.pdf"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

TITLE = "Google DeepMind, AI ajanlarının eylemlerini çalıştırmadan önce denetliyor"
DESCRIPTION = "Yeni güvenlik katmanı komutları, bağlantıları ve dosya işlemlerini yürütmeden önce kurallarla ve sınırlı AI kontrolleriyle inceliyor. Google’ın test sonuçları neyi gösteriyor, neyi göstermiyor?"
ALT = "Google DeepMind’in yapay zekâ ajanları için anlattığı çok katmanlı güvenlik mimarisini gösteren resmî şema"
BODY = '''
<p><strong>Google DeepMind, kod yazabilen yapay zekâ ajanlarının komut çalıştırma, web bağlantısı açma ve dosyalara erişme gibi gerçek işlemlerini gerçekleşmeden önce kontrol eden bir güvenlik katmanını anlattı. Sistem sabit güvenlik kurallarını, Google’ın güvenlik araçlarını ve yalnızca gerektiğinde çağrılan AI değerlendirmelerini bir araya getiriyor. Şirket, korumayı önce Antigravity Auto modu ve Gemini uygulamasındaki kod çalıştırma akışlarında kademeli olarak sunmaya başladığını belirtiyor.</strong></p>
<p>Bu ayrım önemli: klasik sohbet botu çoğunlukla metin üretirken, bir yazılım ajanı terminal komutu çalıştırabilir, depodaki dosyaları değiştirebilir veya dışarıdaki bir adrese veri gönderebilir. DeepMind’in örneğinde risk, yalnızca kullanıcının isteminde değil; ajanın okuduğu bir web sayfasına, belgeye ya da kod deposuna saklanmış talimatların modeli yetkisini kötüye kullanmaya yöneltmesinde. Buna dolaylı istem enjeksiyonu deniyor.</p>
<h2 id="why">Denetim neden yanıtın sonunda değil, eylemden önce?</h2>
<p>Bir ajanın ürettiği metni kontrol etmek, o metnin arka planda yaptığı her işlemi denetlemekle aynı şey değil. DeepMind’in yaklaşımı, modelin planını veya cevabını incelemek yerine aracın gerçekten yapmaya hazırlandığı çağrıyı yürütme sınırında kontrol ediyor. Örneğin dış bir sayfadan alınan komutun çalıştırılması ya da proje dosyalarının silinmesi gibi işlem, gerçekleşmeden önce risk değerlendirmesine giriyor.</p>
<p>Google’ın verdiği bir örnekte, rutin işler sessizce devam ederken tehlikeli görülen işlemlerin engellenmesi; tanımsız bir siteye veri gönderme veya kaydedilmemiş işi silme gibi yüksek riskli adımların ise onay istemesi ya da durması hedefleniyor. Bunlar şirketin tasarladığı davranışlar. Her ürünün her durumunda aynı sonucun oluştuğuna dair bağımsız bir garanti olarak okunmamalı.</p>
<h2 id="layers">Tek bir modele bırakılmayan hibrit kontrol</h2>
<p>Sistem, bütün güvenlik kararlarını tek bir yapay zekâ hakemine bırakmıyor. DeepMind’e göre açık biçimde tanımlanabilen riskleri kod tabanlı kurallar değerlendiriyor. URL, paket ve yerel dosyalar gibi çevre unsurları için Google’ın güvenlik araçlarından yararlanılabiliyor. Yalnızca kuralların tek başına karar veremediği belirsiz durumlarda daha hedefli AI değerlendirmesine başvuruluyor.</p>
<p>Teknik rapor ayrıca bir oturum içindeki dosya ve veri akışının izlenmesini anlatıyor. Bir dosyada okunan hassas bilginin daha sonra hangi işleme taşındığını takip etmek, tek tek bakıldığında masum görünen adımların birleşerek veri sızdırma riskine dönüşmesini fark etmeye yardımcı olabilir. Son karar izin verme, kullanıcıdan onay isteme veya işlemi reddetme biçiminde verilebiliyor.</p>
<p>Bu mimari, “ajana dikkatli olmasını söylemek”ten farklı. Önce eylem ve bağlam belirleniyor; belirli kurallar doğrudan kodla uygulanıyor; ancak gerektiğinde model semantik bir soruya yardımcı oluyor. DeepMind’in tasarımı, daha sınırlı ve izlenebilir kontrolleri geniş bir güvenlik katmanının içine koyma denemesi.</p>
<h2 id="results">Test sonuçları nasıl okunmalı?</h2>
<p>Google DeepMind’in 21 Aralık tarihli açıklaması birden fazla deney grubunu ayrı ayrı raporluyor. Şirket, Gray Swan değerlendirmesinde Gemini 3.8 Flash kullanan ajan üzerinde, yeni gözetim katmanının mevcut güvenlik önlemlerine kıyasla başarılı istem enjeksiyonlarını yaklaşık üçte bire indirdiğini söylüyor. Bu sayı belirli bir üçüncü taraf testinin ve belirli bir ajan kurulumunun sonucu; her gerçek dünya saldırısına, modele veya ürüne taşınabilecek evrensel bir başarı oranı değil.</p>
<p>DeepMind ayrıca kendi uyarlanabilir kırmızı takım denemelerinde başarılı saldırıların yarıya indiğini ve Google’ın canlı iç geliştirici akışlarında işlemlerin yaklaşık yüzde 99’unun kesintisiz geçtiğini aktarıyor. Teknik rapor, deneyleri ve ölçüm koşullarını daha ayrıntılı açıklıyor. Bu veriler şirketin erken değerlendirmesi; ürünün tamamını bağımsız olarak test ettiğimiz anlamına gelmiyor.</p>
<p>Rapor, güvenlik ile kullanım akıcılığı arasındaki dengeyi de gündeme getiriyor. Çok sık yanlış alarm vermek geliştiricinin işini bölebilir; fazla az müdahale ise riskli işlemleri kaçırabilir. Açıklanan “kesintisiz geçen işlem” oranı tek başına yanlış alarm maliyetini, gecikmeyi veya kaçırılan her saldırı türünü anlatmıyor. Bu nedenle haber, sistemi “ajanlar artık güvenli” diye özetleyemez.</p>
<h2 id="rollout">Şimdilik hangi akışlarda kullanılıyor?</h2>
<p>DeepMind, ilk dış dağıtımın Google Antigravity Auto modunda komut çalıştırma ve web bağlantısı erişimi gibi temel eylemlerle başladığını; Gemini uygulamasındaki kod çalıştırma için de korumanın kullanıma alındığını söylüyor. Buna rağmen tüm Gemini özelliklerinin, tüm kullanıcıların veya bütün Google ürünlerinin aynı anda kapsamda olduğu sonucu çıkmıyor. Şirket dağıtımın seçili ürünlerde kademeli ilerlediğini belirtiyor.</p>
<p>Bağımsız yazılım geliştiricileri için pratik ders, araca verilen yetkilerin hâlâ önemli olması. Ajanın erişebildiği dosyaları, terminal izinlerini, dış ağ bağlantısını ve yedekleme alışkanlığını kontrol etmek; yüksek etkili işlemlerde insan onayı ve geri alma olanağını korumak gerekir. Yeni bir denetleyici katman, en az yetki ve güvenli çalışma alanı gibi temel önlemlerin yerine geçmez.</p>
<h2 id="limits">Google da tek bir önlemin yeterli olmadığını belirtiyor</h2>
<p>DeepMind, hiçbir tekil korumanın bütün saldırıları durdurmadığını ve bu alanın araştırılmaya devam ettiğini açıkça söylüyor. Güvenlik gözetimi mevcut model ve sistem korumalarının yanına eklenen bir katman. Bu yüzden en doğru okuma, “istem enjeksiyonu çözüldü” değil; özerk yazılım ajanlarının yan etkili araç çağrılarını daha erken ve bağlamlı biçimde denetlemeye yönelik bir yaklaşımın ürünlere kademeli taşınması.</p>
<section class="quick-answer"><strong>Kısa cevap: DeepMind’in sistemi, kod ajanlarının araç çağrılarını çalıştırılmadan önce hibrit kontrollerden geçiriyor.</strong><p>Şirketin yayımladığı test sonuçları belirli deneylere ait; tüm saldırıların engellendiğini göstermiyor. İlk dağıtım Antigravity Auto ve Gemini kod çalıştırma akışlarında kademeli ilerliyor.</p></section>
'''


def make_page(home: str) -> str:
    title, desc = escape(TITLE, quote=True), escape(DESCRIPTION, quote=True)
    url, image_url = f"https://acartechs.com/{SLUG}/", f"https://acartechs.com{IMAGE}"
    head = home[:home.index("<main")]
    replacements = [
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
    for pattern, replacement in replacements:
        head = re.sub(pattern, replacement, head, count=1, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
    schema = {"@context":"https://schema.org","@type":"Article","headline":TITLE,"description":DESCRIPTION,"mainEntityOfPage":url,"image":image_url,"inLanguage":"tr-TR","author":{"@type":"Organization","name":"Acartechs Editör","url":"https://acartechs.com/yazar/acartechs-editor/"},"publisher":{"@type":"Organization","name":"Acartechs","url":"https://acartechs.com"},"datePublished":STAMP}
    head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>'+json.dumps(schema, ensure_ascii=False)+"</script></head>")
    links = ''.join(f'<a class="side-link" href="#{anchor}">{label}</a>' for anchor,label in [("why","Eylem öncesi denetim"),("layers","Hibrit kontrol"),("results","Test sonuçları"),("limits","Sınırlar")])
    source_html = f'<li><a href="{SOURCE}" target="_blank" rel="noopener">Google DeepMind — Bringing real-time security oversight to AI agents</a></li><li><a href="{PAPER}" target="_blank" rel="noopener">Google DeepMind — Teknik rapor</a></li>'
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yapay-zeka/">Yapay Zekâ</a></nav><article><header class="article-intro"><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="{STAMP}">{DAY}</time></div><h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta">{AUTHOR}<span>6 dk okuma</span><span>Haber · Yapay Zekâ</span></div></header><figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{IMAGE}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{IMAGE}" width="1440" height="810" fetchpriority="high" alt="{escape(ALT,quote=True)}"></div><figcaption>Kaynak: <a href="{SOURCE}" target="_blank" rel="noopener">Google DeepMind</a>.</figcaption></figure><div class="article-layout"><div class="article-text">{BODY}<section class="source-note"><h2>Kaynaklar</h2><ul>{source_html}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{links}</section><section class="side-panel"><h2>Yapay Zekâ</h2><a class="side-link" href="/yapay-zeka/">Yapay Zekâ haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    return head + body + home[home.index("<footer"):]


def card(*, slide: bool = False, lead: bool = False) -> str:
    cls = "front-slide front-slide-lead" if slide and lead else ("front-slide" if slide else "card")
    role = ' role="group" data-carousel-slide aria-roledescription="slide"' if slide else ""
    heading = "h2" if slide else "h3"
    loading = 'loading="eager" fetchpriority="high"' if lead else 'loading="lazy"'
    return f'''<article class="{cls}"{role} data-post data-category="yapay-zeka"><a class="photo" href="/{SLUG}/" aria-hidden="true" tabindex="-1"><img src="{IMAGE}" alt="" width="800" height="450" {loading}></a><div><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="{STAMP}">{DAY}</time></div><{heading}><a href="/{SLUG}/">{escape(TITLE)}</a></{heading}><p>{escape(DESCRIPTION)}</p></div></article>'''


image_path = PUBLIC / IMAGE.lstrip("/")
image_path.parent.mkdir(parents=True, exist_ok=True)
if not image_path.exists():
    response = requests.get(IMAGE_URL, timeout=30)
    response.raise_for_status()
    if not response.headers.get("content-type", "").lower().startswith("image/"):
        raise RuntimeError("Google DeepMind image URL did not return an image")
    image_path.write_bytes(response.content)

home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
(PUBLIC / SLUG).mkdir(parents=True, exist_ok=True)
(PUBLIC / SLUG / "index.html").write_text(make_page(home), "utf-8")
for rel in ("index.html", "haberler/index.html", "yapay-zeka/index.html"):
    path = PUBLIC / rel
    html = path.read_text("utf-8").replace(card(), "")
    if f'href="/{SLUG}/"' not in html:
        html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1)+card(), html, count=1)
        if count != 1:
            raise RuntimeError(f"No feed insertion point in {rel}")
    path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track:], re.S))
if slides:
    first = slides[0]
    home = home[:track+first.start()] + card(slide=True, lead=True) + home[track+first.end():]
ticker = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker and f'href="/{SLUG}/"' not in ticker.group(2):
    links = re.sub(r' class="is-active"', "", ticker.group(2))
    home = home[:ticker.start(2)] + f'<a href="/{SLUG}/" class="is-active">{escape(TITLE)}</a>' + links + home[ticker.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
xml = sitemap_path.read_text("utf-8")
url = f"https://acartechs.com/{SLUG}/"
if url not in xml:
    xml = xml.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(xml, "utf-8")
print(f"Published {url} with an official Google DeepMind infographic.")
