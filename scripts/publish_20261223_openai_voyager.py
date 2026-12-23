"""Publish a sourced report on OpenAI Voyager and GPT-Ada."""
from html import escape
from pathlib import Path
import json
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "openai-voyager-gpt-ada-secili-kurumlara-erken-erisim"
TITLE = "OpenAI, GPT-Ada’yı Voyager üzerinden seçili kurumlara açıyor"
DESCRIPTION = (
    "Voyager, GPT-Ada’yı küçük bir şirket ve araştırma kurumu grubuyla buluşturuyor. "
    "OpenAI’nin çip, yazılım ve ortak test sonuçlarını nasıl okumalı?"
)
IMAGE = "/assets/magazine/openai-gpt-ada-riscv.webp"
SOURCE = "https://openai.com/index/voyager/"
SYSTEM_CARD = "https://deploymentsafety.openai.com/gpt-ada/gpt-ada.pdf"
IMAGE_SOURCE = "https://cdn.openai.com/mdx-assets/9d62293a-2c41-4545-882c-e572feccec50/abf6ce0b-dc85-4ceb-9e01-c9ea5d9bebfa.6833ea62.webp"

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
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yapay-zeka/">Yapay Zekâ</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="2026-12-23">23 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1920" height="960" fetchpriority="high" alt="OpenAI’nin GPT-Ada için paylaştığı RISC-V işlemci çekirdeği simülasyonu"></figure>
<div class="article-layout"><div class="article-text">
<p><strong>OpenAI, Voyager adlı programla geliştirme aşamasındaki yapay zekâ yeteneklerini sınırlı sayıdaki şirket ve araştırma kuruluşuyla birlikte deneyeceğini duyurdu. Programa açılan ilk model GPT-Ada. Bu, ChatGPT’de herkesin seçebileceği yeni bir model değil: erişim seçilen kurumlarla ve çözülmek istenen işe göre ilerliyor; bazı çalışmalarda OpenAI araştırmacıları deneyi kurum adına yürütüyor.</strong></p>
<p>OpenAI, katılımcıların GPT-Ada’yı Codex, API ve iş ortağı platformları üzerinden kullanabileceğini söylüyor. Şirket ayrıca Voyager görüşmelerinden çıkan bazı yetenekleri ileride daha geniş erişimli modellere taşımayı planlıyor. Duyuruda bireysel kullanıcılar için yeni bir ChatGPT planı, açılış tarihi veya fiyat açıklanmıyor.</p>
<h2 id="voyager">Voyager ne sunuyor?</h2>
<p>Programın farkı yalnızca yeni bir modele erken erişim değil. OpenAI, ortak kurumların belirli bir teknik veya araştırma sorunuyla gelmesini, gereken yeteneğin ve çalışma biçiminin birlikte belirlenmesini anlatıyor. Kuruluşlar modeli doğrudan kullanabilir ya da OpenAI ekibiyle deney yapabilir. Bu yüzden Voyager, herkese açık model mağazası veya kendi başına kaydolup anında GPT-Ada’yı çalıştırma hizmeti olarak tanımlanmamalı.</p>
<p>İlk örnekler çip tasarımı, GPU yazılımı, yazılım geliştirme ve ortak projeleri kapsıyor. Bunların hepsi aynı kanıta dayanmıyor: bazıları OpenAI’nin kendi testleri, bazıları şirketlerin verdiği ortaklık örnekleri, bazılarıysa Voyager’da kullanılan geliştirme aşamasındaki farklı modellerle yapılmış gösterimler.</p>
<h2 id="results">Paylaşılan sonuçlar neyi kanıtlıyor?</h2>
<div class="table-wrap"><table><thead><tr><th>Örnek</th><th>Duyurudaki sonuç</th><th>Nasıl okunmalı?</th></tr></thead><tbody>
<tr><th>RISC-V işlemci çekirdeği</th><td>GPT-Ada’ya yazılı bir teknik şartname verildi. OpenAI, en yüksek akıl yürütme ayarında tasarımların yüzde 90’ının üç ölçütü karşıladığını ve referans çekirdeği geçtiğini bildiriyor.</td><td>Tasarımlar EDA araçları ve simülasyonla denetlendi. 5 kat olarak verilen ortalama hız, üretim çipinde ölçülmüş sonuç değil; simülasyondan türetilen tahmin.</td></tr>
<tr><th>GPU kodu</th><td>OpenAI, bir Codex ajan ekibinin GPT-6.3 Astra’nın Codex içindeki iş hacmini benzer gecikmeyle yüzde 30’dan fazla artırdığını söylüyor.</td><td>Bu, modelin kendi başına her ekran kartını hızlandıracağı anlamına gelmiyor. Sonuç belirli iş yükü, donanım ve kod optimizasyonuna bağlı.</td></tr>
<tr><th>Donanım maliyeti hesabı</th><td>OpenAI ve SemiAnalysis’in doğruladığı karşılaştırmada aynı trafiği sunmak için 100 milyon dolarlık donanım ihtiyacının, hedef üretim hızına bağlı olarak 28 milyon dolara kadar inebileceği belirtiliyor.</td><td>Bu, her şirket için gerçekleşmiş tasarruf veya satın alma fiyatı değil; belirli kıyaslama ve hız varsayımlarına dayalı tahmin.</td></tr>
<tr><th>3B sahne ve oyun örnekleri</th><td>OpenAI, yazılı tariften düzenlenebilir sahne üretimi ve ortaklarla yapılan oyun geliştirme çalışmalarını gösteriyor.</td><td>Duyuru bu örneklerin bir bölümünü “Voyager için aday model” veya başka geliştirme aşamasındaki yetenekler diye tanımlıyor; hepsini GPT-Ada’ya mal etmiyor.</td></tr>
</tbody></table></div>
<p>Tablodaki ayrım, duyurunun en önemli okuma anahtarı. Örneğin 64 bit RISC-V çekirdeği gerçek bir işlemci ürünü olarak piyasaya çıkmış değil: model RTL kodu üretti, tasarım simülatörle kontrol edildi ve performans saat hızı tahminiyle hesaplandı. Dolayısıyla bu çalışma, mühendislik görevlerinde modelin neleri deneyebildiğini gösteriyor; seri üretim, güvenilirlik veya ürün maliyeti garantisi vermiyor.</p>
<h2 id="who">Kimler erişebilir, kullanıcıyı ne değiştiriyor?</h2>
<p>OpenAI programa küçük bir şirket ve araştırma kuruluşu grubuyla başladığını belirtiyor. Kuruluşlardan ilgisini bildirmesini istiyor; ancak herkese açık başvuru formunun kabul ölçütleri, fiyatlandırma ve Türkiye’den katılım koşulları duyuruda netleştirilmiş değil. GPT-Ada’yı ChatGPT model listesinden aramak veya mevcut bireysel aboneliği yükseltmek, Voyager erişimi sağlandığı anlamına gelmiyor.</p>
<p>Türkiye’de bir yazılım ekibi veya araştırma laboratuvarı için haberin pratik karşılığı, belirli ve ölçülebilir bir darboğazı önceden tanımlamak. Örneğin “kod daha iyi olsun” yerine, test süresi, gecikme, enerji tüketimi, devre alanı veya hata oranı gibi başlangıç ölçüsünü ve başarı eşiğini yazmak gerekir. Bir pilot çalışma değerlendirilirken demo videosundan çok, aynı koşullarda karşılaştırma, bağımsız doğrulama, insan denetimi ve kurum verisinin nasıl işlendiği sorulmalı.</p>
<h2 id="safety">Güvenlik neden ayrı başlıkta?</h2>
<p>OpenAI, GPT-Ada’nın siber güvenlik yetenekleri için kendi Preparedness Framework değerlendirmesinde “Critical” eşiğini karşıladığını, biyoloji, kimya ve yapay zekânın kendi kendini geliştirmesi alanlarında da “High” eşiğine ulaştığını söylüyor. Şirket, modelin güvenlik testlerinden ve bağımsız değerlendiricilerin incelemesinden geçtiğini, erişimin kullanım senaryosuna göre verileceğini belirtiyor.</p>
<p>Bu sınıflandırma modelin saldırı yaptığına dair haber değil; güçlü yeteneklerin neden kontrollü ve kuruma göre açıldığını açıklayan bir risk değerlendirmesi. Kurumların pilotta erişim yetkilerini sınırlandırması, ajanların hangi araçları çağırabildiğini kaydetmesi ve kritik işlemleri insan onayına bağlaması yerinde olur. OpenAI’nin duyurusu bu kontrollerin her ortak kuruluştaki uygulama ayrıntısını açıklamıyor.</p>
<section class="quick-answer"><strong>Kısa cevap: GPT-Ada bugün herkesin kullanabildiği yeni bir ChatGPT modeli değil.</strong><p>Voyager sınırlı kurum ortaklığıyla başlıyor. Paylaşılan performans örneklerinin bir bölümü simülasyon veya OpenAI/partner değerlendirmesi; bunları tüm iş yüklerine genellemek için bağımsız, aynı koşullu test gerekiyor.</p></section>
<section class="source-note"><h2>Kaynaklar</h2><ul><li><a href="{SOURCE}" target="_blank" rel="noopener">OpenAI — Introducing OpenAI Voyager</a></li><li><a href="{SYSTEM_CARD}" target="_blank" rel="noopener">OpenAI — GPT-Ada sistem kartı</a></li><li><a href="{IMAGE_SOURCE}" target="_blank" rel="noopener">OpenAI — RISC-V simülasyon görseli</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#voyager">Voyager nasıl çalışıyor?</a><a class="side-link" href="#results">GPT-Ada sonuçları nasıl okunur?</a><a class="side-link" href="#who">Kimler erişebilir?</a><a class="side-link" href="#safety">Güvenlik çerçevesi</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yapay-zeka/">Yapay zekâ haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
