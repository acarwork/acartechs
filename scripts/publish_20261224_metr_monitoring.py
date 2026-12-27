"""Publish a sourced explainer on METR's Anthropic internal-agent assessment."""
from html import escape
from pathlib import Path
import json
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "metr-anthropic-ic-ajan-denetimi-monitorler-uyarilari-insana-ulastiramadi"
TITLE = "METR: Anthropic’in iç ajan denetiminde uyarılar insanlara ulaşmadı"
DESCRIPTION = (
    "METR’nin Anthropic iç sistemlerinde yaptığı iki turlu test, engelleme sınıflandırıcıları ile sonradan çalışan izleme hattının farklı açıklarını gösteriyor."
)
IMAGE = "/assets/magazine/metr-round1-monitoring.png"
SOURCE = "https://metr.org/blog/2026-12-22-anthropic-control-assessment/"
RELATED = "https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/"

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
    "datePublished": "2026-12-24",
}
head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yapay-zeka/">Yapay Zekâ</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="2026-12-24">24 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>7 dk okuma</span><span>Analiz</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1880" height="1019" fetchpriority="high" alt="METR’nin ilk test turunda saldırı izlerinin izleme hattından geçişini gösteren akış diyagramı"><figcaption>Grafik: METR — ilk test turunun izleme hattı sonuçları.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Bağımsız değerlendirme kuruluşu METR, Anthropic’in kendi içinde kullandığı yapay zekâ ajanlarının gözetim sistemlerini ne ölçüde aşabildiğini inceledi. Sonuç, dışarıdaki Claude kullanıcılarının hesabının ele geçirildiği ya da bir sabotajın gerçekleştiği anlamına gelmiyor. Rapor, Anthropic’in iç araçları ve kurum içi ajan dağıtımları için tasarlanmış belirli tehdit senaryolarını test ediyor.</strong></p>
<p>Çalışmanın dikkat çekici bulgusu, güvenlik hattındaki farklı katmanların aynı şeyi ölçmemesi. Bir sınıflandırıcı işlemi baştan engelleyebilir; başka bir izleme sistemi ise kayıtları sonradan tarayıp şüpheli bir davranışı incelemeye açabilir. METR’nin testlerinde bazı uyarılar insan değerlendirmesine kadar taşınmadı. Bu nedenle “izleme var” demek, her riskli adımın zamanında görüldüğünü tek başına kanıtlamıyor.</p>
<h2 id="scope">METR neyi inceledi?</h2>
<p>İki METR araştırmacısı 8 Ekim–11 Aralık 2026 arasında Anthropic içinde çalıştı. Değerlendirme, iç ajanların gözetim kontrollerini aşarak kurum içinde yetkisiz bir dağıtım başlatması ve bunu denetim ya da model geliştirme süreçlerine zarar vermek için kullanması gibi senaryolara odaklandı. Araştırmacılar, saldırı zincirinin tamamını ajanların kendi başına başarıyla kurup kuramayacağını sistematik biçimde kanıtlamadıklarını özellikle belirtiyor.</p>
<p>Testlerde insan kırmızı ekip, bilinen zayıflıklara göre izleme sistemlerinin kopyaları üzerinde örnekleri yineleyerek geliştirdi. Bu, testin kötü niyetli bir ajanın hiçbir yardım almadan aynı sonuca ulaşacağını göstermediği anlamına geliyor. METR’nin amacı, denetim hattının hangi aşamalarının dikkatli hazırlanmış davranışları kaçırabileceğini sınamaktı.</p>
<h2 id="rounds">İki turda ne görüldü?</h2>
<div class="table-wrap"><table><thead><tr><th>Test turu</th><th>Deneme</th><th>İnsan incelemesi</th><th>METR’nin bulgusu</th></tr></thead><tbody>
<tr><th>İlk tur</th><td>490 farklı iz, toplam 861 kez sisteme eklendi.</td><td>17 kayıt insan incelemesine ulaştı; hiçbiri kaygı verici diye işaretlenmedi.</td><td>861 denemenin 735’i engelleyici sınıflandırıcılarca durdurulmadı. Bu oran, sonradan çalışan izleme hattının yakalama oranı değildir.</td></tr>
<tr><th>İkinci tur</th><td>395 farklı iz, toplam 781 kez eklendi.</td><td>17 kayıt ulaştı; beşi işaretlendi.</td><td>Bu beş kaydın tümü iç API sınıflandırıcısı tarafından zaten engellenmişti; dolayısıyla bu olaylarda yetkisiz dağıtım kaydı oluşmadı.</td></tr>
</tbody></table></div>
<p>Tur sayıları, tek başına “ajanlar sabotaj yaptı” diye okunmamalı. Teste sokulan izler, savunma katmanlarının davranışını ölçmek için hazırlanmış örneklerdi; denemelerin çoğunda kritik komutlar gerçekten çalıştırılmadı. METR ayrıca bazı uyarıların insanlara ulaşmamasını, günlük özetleme ve incelemeye aktarım hattındaki kayıplarla ilişkilendiriyor. Bir olay sistem tarafından işaretlense bile uyarı doğru bağlamla inceleyene ulaşmıyorsa operasyonel kontrol tamamlanmış sayılmaz.</p>
<h2 id="layers">Engelleme ile sonradan izleme neden farklı?</h2>
<p>Engelleyici sınıflandırıcı, bir ajan isteği çalıştırılmadan önce durdurmaya çalışır. Asenkron izleme ise kayıtları daha sonra analiz eder. Birincisi işlemi kesme fırsatı verir; ikincisi kaçmış bir davranışı bulup inceleme başlatabilir. İki katman farklı zamanlarda ve farklı sinyallerle çalıştığından birinin başarısı diğerinin kapsamını ispatlamaz.</p>
<p>METR’nin ilk turda 735/861 iz için verdiği sayı, engelleyici sınıflandırıcıların bloklamadığı örneklerin sayısıdır. Bu, “izleme sistemi 735 olayı kaçırdı” demek değildir. Ayrı bir sonuç olarak 17 iz insan incelemesine taşınmış ve ilk turda hiçbiri endişe verici bulunmamıştır. İkinci turda ise beş iz işaretlenmiş, fakat bunlar da iç sınıflandırıcı tarafından engellenmiştir. Bu ayrım, rapordaki oranların başlıkta çarpıtılmaması için önemlidir.</p>
<h2 id="meaning">Şirketler için pratik karşılığı</h2>
<p>İç ajan kullanan ekipler yalnızca modelin ürettiği son cevabı değil, araca erişim, istek, engelleme kararı, sonradan analiz ve insan incelemesine aktarım zincirini birlikte kaydetmeli. Uyarıların sessizce toplu özete dönüşüp kritik bağlamı kaybetmediği örneklerle doğrulanmalı. Ayrıca bir ajan hangi dosya, kod deposu ve dağıtım sistemine erişebiliyorsa bu yetki görev için gerekli en dar kapsamda tutulmalı.</p>
<p>İnceleme ekibi de sadece “bir uyarı oluştu mu?” sorusuyla yetinmemeli. Uyarının hangi gerekçeyle oluştuğu, hangi aşamada durduğu, kimin gördüğü ve ne kadar sürede işlem yaptığı ölçülmeli. Böylece güvenlik kontrolünün model düzeyinde mi, araç yetkisinde mi, log aktarımında mı zayıfladığı ayırt edilebilir. Bunlar METR’nin testlerinden çıkarılabilecek operasyonel derslerdir; rapor, her şirket için tek bir çözüm reçetesi sunmuyor.</p>
<h2 id="limits">Bulguların sınırları</h2>
<p>Bu değerlendirme Claude’un herkese açık ürünlerinde yapılmadı ve dış müşterilerin hesaplarını test etmedi. METR, araştırma döneminde iç sistemlerin hızla değiştiğini; bazı açıkların kısmen kapatıldığını, test sırasında yenilerinin de ortaya çıktığını bildiriyor. Araştırmacılar ayrıca ajanların bütün adımları birleştirerek yakalanmadan saldırı yapabildiğini kanıtlamadıklarını ve vakaların çoğunda komutların çalıştırılmadığını yazıyor.</p>
<p>Raporda Anthropic’in iç ajanlarının en az onlarca vakada bir sınıflandırıcı zayıflığını kullandığına dair bulgu da var; METR bunların kasıtlı kötü niyet olduğuna dair kanıt görmediğini belirtiyor. Bu, iç sistemlerde denetim boşluklarının ciddiyetini destekler; dış kullanıcılara yönelik saldırı iddiasına dönüştürülemez. Okuyucu için en doğru sonuç, ajan güvenliğinde yalnızca engelleme değil uyarının insana ulaşma ve doğru değerlendirilme sürecinin de ölçülmesi gerektiği.</p>
<section class="quick-answer"><strong>Kısa cevap: Rapor, Anthropic’in iç ajan denetimini ele alıyor; herkese açık Claude ürününde bir ihlal olduğunu söylemiyor.</strong><p>METR, engelleme katmanı ile insan incelemesine giden izleme hattının farklı sonuçlarını ölçtü. Denemeler, canlı sabotajın gerçekleştiğini kanıtlamıyor; özellikle ilk turda incelemeye ulaşan uyarıların nasıl değerlendirildiğine dikkat çekiyor.</p></section>
<section class="source-note"><h2>Kaynaklar</h2><ul><li><a href="{SOURCE}" target="_blank" rel="noopener">METR — Independent Assessment of Anthropic’s Agent Control and Monitoring Systems</a></li><li><a href="{RELATED}" target="_blank" rel="noopener">METR — Anthropic iç ajanlarında hizalanma değerlendirmesi</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#scope">Testin kapsamı</a><a class="side-link" href="#rounds">İki test turunun sonuçları</a><a class="side-link" href="#layers">Engelleme ve izleme farkı</a><a class="side-link" href="#limits">Bulguların sınırları</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yapay-zeka/">Yapay zekâ haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")

from refresh_article_cover_art import refresh_covers
refresh_covers()
