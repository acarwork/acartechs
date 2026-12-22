"""Publish Acartechs' first-hand image delivery case study."""
from html import escape
from pathlib import Path
import json
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "haber-kapagi-gorunmuyor-acartechs-bilge-gorselini-nasil-duzelttik"
TITLE = "Web sayfasındaki görsel neden yüklenmiyor? Adres, yanıt ve önbellek kontrolü"
DESCRIPTION = (
    "Boş veya kırık görsel alanında Chrome DevTools ile dosya URL’sini, HTTP yanıtını, "
    "içerik türünü, responsive kaynakları ve CSS kırpmasını adım adım inceleyin."
)
IMAGE = "/assets/magazine/image-debug-flow.svg"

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
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Rehber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1200" height="630" fetchpriority="high" alt="Görsel yüklenmeme sorununda adres, HTTP yanıtı ve sayfadaki görünümü kontrol etme adımları"></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Bir görsel alanı boşsa arıza sayfanın tamamında değil, o resim isteğinde olabilir. Chrome DevTools’ta isteğin URL’sini, HTTP durumunu ve dönen içeriğin türünü incelemek; ardından responsive kaynak ve CSS’yi kontrol etmek nedeni bulmayı hızlandırır.</strong></p>
<p>Tarayıcıda kırık görsel simgesi görmek tek başına dosyanın silindiğini kanıtlamaz. Yanlış yol, erişim engeli, sunucunun hata sayfasını görsel gibi döndürmesi, eski önbellek veya CSS ile tamamen kapatılan bir öğe benzer bir görüntü oluşturabilir. Bu nedenle sırayla istek, yanıt ve çizim aşamasına bakın.</p>
<h2 id="network-request">1. Network panelinde resim isteğini bulun</h2>
<p>Chrome’da sayfayı açın, geliştirici araçlarını başlatıp <strong>Network</strong> paneline geçin. Panel açıkken sayfayı yenileyin ve kaynak türü filtresinden <strong>Img</strong> seçin. İlgili satırda dosya adresini, durum kodunu, başlatan belgeyi ve zamanlamayı inceleyin. İsteğin hangi HTML veya CSS kuralından geldiğini <strong>Initiator</strong> sütunu gösterebilir.</p>
<p>İstek satırına tıklayıp <strong>Headers</strong> ve <strong>Response</strong> bölümlerine bakın. Dosya URL’si sayfada gördüğünüz adresle aynı mı? Birkaç yönlendirme sonrası beklenmedik alan adına mı gidiyor? Yanıt gövdesi görsel yerine sunucunun “bulunamadı” HTML sayfası mı? Bu ayrımlar aynı boş kutunun farklı nedenlerini ortaya çıkarır.</p>
<h2 id="status-code">2. HTTP durum kodunu ve Content-Type değerini okuyun</h2>
<div class="table-wrap"><table><thead><tr><th>Gözlem</th><th>İlk kontrol</th></tr></thead><tbody>
<tr><th>404</th><td>Yol, dosya adı ve büyük-küçük harf uyumunu kontrol edin. Sunucu bu adreste kaynağı bulamıyor.</td></tr>
<tr><th>403</th><td>Sunucu isteği reddediyor. Dosya izni, hotlink kuralı, güvenlik duvarı veya kaynak alan adı kısıtını inceleyin.</td></tr>
<tr><th>5xx</th><td>Sunucu ya da CDN tarafında geçici/kalıcı hata olabilir. Aynı URL’yi yenileyip sağlayıcı günlüklerini ve origin durumunu kontrol edin.</td></tr>
<tr><th>200, fakat resim yok</th><td><code>Content-Type</code> ve Response gövdesini inceleyin. Başarılı HTTP yanıtı, dönen içeriğin gerçekten görsel olduğu anlamına gelmez.</td></tr>
</tbody></table></div>
<p>Bir dosyanın uzantısı <code>.jpg</code> olsa da sunucu HTML hata metni döndürebilir. Yanıttaki <code>Content-Type</code> değerinin görsel türüyle uyuşup uyuşmadığını ve dosyanın tamamının indirildiğini kontrol edin. 404 eksik kaynağı, 403 erişimin reddedildiğini gösterir; tek bir kod tüm altyapı nedenini açıklamaz.</p>
<h2 id="responsive-source">3. Tarayıcının seçtiği responsive kaynağı doğrulayın</h2>
<p>HTML’de bir <code>img</code> öğesi birden fazla çözünürlük sunan <code>srcset</code> ve <code>sizes</code> değerleri kullanabilir. <code>picture</code> öğesindeki <code>source</code> seçenekleri de ekran genişliğine göre başka bir dosya seçebilir. Elements panelinde yalnızca yazılı <code>src</code> değerine bakmayın; tarayıcının gerçekten seçtiği <code>currentSrc</code> adresini kontrol edin.</p>
<p>Masaüstünde çalışan görsel mobilde bozuluyorsa responsive kaynağın kendi URL’sini ayrı deneyin. İlgili breakpoint’te yanlış yol, silinmiş küçük görsel veya desteklenmeyen format seçiliyor olabilir. Tek kaynaklı basit bir <code>img</code> ise dosya yolu ve yanıt türü daha doğrudan kontrol noktalarıdır.</p>
<h2 id="css-and-cache">4. Dosya yükleniyor ama görünmüyorsa CSS ve önbelleğe bakın</h2>
<p>İstek 200 dönüyor ve Response gerçek resimse, Elements panelinden öğeyi seçip computed style’ı inceleyin. <code>display:none</code>, sıfır genişlik/yükseklik, üstüne binen başka bir öğe veya hatalı <code>object-fit</code>/<code>object-position</code> görseli saklayabilir ya da fazla kırpabilir. Görsel alanı boyutunu ve <code>aspect-ratio</code> değerini kaynak görselle karşılaştırın.</p>
<p>Dosya aynı URL’de değiştirildiyse tarayıcı veya CDN eski kopyayı gösterebilir. DevTools açıkken Network panelindeki <strong>Disable cache</strong> seçeneğiyle tarayıcı önbelleğini dışlayıp yeniden yükleyin. Bu, CDN önbelleğini temizlemez; CDN için sağlayıcının purge/yenileme aracını veya sürümlü dosya adını kullanın. Önce doğrudan görsel URL’sini test edin, ardından sayfa kartlarını tekrar yükleyin.</p>
<h2 id="fix-and-verify">5. Düzeltin ve aynı dosyanın kullanıldığı yerleri kontrol edin</h2>
<p>404’te yolu düzeltin veya gerekiyorsa kalıcı yönlendirme ekleyin. 403’te erişim kuralını ve kaynağı inceleyin; lisans ya da izin olmadan görseli başka sunucuya kopyalamayın. Sunucu 200 ile yanlış içerik döndürüyorsa dosya türü ve sunum başlıklarını düzeltin. CSS sorunuysa alan oranı, boyut ve kırpmayı düzeltin; kök nedeni bulmadan geçici JavaScript yedeği eklemek asıl hatayı gizleyebilir.</p>
<p>Bir yayın sitesi aynı kapağı manşette, kategori kartında ve makale içinde kullanabilir. Düzeltmeden sonra her yerleşimde seçilen URL’nin aynı doğru dosyaya gittiğini kontrol edin. Görseller için HTML’de genişlik ve yükseklik belirtmek sayfa düzeninin resim gelmeden yer ayırmasına yardımcı olur. İlk ekranda görünen ana görseli gecikmeli yüklemeyin; aşağıdaki kartlarda lazy loading kullanılabilir. Alt metin görseli kısa ve bağlama uygun biçimde tanımlamalıdır.</p>
<h2 id="checklist">Hızlı kontrol listesi</h2>
<ol><li>Network → Img: sayfa yenilenirken ilgili isteği yakalayın.</li><li>Tam URL, yönlendirmeler, HTTP kodu ve <code>Content-Type</code> değerlerini kaydedin.</li><li><code>srcset</code>/<code>picture</code> kullanılıyorsa <code>currentSrc</code> adresini kontrol edin.</li><li>Gerçek resim yanıtı varsa computed CSS, boyut, oran ve üst üste binen öğeleri inceleyin.</li><li>Önbellek temizliği ve düzeltmeden sonra mobil/masaüstü ile ana sayfa, arşiv ve makale kartlarını yeniden kontrol edin.</li></ol>
<p>Chrome DevTools Network paneli istekleri ve yanıt başlıklarını görmeyi sağlar; MDN’nin <code>img</code> belgesi ise alternatif metin, boyutlar ve loading davranışının ayrıntılarını açıklar. Görsel SEO’da da Google, açıklayıcı alt metin ve tutarlı görsel URL’si kullanılmasını öneriyor.</p>
<section class="source-note"><h2>Kaynaklar</h2>
<a href="https://developer.chrome.com/docs/devtools/network/overview/" target="_blank" rel="noopener">Chrome for Developers — Network paneliyle ağ isteklerini inceleme</a>
<a href="https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404" target="_blank" rel="noopener">MDN — HTTP 404 yanıtı</a>
<a href="https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403" target="_blank" rel="noopener">MDN — HTTP 403 yanıtı</a>
<a href="https://developers.google.com/search/docs/appearance/google-images?hl=tr" target="_blank" rel="noopener">Google Search Central — Görsel SEO en iyi uygulamaları</a>
<a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img" target="_blank" rel="noopener">MDN — HTML img öğesi</a></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#network-request">Network panelinde istek</a><a class="side-link" href="#status-code">HTTP kodu ve içerik türü</a><a class="side-link" href="#responsive-source">Responsive görsel kaynağı</a><a class="side-link" href="#css-and-cache">CSS ve önbellek</a><a class="side-link" href="#checklist">Kontrol listesi</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yazilim/">Yazılım içerikleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Published", target / "index.html")
