"""Publish Acartechs' first-hand image delivery case study."""
from html import escape
from pathlib import Path
import json
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "haber-kapagi-gorunmuyor-acartechs-bilge-gorselini-nasil-duzelttik"
TITLE = "Haber kapağı neden görünmez? Acartechs’te BİLGE görselini nasıl düzelttik"
DESCRIPTION = (
    "BİLGE modelleri haberinin kapağı boş görününce dış görsel adresini, yerel dosyayı "
    "ve ana sayfa bağlantılarını kontrol ettik. Sorunu nasıl ayırdığımızı anlatıyoruz."
)
IMAGE = "/assets/magazine/tubitak-bilge-2026.jpg"
AUTHOR_URL = "https://acartechs.com/yazar/acartechs-editor/"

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

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yazilim/">Yazılım</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/yazilim/">Yazılım</a><time datetime="2026-12-22">22 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>5 dk okuma</span><span>Uygulama notu</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1200" height="630" fetchpriority="high" alt="TÜBİTAK BİLGEM’in BİLGE Türkçe yapay zekâ modelleri için yayımladığı tanıtım görseli"><figcaption>BİLGE modelleri haberinde kullanılan TÜBİTAK tanıtım görseli. Kaynak bağlantısı haberde yer alıyor.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Bir Acartechs haberinde başlık ve metin açılıyordu, ancak kapak alanı boş kalıyordu. Kaynaktaki görseli sayfada tekrar tekrar yerleştirmek yerine, önce arızanın nerede olduğunu ayırdık; ardından görselin doğrulanmış kopyasını sitede barındırıp haber ve liste kartlarını aynı dosyaya bağladık.</strong></p>
<p>Bu vaka TÜBİTAK BİLGEM’in BİLGE modelleriyle ilgili haberdi. Sorun, yazının içeriğinin yüklenmemesi değildi: başlık, tarih ve metin görünürken resim alanında tarayıcının kırık görsel simgesi çıkıyordu. Böyle bir durumda “sayfanın resmi bozuk” demek, kaynağı bulmaya yetmez. HTML sayfası, görsel URL’si ve görseli kullanan kartlar ayrı ayrı kontrol edilmelidir.</p>
<h2 id="separate-the-request">Önce HTML ile görsel isteğini ayırdık</h2>
<p>Haber sayfasını açıp görselin doğrudan adresini ayrı sekmede kontrol ettik. Bu iki kontrol farklı sorulara cevap veriyor: sayfa isteği makalenin kendisini; görsel isteği ise resim dosyasını getiriyor. Sayfa açılıyor ama resim isteği başarısız oluyorsa, sorunu başlık veya makale metninde aramak doğru başlangıç değil.</p>
<p>Geliştirici araçlarının Network bölümünde görsel isteğinin adresi, HTTP yanıtı ve dönen dosya türü incelenebilir. Adresin eski bir dosyaya, taşınmış bir yola veya yönlendirme zincirine gidip gitmediğini de kontrol etmek gerekir. Bu vakada ilk tarayıcı görünümünde görsel alanı boştu; tek başına bu görüntü, dış kaynağın neden başarısız olduğunu kanıtlamıyordu. Bu nedenle kaynağı suçlamak yerine dosyayı ve sayfada kullanılan yolu ayrı doğruladık.</p>
<h2 id="same-origin-copy">Doğru görseli yerel bir dosyaya aldık</h2>
<p>Haberde kullanılacak görsel TÜBİTAK’ın BİLGE modelleri duyurusundaki tanıtım görseliydi. Kaynak sayfayı ve haberin konu eşleşmesini koruduk. Görselin sitede gösterilecek kopyasını <code>/assets/magazine/tubitak-bilge-2026.jpg</code> altında barındırdık ve yayın dosyasındaki görsel yolunu bu adrese çevirdik.</p>
<p>Yerel dosyaya geçmek her bozuk resmin otomatik çözümü değildir; kullanım hakkı ve kaynak önce kontrol edilmelidir. Ancak yayıncının kullanmaya yetkili olduğu, içerikle doğrudan ilgili ve sabit dosya olarak saklanabilecek bir görsel varsa, kendi alan adından sunmak dış sunucuya bağımlılığı azaltır. Dosya adresi her yerde aynı olursa kart ve makale farklı sürümlere ayrılmaz.</p>
<h2 id="check-all-placements">Sadece makaleyi değil, kartları da kontrol ettik</h2>
<p>Bir haber kapağı ana sayfa manşetinde, kategori listesinde ve haber arşivinde tekrar kullanılır. Bu alanlardan biri eski dış bağlantıyı tutarsa, makale düzelmiş görünürken ana sayfada boş resim kalabilir. Bu nedenle dosya yolunu makale, ana sayfa ve liste verisiyle karşılaştırdık. Son adımda dosyanın canlı adresinden başarılı HTTP yanıtı aldığını doğruladık.</p>
<p>Görselin dosya olarak açılması da tek başına iyi sunum garantisi vermez. HTML’de <code>width</code> ve <code>height</code> değerleri ayrılan alanla uyumlu olmalı; CSS görseli esnetmemeli, oranı korumalıdır. Alternatif metin, görsel yüklenemediğinde ve ekran okuyucularında içeriği anlatır. Google da alt metnin bağlama uygun olmasını ve aynı görselin tutarlı URL ile kullanılmasını öneriyor.</p>
<h2 id="repeatable-checklist">Benzer sorun için kısa kontrol sırası</h2>
<ol>
<li>Önce sayfanın HTML’sinin, sonra resim dosyasının ayrı ayrı yanıt verdiğini kontrol edin.</li>
<li>Network panelinde görsel URL’sini, HTTP durumunu ve içerik türünü inceleyin; eski veya yönlendirilen yolu not edin.</li>
<li>Görselin konuya uygunluğunu ve yeniden kullanım iznini doğrulayın. İzin net değilse dosyayı kopyalamayın.</li>
<li>Yetkili olduğunuz dosyayı sabit bir yerel yola koyun; makale, manşet ve liste kartlarını aynı adrese bağlayın.</li>
<li>Canlı dosya yanıtını, alternatif metni ve masaüstü/mobil kırpmasını kontrol edin. İlk ekrandaki ana görseli gereksiz yere gecikmeli yüklemeyin.</li>
</ol>
<p>Bu vaka, sorunun kaynağına ilişkin ölçemediğimiz bir nedeni tahmin etmiyor. Bildiğimiz kısım şu: ilk sayfa görünümünde kapak açılmıyordu; görseli kendi alan adımızdan sunduktan ve sayfa bağlantısını güncelledikten sonra dosya canlıda açıldı. Teknik içerikte doğru teşhis, “neden kesin budur” demekten önce bu gözlenebilir adımları ayırmaktır.</p>
<section class="source-note"><h2>Kaynaklar</h2>
<a href="https://bilimteknik.tubitak.gov.tr/turkiyenin-buyuk-dil-modeli-tubitak-bilge-genel-kullanima-aciliyor/" target="_blank" rel="noopener">TÜBİTAK Bilim ve Teknik — TÜBİTAK BİLGE duyurusu</a>
<a href="https://developers.google.com/search/docs/appearance/google-images?hl=tr" target="_blank" rel="noopener">Google Search Central — Görsel SEO en iyi uygulamaları</a>
<a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img" target="_blank" rel="noopener">MDN — HTML img öğesi</a></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#separate-the-request">Sayfa ile görsel isteğini ayırma</a><a class="side-link" href="#same-origin-copy">Yerel görsel dosyası</a><a class="side-link" href="#check-all-placements">Kartlarda yolu kontrol etme</a><a class="side-link" href="#repeatable-checklist">Kontrol listesi</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yazilim/">Yazılım haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Published", target / "index.html")
