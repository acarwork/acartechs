"""Publish a sourced report on LINE's region-specific navigation changes."""
from html import escape
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "line-voom-sonrasi-alt-menu-ulkere-gore-degisiyor"
TITLE = "LINE’ın alt menüsü ülkeye göre değişiyor: VOOM’un yerini üç farklı sekme alıyor"
DESCRIPTION = (
    "LINE, VOOM hizmetini sonlandırırken Japonya’da Shopping, Tayvan’da Discover, Tayland’da OpenChat sekmesine geçti. "
    "Yeni gezinme düzeni ülkeye ve uygulama sürümüne göre farklılaşıyor."
)
IMAGE = "https://www.lycorp.co.jp/ja/news/2026/068a5d8a629b766ba874eebcc8d2218a1aca2dc8.png"
HELP = "https://help2.line.me/line/smartphone?contentId=200001630&lang=en"
VOOM_END = "https://help.line.me/line/smartphone?contentId=200000301&lang=ja"
LY_PRESS = "https://www.lycorp.co.jp/ja/news/release/020832/"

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
head = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{IMAGE}">', head)
head = head.replace(' class="active"', "")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/mobil/">Mobil</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/mobil/">Mobil</a><time datetime="2026-12-13T23:10:00+03:00">13 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>5 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1200" height="630" fetchpriority="high" alt="LINE uygulamasının Shopping sekmesi ve ürün kategorilerini gösteren LINE Yahoo basın görseli"/><figcaption>LINE Yahoo’nun Shopping sekmesini tanıttığı resmî duyurudan. Görsel Japonya’daki Shopping görünümünü gösteriyor.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p>LINE’ın alt gezinme menüsü tek bir küresel şablonla yenilenmiyor. Şirketin 14 Ekim’de güncellediği yardım sayfası, VOOM hizmetinin kapanmasının ardından Japonya, Tayvan ve Tayland’da farklı sekmelerin devreye girdiğini gösteriyor: Japonya’da Shopping, Tayvan’da Discover, Tayland’da OpenChat. Değişiklikler hesaplara kademeli dağıtılıyor; aynı ülkedeki kullanıcılar bile yeni arayüzü farklı zamanlarda görebiliyor.</p>
<p>Üç pazardaki ortak nokta, kısa videoların ve sosyal akış özelliklerinin bulunduğu VOOM’un alt menüden kaldırılması. Ancak yerine gelen sekme her ülkede aynı değil. Bu nedenle başka ülkelerdeki ekran görüntülerinden yola çıkarak Türkiye’deki LINE hesabında da aynı menünün bulunduğu sonucuna varmak doğru olmaz; LINE’ın destek sayfası bu değişiklikleri özellikle ilgili bölgeler için açıklıyor.</p>
<h2 id="country-differences">Ülkelere göre hangi sekme geliyor?</h2>
<div class="table-wrap"><table><thead><tr><th>Bölge</th><th>Alt menüdeki değişiklik</th><th>Kullanıcı açısından not</th></tr></thead><tbody>
<tr><th>Japonya</th><td>VOOM kaldırıldı, Shopping eklendi</td><td>VOOM 30 Eylül’de sona erdi; Stories ve doğum günü kartları da artık kullanılamıyor</td></tr>
<tr><th>Tayvan</th><td>VOOM kaldırıldı, Discover eklendi</td><td>Chats ekranının üstüne Friends sekmesi geldi; Home değişiklikleri kademeli sürüyor</td></tr>
<tr><th>Tayland</th><td>VOOM’un yerini OpenChat alıyor</td><td>28 Eylül’de VOOM sona erdi; 26.12.0 ve daha eski sürümlerde OpenChat sekmesi eklenmeden VOOM kaldırılabiliyor</td></tr>
</tbody></table></div>
<h2 id="japan">Japonya’da sosyal akıştan alışveriş sekmesine</h2>
<p>Japonya’daki yenileme, alt menüdeki içerik önceliğini belirgin biçimde değiştiriyor: VOOM’un yerini Shopping alıyor. LINE Yahoo, Shopping sekmesini 1 Eylül 2026’da resmen kullanıma açtığını; ürün keşfinden satın almaya uzanan bir alışveriş deneyimi hedeflediğini açıklamıştı. Şirketin 24 Eylül tarihli görseli, sekmenin ürün kategorileri ve alışveriş içeriğiyle nasıl sunulduğunu gösteriyor. Bu, yalnızca bir ikon değişikliği değil; mesajlaşma uygulamasındaki sabit navigasyon alanına ticaret akışının yerleştirilmesi.</p>
<p>LINE’ın yardım sayfasına göre Japonya’da Sohbetler ekranının üstüne ayrıca Friends sekmesi eklendi. Home ekranında arkadaş bildirimleri, sık kullanılan hizmetler ve trend içerikler bir araya getiriliyor; kullanıcıların içeriklere verdiği tepkiler de önerilen içerik akışını etkileyebiliyor. Böylece alt menü Shopping’e ayrılırken, arkadaş ve servis kısayolları Home ile Chats içinde yeniden konumlanıyor.</p>
<h2 id="discover-openchat">Tayvan ve Tayland’da farklı hedefler</h2>
<p>Tayvan’da kaldırılan VOOM sekmesinin yerini Discover alıyor. Sohbet ekranına Friends sekmesi eklenirken, Home düzenindeki bazı yeni değişiklikler yardım sayfasında henüz kademeli dağıtım olarak anlatılıyor. Bu ayrım, yeni tasarımın her hesabın ekranında aynı anda hazır olmadığını gösteriyor.</p>
<p>Tayland’da ise alt menüye OpenChat geliyor. LINE, uygulamanın 26.12.0 ve daha eski sürümlerinde VOOM sekmesinin kaldırılabileceğini, fakat yerine OpenChat’in eklenmeyebileceğini özellikle belirtiyor. Bu ekranda VOOM kaybolduysa ve OpenChat görünmüyorsa, ilk kontrol edilmesi gereken noktalardan biri LINE sürümü. Yine de sekmenin görünmesi tek başına tüm özelliklerin hesabınızda etkin olduğu anlamına gelmiyor; şirket hesap bazında kademeli geçiş uyarısı yapıyor.</p>
<h2 id="voom-end">VOOM kapanışı hangi özellikleri etkiliyor?</h2>
<p>LINE’ın resmî kapanış duyurusunda VOOM hizmetinin Japonya için 30 Eylül 2026’da sona erdiği belirtiliyor. Tasarım sayfası Japonya ve Tayvan’da Stories ile doğum günü kartlarının da artık kullanılamadığını söylüyor. Tayland için kapanış tarihi 28 Eylül olarak veriliyor; yardım sayfası VOOM sekmesinin yerine OpenChat’i ve Stories/doğum günü kartlarının sona ermesini ayrıca açıklıyor. Yani VOOM’un menüden taşınmasıyla hizmetin kapanmasını aynı şey gibi düşünmemek gerekiyor: bu pazarlarda içerik hizmeti de sona ermiş durumda.</p>
<p>Yeni menülerin Türkiye’deki hesaplara da geleceğine dair incelediğimiz LINE duyurusunda bir bilgi yok. Bu nedenle Shopping veya OpenChat sekmesinin Türkiye’de genel kullanıma açıldığını söylemek için dayanak bulunmuyor. Şu aşamada kesin olan, şirketin VOOM sonrasındaki deneyimi pazarların kullanımına göre farklılaştırdığı ve geçişi hesaplara kademeli dağıttığı.</p>
<p>LINE’ın yaklaşımı, sabit alt menünün sınırlı alanını her ülkede aynı hizmetlere ayırmıyor. Japonya’da alışveriş, Tayvan’da içerik keşfi, Tayland’da topluluk sohbeti öne çıkıyor. Kullanıcı için pratik sonuç, eski VOOM kısayolunu aramak yerine bulunduğu bölgeye göre yeni sekmeyi ve sürüm koşulunu kontrol etmek.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{HELP}" rel="noopener">LINE Help Center — uygulama yenilemesi ve ülkelere göre değişiklikler (14 Ekim 2026 güncellemesi)</a></li>
<li><a href="{VOOM_END}" rel="noopener">LINE Help Center — VOOM hizmetinin sona ermesi</a></li>
<li><a href="{LY_PRESS}" rel="noopener">LINE Yahoo — Shopping sekmesinin resmî duyurusu ve arayüz görseli</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#country-differences">Ülke farkları</a><a class="side-link" href="#japan">Japonya’da Shopping</a><a class="side-link" href="#discover-openchat">Discover ve OpenChat</a><a class="side-link" href="#voom-end">VOOM kapanışı</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/mobil/">Mobil haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
