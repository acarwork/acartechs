"""Publish a sourced report on ChatGPT's updated mobile navigation."""
from html import escape
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "chatgpt-mobil-menusu-yeni-sohbet-dugmesi-tartismasi"
TITLE = "ChatGPT’nin mobil menüsü yenilendi: Yeni Sohbet kısayolu tartışma yarattı"
DESCRIPTION = (
    "OpenAI, ChatGPT mobil uygulamasında Home ve More sekmeleriyle araçlara erişimi yeniliyor. "
    "Yeni Sohbet düğmesinin üç noktalı menüye taşınması ise kullanım kolaylığı tartışması doğurdu."
)
HOME_IMAGE = "https://images.ctfassets.net/j22is2dtoxu1/lbas_img_xPaHE5CtJsFb6yUjzwfRyIJl9S7e3rulnRz9KnZl4mw/97511689ffe8e6f04c473e36d129f52d/lbas-12ee7d9d530d533d5aab8696e4b1924c8407beba61b7705116b3bc3783e03d07.png?fm=webp&q=80&w=1344"
MORE_IMAGE = "https://images.ctfassets.net/j22is2dtoxu1/5U3QkKw5FU2qv3rXX3KJfW/f28e7e047ee55042e2523f97c3ec4527/lbas-ddd8e745a2d1075720c7b306391175f96ca6ca0a86d37af299908c4759a2f019.png?fm=webp&q=80&w=1344"
OPENAI_NEWS = "https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/"
RELEASES = "https://help.openai.com/en/articles/6825453-chatgpt-release-notes"
MOBILE_HELP = "https://help.openai.com/en/articles/20001723-using-the-new-experience-in-the-chatgpt-mobile-app"
ANDROID_AUTHORITY = "https://www.androidauthority.com/chatgpt-mobile-redesign-user-complaints-3743460/"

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
head = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{MORE_IMAGE}">', head)
head = head.replace(' class="active"', "")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/yapay-zeka/">Yapay Zekâ</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/yapay-zeka/">Yapay Zekâ</a><time datetime="2026-12-12T23:45:00+03:00">12 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>5 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;align-items:start">
<img class="article-cover" src="{MORE_IMAGE}" style="display:block;width:100%;height:auto;max-height:none;object-fit:contain;border-radius:12px;background:#f1f4f8" fetchpriority="high" alt="OpenAI Help Center’da More sekmesindeki araç ve Projects kısayollarını gösteren güncel mobil uygulama ekranı">
<img src="{HOME_IMAGE}" style="display:block;width:100%;height:auto;max-height:none;object-fit:contain;border-radius:12px;background:#f1f4f8" loading="lazy" alt="OpenAI Help Center’da yeni ChatGPT deneyiminin Home sekmesini gösteren güncel mobil uygulama ekranı"></figure>
<div class="article-layout"><div class="article-text">
<p>ChatGPT’nin iPhone ve Android uygulamasında gezinme düzeni değişiyor. OpenAI’ın yenilenen deneyimi, ana ekrana Home sekmesini; araçların bulunduğu alana ise dört noktalı simgeyle açılan More sekmesini getiriyor. Dots özelliğine erişimi olan hesaplarda asistanın kendi sekmesi de bulunuyor. Sık kullanılan araçlar alt çubuğa sabitlenebiliyor. OpenAI, bu düzenin favori özelliklere ulaşmayı hızlandırmasını ve uygulamadaki diğer araçları daha kolay keşfetmeyi hedeflediğini söylüyor.</p>
<p>Yenilik ilk olarak 19 Kasım’da duyuruldu; o günkü açıklama dağıtımın önce Pro kullanıcılarıyla başlayacağını ve uygun bölgelerdeki Plus hesaplarının küçük bir bölümüne ulaşacağını belirtiyordu. OpenAI, 2 Aralık’ta mobil deneyimi Plus, Pro ve Business kullanıcılarına genişlettiğini açıkladı. Ancak destek sayfası dağıtımın kademeli sürdüğünü, görünümün bölgeye, cihaza ve uygulama sürümüne göre değişebileceğini belirtiyor. Bu nedenle her hesapta aynı menünün bugün göründüğünü varsaymak doğru değil.</p>
<h2 id="more">More sekmesi neyi değiştiriyor?</h2>
<p>Yeni düzende Home, sohbet başlatmak veya önceki bir konuşmaya dönmek için ana nokta. More sekmesi Projects ve Images gibi özellikleri bir araya getiriyor. Kullanıcı, More içinde sık kullandığı bir araca ya da Projects’e basılı tutup “Pin to tab bar” seçeneğini kullanarak bu kısayolu alt çubuğa taşıyabiliyor. Böylece uzun araç listesini her seferinde açmak gerekmiyor. Bu tercih herkeste aynı çubuğu üretmiyor; kişiler sabitledikleri kısayollara göre farklı bir gezinme düzeni görebiliyor.</p>
<p>OpenAI’ın paylaştığı güncel destek ekranlarında hem Home hem de More görünümü gösteriliyor. More alanı yeni araçları bulmayı kolaylaştırırken, daha önce kenar menüsünde yer alan bölümlerin yerini öğrenmek için kullanıcıdan yeni bir alışkanlık edinmesini de istiyor. Bir sekmeye daha fazla işlev koymak ekranı sadeleştirebilir; fakat sık kullanılan bir komutun görünür kısayoldan kaldırılması, o işleme ulaşma adımını artırabiliyor.</p>
<h2 id="new-chat">“Yeni Sohbet” için bir dokunuş daha</h2>
<p>Öne çıkan eleştirilerden biri, eskiden sağ üstte görülen belirgin “Yeni Sohbet” düğmesinin kaldırılarak üç noktalı menüye alınması. OpenAI ürün ekibinden Justin Bleuel, 7 Aralık’ta düğmenin mobil arayüzü sadeleştirmek amacıyla kaldırıldığını ve menüde bulunduğunu yazdı; ayrıca yeni sohbet açmanın daha az görünür üç yolunu paylaşıp bunların doğal hissedilip hissedilmediğini sordu. Android Authority’nin aktardığı alternatiflerden biri, Home sekmesine yeniden dokunmak. Bleuel’in paylaşımı bir değişiklik kararını değil, kullanıcılardan geri bildirim istediğini gösteriyor; düğmenin geri geleceğine ilişkin kesin bir açıklama yok.</p>
<p>Bu örnek, menü tasarımında “daha az düğme” ile “daha hızlı erişim”in her zaman aynı anlama gelmediğini hatırlatıyor. Yeni bir özelliği öne çıkarmak için ana çubuğa yer açmak, düzenli kullanıcıların her gün kullandığı bir eylemi menü içine saklamayı gerektirebiliyor. Sabitleme seçeneği araçlar için çözüm sunsa da, Yeni Sohbet gibi temel bir işlemin görünürlüğü ayrı bir tercih olarak tartışılıyor. Kullanıcı yorumları bu deneyimin herkese aynı şekilde geldiğini kanıtlamıyor; ancak OpenAI’ın ürün yöneticisinin doğrudan geri bildirim istemesi, tasarımın hâlâ kullanıcı tepkisine açık olduğunu gösteriyor.</p>
<h2 id="availability">Yeni tasarım hesabınızda yoksa</h2>
<p>OpenAI’a göre görünüm iPhone ve Android’de kullanılabiliyor, fakat uygulamanın güncel sürümüne ve hesaba açılmış olmasına bağlı. Destek sayfası dağıtımın Plus, Pro ve Business kullanıcılarına kademeli olarak sürdüğünü; iPad’in şimdilik yeni görünümde olmadığını söylüyor. Dots sekmesi ise özelliğe uygun hesaplarda görünüyor. Yeni sekmeler yoksa App Store veya Google Play’den güncellemeyi kontrol edin; yine görünmüyorsa hesabınıza henüz açılmamış olabilir. Her bölgede veya planda kesin erişim varmış gibi sunmak için OpenAI kaynaklarında yeterli dayanak bulunmuyor.</p>
<p>Bu değişikliği yalnızca yeni bir menü görünümü diye okumak eksik kalır. OpenAI, büyüyen araç kümesini More ve sabitlenebilir kısayollarla düzenliyor; aynı sırada kullanıcılar temel bir eylemin neden menü içine alındığını soruyor. Yeni düzenin başarılı olup olmadığını, araçları bulmanın kolaylaşması kadar günlük işlerin kaç adımda tamamlandığı da belirleyecek.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{OPENAI_NEWS}" rel="noopener">OpenAI — Bringing dots to more people in ChatGPT</a></li>
<li><a href="{RELEASES}" rel="noopener">OpenAI Help Center — ChatGPT release notes</a></li>
<li><a href="{MOBILE_HELP}" rel="noopener">OpenAI Help Center — Using the new experience in the ChatGPT mobile app</a></li>
<li><a href="{ANDROID_AUTHORITY}" rel="noopener">Android Authority — ChatGPT’s redesigned mobile app is frustrating some users</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#more">More sekmesi</a><a class="side-link" href="#new-chat">Yeni Sohbet düğmesi</a><a class="side-link" href="#availability">Kimler erişebiliyor?</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yapay-zeka/">Diğer yapay zekâ haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
