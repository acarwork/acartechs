"""Generate Acartechs' sourced December 10, 2026 AI story."""
from html import escape
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "openai-chatgpt-codex-enerji-su-tuketimi-raporu-2026"
TITLE = "OpenAI, ChatGPT ve Codex sorgularının enerji ve su tahminini açıkladı"
DESCRIPTION = (
    "OpenAI’ın Temmuz 2026 verilerine dayalı raporunda tipik bir ChatGPT veya Codex "
    "sorgusu için medyan elektrik kullanımı 0,33 Wh olarak hesaplandı. Ortalama ise "
    "2,9 Wh’a çıkıyor; su hesabı doğrudan ve dolaylı kullanım olarak ayrılıyor."
)
PHOTO = "https://images.ctfassets.net/kftzwdyauwt9/7tqf0nmUJOje0efmlacsmK/6264f7bed387439556cb3f4cc3484f9b/IMG_1492.jpg?fm=webp&q=90&w=3840"
PHOTO_PAGE = "https://openai.com/index/stargate-advances-with-partnership-with-oracle/"
OPENAI = "https://openai.com/index/how-much-water-and-electricity-does-ai-use/"
REPORT = "https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf"
WIRED = "https://www.wired.com/story/openai-power-users-water-and-energy-use/"

home = (PUBLIC / "index.html").read_text("utf-8")
head = home[:home.index("<main")]
footer = home[home.index("<footer"):]
head = re.sub(r"<title>.*?</title>", f"<title>{escape(TITLE)} · Acartechs</title>", head)
head = re.sub(
    r'<meta name="description" content="[^"]*">',
    f'<meta name="description" content="{escape(DESCRIPTION, quote=True)}">',
    head,
)
head = re.sub(
    r'<link rel="canonical"[^>]+>',
    f'<link rel="canonical" href="https://acartechs.com/{SLUG}/">',
    head,
)
head = head.replace(' class="active"', "")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yapay-zeka/">Yapay Zekâ</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="2026-12-10">10 Aralık 2026</time></div>
<h1>{TITLE}</h1><p>{DESCRIPTION}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>6 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{PHOTO}" style="height:auto;max-height:none" width="3840" height="2160" fetchpriority="high" alt="OpenAI’nin paylaştığı veri merkezi sunucu rafları"><figcaption>Görsel: <a href="{PHOTO_PAGE}" rel="noopener">OpenAI</a></figcaption></figure>
<div class="article-layout"><div class="article-text">
<p>OpenAI, ChatGPT ve Codex’te bir isteği yanıtlarken kullanılan elektrik, su ve oluşan emisyonlar için yeni tahminlerini yayımladı. Şirketin 9 Aralık tarihli teknik raporu, Temmuz 2026’daki kullanıcı sorgularının örneklemini ve bu sorguların işlendiği veri merkezlerinden alınan kayıtları inceliyor. Raporun öne çıkan sonucu tek bir “sorgu başı” rakam değil: tipik bir istekle uzun ve yoğun işler arasında belirgin fark bulunuyor.</p>
<h2 id="rakamlar">Rapor hangi değerleri veriyor?</h2>
<p>OpenAI, ölçümleri medyan, ortalama ve 90. yüzdelik olarak ayırıyor. Medyan, örneklemin yarısının daha düşük, yarısının daha yüksek değer aldığı ortadaki isteği gösteriyor. Şirket bunu tipik sorgu için daha temsil edici kabul ediyor.</p>
<div class="table-wrap"><table><thead><tr><th>Ölçüm</th><th>Medyan</th><th>Ortalama</th><th>90. yüzdelik</th></tr></thead><tbody>
<tr><th>Elektrik</th><td>0,33 Wh</td><td>2,9 Wh</td><td>2,7 Wh</td></tr>
<tr><th>Veri merkezindeki doğrudan su</th><td>0,002 ml</td><td>0,97 ml</td><td>1,0 ml</td></tr>
<tr><th>Elektrik üretimine bağlı dolaylı su (ABD)</th><td>0,91 ml</td><td>11 ml</td><td>11 ml</td></tr>
<tr><th>Elektrik üretimine bağlı emisyon (ABD)</th><td>0,15 g CO₂e</td><td>1,5 g CO₂e</td><td>1,5 g CO₂e</td></tr>
</tbody></table></div>
<p>Tablodaki değerler OpenAI’ın tahminleridir. Özellikle elektrik kullanımında ortalama 2,9 Wh iken 90. yüzdelik 2,7 Wh: az sayıdaki çok yoğun istek ortalamayı yukarı çekebildiğinden ortalama, dağılımın yüzde 90’ının altında kalmak zorunda değildir. Uzun kodlama işleri ve çok adımlı görevler, basit bir metin sorusundan daha fazla hesaplama gerektirebilir.</p>
<h2 id="su">Su hesabında iki farklı kalem var</h2>
<p>Doğrudan su, veri merkezindeki soğutma ve tesis işleyişi sırasında tüketilen suyu; dolaylı su ise sorguya ayrılan elektriğin üretiminde santraller tarafından tüketilen suyu ifade ediyor. OpenAI’ın 0,91 ml medyan dolaylı su ve emisyon değerleri yalnızca ABD’deki sahalar için hesaplandı. Bunlar Türkiye’deki elektrik karışımına veya Türkiye’den gelen bir isteğin hangi tesiste işlendiğine dair ölçüm sunmuyor.</p>
<p>Bu iki su değerini tek bir toplam gibi sunmak da doğru değil. Rapor, doğrudan ve dolaylı kullanımın farklı havzalarda gerçekleşebileceğini ve farklı çevresel etkiler taşıdığını belirtiyor. Elektrik üretimindeki hidroelektrik suyu için kullanılan varsayım da dolaylı su tahminini değiştiriyor; hidroelektrik hesaba katılmadığında medyan 0,91 ml’den 0,55 ml’ye iniyor.</p>
<h2 id="medyan-ortalama">Medyan ile ortalama arasındaki büyük fark ne anlatıyor?</h2>
<p>Elektrik kullanımında 2,9 Wh’lık ortalama, 0,33 Wh medyanın yaklaşık dokuz katı. Doğrudan su için 0,97 ml ortalama, 0,002 ml medyanın çok üzerinde. Bu fark, her kullanıcının ortalama kadar kaynak tükettiği anlamına gelmiyor; dağılımın az sayıdaki yoğun işlemden etkilenebildiğini gösteriyor. Bu nedenle raporu aktarırken “ortalama kullanıcı” yerine hangi istatistiğin hangi sorgu ölçümünü anlattığını belirtmek önemli.</p>
<p>Bir sorgu da yalnızca tek metin üretimi demek değil. OpenAI’ın tanımında yanıta hizmet eden birden fazla çıkarım adımı, web araması ve görsel ya da ses işlemleri ile sunucu soğutması ve yedek kapasite payı yer alabiliyor. Farklı işlerin ve ölçüm sınırlarının tek rakamda karşılaştırılması bu yüzden yanıltıcı olabilir.</p>
<h2 id="kapsam">Örneklem ve kapsam sınırları</h2>
<p>Çalışma, Temmuz 2026’daki ChatGPT ve Codex sorgularının yüzde 0,1’ini kapsıyor; metin, görsel ve ses istekleri örnekleme dâhil. İstekler, üç bulut sağlayıcının paylaştığı tesis kayıtlarıyla eşleştirildi. Bu kayıtlar OpenAI’ın çıkarım kapasitesinin dörtte birinden fazlasını temsil ediyor. Şirketin kendisinin hazırladığı tahminler, bütün veri merkezlerinin veya tüm OpenAI faaliyetlerinin bağımsız ve eksiksiz ölçümü olarak okunmamalı.</p>
<p>Rapor API trafiğini, sonradan eğitim ve ince ayar süreçlerini, sunucu üretimi ile bina inşasının yaşam döngüsü etkilerini ve kullanıcı cihazlarını kapsam dışında bırakıyor. Ön eğitim için ayrı bir sorgu başı enerji hesabı veriliyor; bu farklı bir ölçüm olduğu için çıkarım tablosundaki değerlerle toplanmamalı. OpenAI’ın belirttiğine göre dış uzman John Bistline yöntemin taslaklarını değerlendirdi, ancak ham verilere ve koda erişmedi; sonuçları bağımsız olarak doğrulamadı.</p>
<p>Dolayısıyla bu çalışma, “yapay zekâ sorgusu kesin olarak şu kadar kaynak harcar” diye evrensel bir yanıt vermiyor. Belirli bir ayda, ChatGPT ve Codex’in tanımlanan kullanıcı trafiği için şirketin hesapladığı bir tahmin aralığı sunuyor. Toplam kullanımın veya belirli bir bölgedeki veri merkezinin yerel su ve şebeke etkisinin ölçüsü değil.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{OPENAI}" rel="noopener">OpenAI — Raporun özeti ve ölçüm açıklaması</a></li>
<li><a href="{REPORT}" rel="noopener">OpenAI — Inference Water and Energy Use teknik raporu</a></li>
<li><a href="{WIRED}" rel="noopener">WIRED — Örneklem, yoğun kullanıcılar ve raporun sınırları</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#rakamlar">Sorgu başına tahminler</a><a class="side-link" href="#su">Doğrudan ve dolaylı su</a><a class="side-link" href="#medyan-ortalama">Medyan ve ortalama</a><a class="side-link" href="#kapsam">Örneklem ve sınırlar</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yapay-zeka/">Diğer yapay zekâ haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
