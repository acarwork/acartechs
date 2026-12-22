"""Generate Acartechs' sourced The Game Awards 2026 viewing guide."""
from html import escape
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "the-game-awards-2026-turkiye-saati-yayin-ve-goty-adaylari"
TITLE = "The Game Awards 2026 Türkiye saatiyle ne zaman? GOTY adayları ve yayın linkleri"
DESCRIPTION = (
    "The Game Awards 2026, Türkiye saatiyle 11 Aralık Cuma 03.30’da başlayacak. "
    "Yılın Oyunu adayları ve resmî yayın bağlantıları burada."
)
PHOTO = "https://assets.thegameawards.com/2026/11/abdde3db-frame-2391.png"
WATCH = "https://thegameawards.com/watch?hl=en"
NOMINEES = "https://thegameawards.com/categories/game-of-the-year"
YOUTUBE = "https://www.youtube.com/thegameawards"
TWITCH = "https://www.twitch.tv/thegameawards"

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
head = re.sub(
    r'<meta property="og:image" content="[^"]*">',
    f'<meta property="og:image" content="{PHOTO}">',
    head,
)
head = head.replace(' class="active"', "")

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/oyun/">Oyun</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/oyun/">Oyun</a><time datetime="2026-12-10T23:05:26+03:00">10 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>4 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{PHOTO}" style="height:auto;max-height:none" width="1920" height="787" fetchpriority="high" alt="The Game Awards’ın ülkeler ve şehirler için açıkladığı resmî yayın saatlerini gösteren dünya haritası"></figure>
<div class="article-layout"><div class="article-text">
<p>The Game Awards 2026, Los Angeles’taki Peacock Theater’dan 10 Aralık Perşembe akşamı canlı yayınlanacak. Türkiye’de saat farkı nedeniyle tören 11 Aralık Cuma günü 03.30’da başlayacak. Ödüllerin yanı sıra yeni oyun duyuruları ve fragmanların da beklendiği yayın için Yılın Oyunu kategorisinde altı yapım yarışıyor.</p>
<h2 id="saat">Türkiye saatiyle başlangıç</h2>
<p>Organizasyonun resmî yayın sayfası başlangıcı ABD’nin doğu kıyısında 19.30, Los Angeles’ta 16.30 olarak veriyor. Bu saat Türkiye’de 11 Aralık 03.30’a karşılık geliyor. Sayfa törenin toplam süresini belirtmediği için bitiş saati için kesin bir tahmin yok. Ayrı bir GameSpot geri sayım yayını da listeleniyor; ana tören başlangıcıyla karıştırmamak gerekiyor.</p>
<h2 id="nereden">Resmî yayın bağlantıları</h2>
<p>The Game Awards, etkinliğin dünya genelinde ücretsiz ve canlı izlenebileceğini belirtiyor. Resmî izleme sayfasında <a href="{YOUTUBE}" rel="noopener">YouTube kanalı</a> 4K60, <a href="{TWITCH}" rel="noopener">Twitch kanalı</a> ise 2K60 yayın seçeneğiyle listelenmiş. Disney+, Prime Video, Steam ve sosyal platformlar da dağıtım ortakları arasında. Türkiye’de kullanıcıların bölgesine ve uygulamasına göre erişim değişebileceğinden, yayın başlamadan önce bağlantının açıldığını kontrol etmek iyi olur.</p>
<h2 id="adaylar">Yılın Oyunu adayları</h2>
<p>Gecenin ana ödülü için belirlenen altı aday şunlar:</p>
<ul><li><strong>007 First Light</strong></li><li><strong>Control Resonant</strong></li><li><strong>Grand Theft Auto VI</strong></li><li><strong>Phantom Blade Zero</strong></li><li><strong>Resident Evil Requiem</strong></li><li><strong>The Legend of Zelda: Ocarina of Time</strong></li></ul>
<p>Bu liste kazananı göstermiyor; sonuçlar tören sırasında açıklanacak. Ödül yayınına ek olarak fragman ve dünya prömiyeri duyuruları da programın parçası. Henüz gösterilmeyen oyunlar veya açıklanmayan donanım özellikleri hakkında tören öncesinde kesin bilgi vermek mümkün değil.</p>
<h2 id="kisa">Kısa izleme planı</h2>
<p>Yayını Türkiye’de takip edecekler için alarmı 11 Aralık 03.20’ye kurmak, resmî YouTube veya Twitch kanalını önceden açmak ve görüntü kalitesini bağlantı hızına göre seçmek yeterli. YouTube’daki 4K60 seçeneği daha fazla bant genişliği kullanabilir; mobil veriyle izleyenler otomatik kalite ayarını kontrol etmeli.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{WATCH}" rel="noopener">The Game Awards — yayın saatleri ve izleme platformları</a></li>
<li><a href="{NOMINEES}" rel="noopener">The Game Awards — Yılın Oyunu adayları</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#saat">Türkiye saati</a><a class="side-link" href="#nereden">Resmî yayın linkleri</a><a class="side-link" href="#adaylar">Yılın Oyunu adayları</a><a class="side-link" href="#kisa">İzleme planı</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/oyun/">Diğer oyun haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
