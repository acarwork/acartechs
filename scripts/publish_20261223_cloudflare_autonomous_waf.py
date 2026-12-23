"""Publish an original report on Cloudflare's Autonomous WAF beta."""
from html import escape
from pathlib import Path
import json
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "cloudflare-autonomous-waf-saldiri-oruntulerini-izliyor"
TITLE = "Cloudflare’in yeni WAF özelliği tek isteğe değil saldırı örüntüsüne bakıyor"
DESCRIPTION = (
    "Autonomous WAF, kapalı beta sürecinde bir alan adının trafiğini zaman içinde inceliyor. "
    "Enterprise erişimi, uyarı sistemi ve test sonuçlarının sınırları."
)
IMAGE = "/assets/magazine/cloudflare-autonomous-waf.webp"
SOURCE = "https://blog.cloudflare.com/autonomous-waf"
IMAGE_SOURCE = "https://blog.cloudflare.com/_emdash/api/media/file/01MAFQB27PK20VCWVA8A9YXPAW.png"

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
    "@context": "https://schema.org", "@type": "Article", "headline": TITLE,
    "description": DESCRIPTION, "mainEntityOfPage": f"https://acartechs.com/{SLUG}/",
    "image": f"https://acartechs.com{IMAGE}", "inLanguage": "tr-TR",
    "author": {"@type": "Organization", "name": "Acartechs Editör", "url": "https://acartechs.com/yazar/acartechs-editor/"},
    "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"},
    "datePublished": "2026-12-23",
}
head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/teknoloji/">Teknoloji</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/teknoloji/">Teknoloji</a><time datetime="2026-12-23">23 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1999" height="1125" fetchpriority="high" alt="Cloudflare’in Autonomous WAF duyurusunda kullandığı web güvenliği kalkanı görseli"></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Cloudflare, Autonomous WAF adlı yeni özelliğini kapalı beta olarak duyurdu. Sistem bir isteği tek başına değerlendirip engellemek yerine, aynı alan adındaki trafiği zaman içinde karşılaştırarak tarama ve saldırı örüntülerini arıyor. Şimdiki sürüm bulgu bildiriyor ve özel WAF kuralı öneriyor; isteği otomatik engellemiyor. Beta, Enterprise müşterileri için alan adı bazında açılıyor.</strong></p>
<p>Bu ayrım, “yapay zekâ saldırıyı bulup siteyi koruyor” gibi geniş bir anlatımdan daha önemli. Ürünün bugünkü rolü, tek bir şüpheli HTTP isteğini sınıflandırmanın ötesinde, çok sayıda normal görünen isteği birlikte inceleyip güvenlik ekibine ipucu vermek. Önerilen kuralı gözden geçirip yayımlayıp yayımlamama kararı yine müşteride kalıyor.</p>
<h2 id="why-patterns">Neden tek tek istekleri incelemek yetmiyor?</h2>
<p>Geleneksel WAF kuralları SQL enjeksiyonu veya bilinen bir açık için hazırlanan imza gibi, bir isteğin içinde görülebilen işaretleri arar. Cloudflare’in anlattığı yeni saldırı örüntülerinde ise her istek tek başına zararsız görünebilir: bir istemci önce yedek dosyaları ve yapılandırma yollarını yoklar, sonra oturum açmayı dener, ardından yönetim API’sine yönelir. IP adresleri veya araçlar da değişebilir.</p>
<p>Autonomous WAF, bir Cloudflare alan adının yakın dönem trafiğini yaklaşık 10 dakikalık aralıklarla o alan adına ait normal davranış tabanıyla karşılaştırıyor. Yüksek hata oranı, tek bir uç noktaya ani yük, sıra dışı istemci parmak izi veya bilinen tarayıcı araçlarına benzeyen istek dizileri aday bulgu oluşturabiliyor. Böylece ölçüm “bu istek kötü mü?” sorusundan “bu trafik dizisi bu site için normal mi?” sorusuna kayıyor.</p>
<h2 id="how-it-works">Sistem nasıl bir karar üretiyor?</h2>
<p>Cloudflare’in teknik açıklamasına göre ilk aşamada istatistiksel kontroller olası sapmaları seçiyor. Hafif bir makine öğrenmesi modeli, kampanya, yeni dağıtım veya yoğun alışveriş gibi olağandışı ama meşru etkinlikleri ayırmaya çalışıyor. En yüksek puanlı bulgular daha sonra birden fazla büyük dil modeli tarafından farklı açılardan inceleniyor; sonuç, açıklama ve önerilen özel WAF kuralı olarak güvenlik ekibine iletiliyor.</p>
<p>Şirket, modellerin istek gövdeleri yerine özet trafik bilgisi ve meta veriler gördüğünü belirtiyor. Bu tasarım, denetim sırasında gönderilen içerik miktarını sınırlıyor; yine de tüm veri işleme ayrıntılarının müşterinin sözleşmesi ve hizmet ayarlarıyla kontrol edilmesi gerekir. Cloudflare ayrıca saldırganların oluşturabileceği kullanıcı aracısı ve URL alanlarını güvenilmeyen veri olarak ele aldığını yazıyor.</p>
<div class="table-wrap"><table><thead><tr><th>Katman</th><th>Neye bakıyor?</th><th>Nasıl davranıyor?</th></tr></thead><tbody>
<tr><th>Managed Rules</th><td>Her istekte bilinen saldırı imzaları ve açık kalıpları</td><td>Etkin kural isteği anında engelleyebilir veya meydan okuyabilir</td></tr>
<tr><th>Autonomous WAF beta</th><td>Bir alan adının zaman içindeki trafik örüntüsü ve sapmaları</td><td>Uyarı ve kural önerisi üretir; beta sırasında isteği engellemez</td></tr>
<tr><th>İleride planlanan otomasyon</th><td>Tekrarlanan analizle yeni saldırı davranışları</td><td>Cloudflare, onaylı müşteriler için geçici kuralları otomatik yönetmeyi planlıyor; bu genel kullanıma açılmış mevcut işlev değil</td></tr>
</tbody></table></div>
<h2 id="numbers">Test sayıları ne anlatıyor?</h2>
<p>Cloudflare, beta öncesi staging ortamındaki etiketli saldırı ve normal trafik testinde yüksek ve kritik önem dereceli uyarıların yaklaşık yüzde 96’sının gerçek saldırı olduğunu, veri kümesindeki saldırıların ise yaklaşık yarısının yakalandığını bildiriyor. Şirket ayrıca 180’den fazla sakin trafik penceresinde yanlış alarm görmediğini söylüyor. Bunlar Cloudflare’in kendi erken test sonuçları; bağımsız ve geniş ölçekli, tüm müşterilerde geçerli doğruluk oranı değil.</p>
<p>Canlı kapalı betanın ilk 65 saatinde 17 alan adı incelendi; dört alan adında 15 tespit altında gruplanan 30 uyarı oluştu, kalan 13 alanda uyarı çıkmadı. Cloudflare, kısa süreli ve küçük örneklem nedeniyle canlı doğruluk oranı vermek için erken olduğunu, ayrıca ağ trafiğinden bir kampanyayı kimin yönettiğinin kesin biçimde anlaşılamayacağını belirtiyor. Bu yüzden “saldırıların yüzde 96’sını durduruyor” demek hem yanlış hem de mevcut ürünün yaptığı işi olduğundan geniş gösterir.</p>
<h2 id="who-can-use">Kimler kullanabilir, bugün ne yapmalı?</h2>
<p>Beta, Enterprise müşterileri için kapalı ve alan adları tek tek programa alınıyor. Katılım için hesap ekibiyle görüşmek gerekiyor. Cloudflare, beta sırasında yalnızca bulgu ve öneri verdiğini, hiçbir isteği engellemediğini veya değiştirmediğini özellikle belirtiyor. Ürünün genel kullanıma çıkış tarihi açıklanmadı.</p>
<p>Cloudflare kullanmayan veya Enterprise planında olmayan bir site sahibi için bugün açılabilecek bir Autonomous WAF ayarı yok. Mevcut Managed Rules’un etkin olduğunun doğrulanması, yönetim ve parola sıfırlama sayfalarındaki olağandışı isteklerin izlenmesi, uygulama günlüklerinin saklanması ve yedeklerin geri yüklenebilirliğinin kontrol edilmesi daha uygulanabilir adımlar. Kurumlar önerilen özel kuralları etkinleştirmeden önce son günlerin meşru trafiğinde yanlış eşleşme yaratıp yaratmadığını incelemeli.</p>
<section class="quick-answer"><strong>Özet: Yeni beta saldırı örüntüsünü bulup öneri sunuyor; şu an otomatik koruma kuralı uygulamıyor.</strong><p>Managed Rules bilinen imzaları her istekte denetlemeye devam ediyor. Autonomous WAF ise kapalı beta kapsamındaki Enterprise alan adlarında birden çok isteği zaman içinde ilişkilendiriyor.</p></section>
<section class="source-note"><h2>Kaynaklar</h2><ul><li><a href="{SOURCE}" target="_blank" rel="noopener">Cloudflare Blog — Introducing Autonomous WAF</a></li><li><a href="{IMAGE_SOURCE}" target="_blank" rel="noopener">Cloudflare — duyuru görseli</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#why-patterns">İstek örüntüsü neden önemli?</a><a class="side-link" href="#how-it-works">Öneri nasıl üretiliyor?</a><a class="side-link" href="#numbers">Test sonuçlarının sınırları</a><a class="side-link" href="#who-can-use">Kimler erişebilir?</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/teknoloji/">Teknoloji haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
