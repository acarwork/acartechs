"""Generate Acartechs' sourced report on TÜBİTAK BİLGEM's Bilge models."""
from html import escape
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "tubitak-bilge-turkce-yapay-zeka-modelleri-erisime-acildi"
TITLE = "TÜBİTAK BİLGEM’in BİLGE modelleri açıldı: 5 modelden 3’ü indirilebiliyor"
DESCRIPTION = (
    "BİLGE bir sohbet uygulaması değil, Türkçe yapay zekâ altyapısı. Beş modelin görevleri, "
    "indirme durumu, donanım gereksinimleri ve kıyaslama sonuçları."
)
PHOTO = "https://acartechs.com/assets/magazine/tubitak-bilge-2026.jpg"
MODELS = "https://bilge.gov.tr/acik-modellerimiz/"
TERMS = "https://bilge.gov.tr/kullanici-bilgilendirme-ve-sorumluluk-metni/"
LICENSE = "https://bilge.gov.tr/lisans/"
FAQ = "https://bilge.gov.tr/sss/"
BILGE = "https://bilge.gov.tr/"
TUBITAK_NEWS = "https://bilimgenc.tubitak.gov.tr/makale/tubitakin-gelistirdigi-yerli-buyuk-dil-modeli-bilge-erisime-acildi"
TUBITAK_MAG = "https://bilimteknik.tubitak.gov.tr/turkiyenin-buyuk-dil-modeli-tubitak-bilge-genel-kullanima-aciliyor/"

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
head = re.sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="article">', head)
head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="https://acartechs.com/{SLUG}/">', head)
head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{escape(TITLE, quote=True)} · Acartechs">', head)
head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{escape(DESCRIPTION, quote=True)}">', head)
head = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{PHOTO}">', head)
head = head.replace(' class="active"', "")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yapay-zeka/">Yapay Zekâ</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="2026-12-11T22:33:00+03:00">11 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>7 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual" style="max-width:680px;margin-left:auto;margin-right:auto"><img class="article-cover" src="{PHOTO}" style="display:block;width:680px;max-width:100%;height:auto;max-height:none;margin:26px auto 6px;background:transparent" width="1000" height="1094" fetchpriority="high" alt="TÜBİTAK’ın Bilge Türkçe büyük dil modeli ailesi için yayımladığı tanıtım görseli"></figure>
<div class="article-layout"><div class="article-text">
<p>TÜBİTAK BİLGEM’in Türkçe odaklı büyük dil modeli ailesi BİLGE 11 Aralık’ta erişime açıldı. Ancak bu, bilge.gov.tr üzerinden herkesin kullanabileceği bir sohbet robotu anlamına gelmiyor: kurum modelleri geliştiricilerin, şirketlerin ve araştırmacıların indirip kendi sistemlerinde çalıştıracağı altyapı olarak sunuyor. Üstelik model sayfasında beş farklı kart bulunmasına rağmen, bu kontrol sırasında yalnızca üçü için indirme düğmesi görünüyordu.</p>
<p>Bu ayrım, BİLGE’yi denemek isteyenlerin karşısına çıkacak ilk soruyu belirliyor: hazır bir uygulama mı arıyorsunuz, yoksa kendi yazılımınıza ekleyeceğiniz bir model mi? BİLGE şu an ikinci grupta. Kurulum, donanım seçimi ve modelin bir uygulamaya bağlanması kullanıcıya veya onu sunan kuruma kalıyor.</p>
<h2 id="aile">Tek bir sohbet modeli değil, beş farklı bileşen</h2>
<p>Resmî model sayfasında 1B ve 9B temel modelleri, Gemma 3 tabanlı bir komut modeli ile bir çeviri modeli ve Türkçe embedding modeli listeleniyor. Bunlar aynı işi yapan beş chatbot değil. Embedding modeli, örneğin belge arama sistemlerinde metinleri anlamsal olarak eşleştirmek için kullanılıyor; doğrudan sohbet etmek üzere tasarlanmamış.</p>
<div class="table-wrap"><table><thead><tr><th>Model</th><th>Temel kullanım</th><th>Model sayfasındaki durum</th><th>BF16 GPU belleği</th></tr></thead><tbody>
<tr><th>Bilge-9B-base</th><td>Kurum içinde geliştirilecek Türkçe uygulamalar ve RAG tabanları için temel model</td><td>İndirilebilir</td><td>En az 24 GB; önerilen 48 GB</td></tr>
<tr><th>Bilge-gemma3-27B-translate</th><td>Türkçe–İngilizce çeviri</td><td>İndirilebilir</td><td>En az 80 GB; önerilen 96 GB+</td></tr>
<tr><th>Bilge-embedding-1B</th><td>Anlamsal arama, sınıflandırma ve RAG için vektör dönüşümü</td><td>İndirilebilir</td><td>En az 4 GB; önerilen 8 GB</td></tr>
<tr><th>Bilge-1B-base</th><td>Hafif, Türkçe öncelikli temel model</td><td>“Takipte kalın”</td><td>Model kartında yer alıyor; indirme henüz açık değil</td></tr>
<tr><th>Bilge-gemma3-27B-it</th><td>Komut izlemeye yönelik, Gemma 3 tabanlı model</td><td>“Takipte kalın”</td><td>Model kartında yer alıyor; indirme henüz açık değil</td></tr>
</tbody></table></div>
<p>Bellek değerleri model sayfasındaki BF16 yapılandırmasına ait asgari ve önerilen GPU VRAM miktarları. Özellikle 9B için önerilen 48 GB, ev bilgisayarındaki her ekran kartında çalışacağı anlamına gelmiyor. Daha düşük hassasiyetli nicemleme gibi farklı kurulumların gereksinimleri değişebilir; TÜBİTAK sayfası bu tabloyu BF16 için veriyor. Bu yüzden cihaz seçerken yalnızca “9 milyar parametre” ifadesine bakmak yeterli değil.</p>
<h2 id="yerel">BİLGE neden sohbet sitesi olarak sunulmuyor?</h2>
<p>TÜBİTAK’ın kullanım koşulları modeli bir sohbet platformu veya canlı hizmet olarak sunmadığını açıkça söylüyor. Kullanıcı ağırlıkları indirip kendi altyapısına kuruyor; sohbet ekranı, kurum içi belge araması veya başka bir ürün gerekiyorsa bunun ayrıca geliştirilmesi ya da entegre edilmesi gerekiyor. Bu nedenle BİLGE için “siteye girip soru sorabilirsiniz” demek doğru değil.</p>
<p>Yerel kurulum, şirketlerin hassas belgeleri kendi altyapılarının dışına çıkarmadan yapay zekâ destekli arama veya destek aracı kurmasına imkân verebilir. Fakat bu, her dağıtımın kendiliğinden güvenli olduğu anlamına gelmiyor: verinin nerede işlendiği, günlüklerin tutulup tutulmadığı ve sisteme bağlanan diğer hizmetler uygulamanın tasarımına bağlı. Kurum içi kullanım vaadi, doğru yapılandırılmış bir kurulum için geçerli.</p>
<h2 id="egitim">“Bir trilyon kelimeyle eğitildi” demek neden eksik?</h2>
<p>TÜBİTAK’ın yayımladığı açıklamalarda yaklaşık bir trilyon Türkçe kelimelik ham veri havuzundan söz ediliyor. Bu havuzdan 250 milyar yüksek kaliteli token seçildiği ayrıca belirtiliyor. Kelime ile token aynı ölçü birimi değil; bir token bir kelimenin tamamı, parçası veya noktalama işareti olabilir. Dolayısıyla “model bir trilyon kelimeyle eğitildi” ifadesi, açıklanan veri sürecini olduğundan farklı gösterebilir. BİLGEM’in geliştirme anlatımında ek verilerle zenginleştirme ve sentetik veri üretimi de yer alıyor.</p>
<p>1B ve 9B temel modellerinin sıfırdan eğitildiği belirtiliyor. 27B’lik iki model ise Gemma 3 tabanlı: BİLGEM’in açıklamasına göre Türkçe verilerle devam eğitimi uygulanmış. Yani BİLGE ailesindeki her ağırlık aynı şekilde ve sıfırdan üretilmiş değil. Bu ayrım, “yerli” ifadesini teknik olarak doğru kullanmak için önemli.</p>
<h2 id="testler">Kıyaslama sonuçları ne söylüyor, ne söylemiyor?</h2>
<p>BİLGEM model sayfasında Türkçe test kümeleri için sonuçlar yayımlıyor. Örneğin 9B modelinin açıklanan genel ortalaması 59,29; aynı tabloda Gemma 2 9B 58,91 puanda. Fark küçük ve bu sonuç tek başına her görevde üstünlük anlamına gelmiyor: matematik testinde Qwen3-8B-Base 66,34 ile listelenirken Bilge-9B-base 51,48 puanda.</p>
<p>Çeviri modelinde COMET-DA (WMT18) İngilizceden Türkçeye testinde BİLGE 0,9018, TranslateGemma 0,9015 olarak verilmiş; bu ölçümde sonuçlar birbirine çok yakın. Özel isimleri hesaba katan M-ETA testinde ise BİLGE 43,93, TranslateGemma 36,44 puanda. Bu ikinci sonuç belirli bir testin ölçtüğü özel isim başarımına işaret ediyor; bütün çeviri kalitesinin veya tüm modeller karşısında genel üstünlüğün kanıtı değil.</p>
<p>Bu tablolar geliştiricinin yayımladığı ölçümler. Test kümesi, seçilen rakipler ve görev başlıkları sonucu etkiler; sonuçlar bağımsız bir genel sıralama gibi okunmamalı. Özellikle ürün seçerken kendi Türkçe belgelerinizle, gerçek görevlerinizde ve aynı donanım koşullarında deneme yapmak daha anlamlı olur.</p>
<h2 id="lisans">İndirmeden önce lisans ve kullanım koşuluna bakın</h2>
<p>BİLGE modelleri tek bir lisans altında değil. 1B, 9B ve embedding modelleri Bilge Community License ile sunuluyor. Gemma 3 tabanlı 27B modeller için Google’ın Gemma şartları ile BİLGEM’in ek koşulları birlikte geçerli. Bu nedenle “açık model” ifadesi, her modelin aynı serbestlikle kullanılabileceği veya koşulsuz biçimde yeniden dağıtılabileceği anlamına gelmiyor. Ticari ürüne eklemeden, ağırlıkları paylaşmadan veya modeli yeniden eğitmeden önce ilgili modelin lisansını okuyun.</p>
<p>Özetle BİLGE’nin bugünkü önemi hazır bir ChatGPT alternatifi olarak tek bir uygulama sunması değil; Türkçe odaklı modelleri farklı görevler için geliştiricilere ve kurumlara açması. Model kartları görev, donanım ve lisans bakımından birbirinden ayrılıyor; ayrıca ailedeki iki model için indirme henüz başlamamış görünüyor. Gerçek kullanım başarısını ise yayımlanan benchmark tablolarından çok, modelin kurulumu ve uygulama içindeki ölçümleri gösterecek.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{MODELS}" rel="noopener">TÜBİTAK BİLGEM — Açık modeller ve kıyaslama sonuçları</a></li>
<li><a href="{TERMS}" rel="noopener">TÜBİTAK BİLGEM — Kullanım koşulları</a></li>
<li><a href="{LICENSE}" rel="noopener">TÜBİTAK BİLGEM — Model lisansları</a></li>
<li><a href="{TUBITAK_NEWS}" rel="noopener">TÜBİTAK Bilim Genç — BİLGE erişime açıldı</a></li>
<li><a href="{TUBITAK_MAG}" rel="noopener">TÜBİTAK Bilim ve Teknik — BİLGE model ailesi</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#aile">Beş model ne yapıyor?</a><a class="side-link" href="#yerel">Nasıl kullanılıyor?</a><a class="side-link" href="#egitim">Eğitim verisi</a><a class="side-link" href="#testler">Kıyaslama sonuçları</a><a class="side-link" href="#lisans">Lisans ve koşullar</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yapay-zeka/">Diğer yapay zekâ haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
