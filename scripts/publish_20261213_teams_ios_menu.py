"""Publish a sourced report on the Microsoft Teams iOS app bar update."""
from html import escape
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "microsoft-teams-ios-more-menusu-pinned-all-uygulama-cubugu"
TITLE = "Teams’in iPhone menüsü değişiyor: Uygulama çubuğunda dört kısayol kalacak"
DESCRIPTION = (
    "Microsoft Teams’in iOS ve iPadOS uygulamalarında çubuk dört uygulama ve More menüsünü gösterecek. "
    "Sığmayan kısayollar silinmeyecek; Pinned ve All listelerinde düzenlenecek."
)
IMAGE = "/wp-content/uploads/2026/12/teams-ios-more-menu-schematic.svg"
ARCHIVE = "https://mc.merill.net/message/MC1560919"
SUPPORT = "https://support.microsoft.com/en-us/teams/shifts/get-started-with-microsoft-teams-for-frontline-workers"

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

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/mobil/">Mobil</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/mobil/">Mobil</a><time datetime="2026-12-13T12:00:00+03:00">13 Aralık 2026</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>5 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="1200" height="630" fetchpriority="high" alt="Şematik çizim: Teams mobil uygulamasında dört kısayolun yanında More düğmesi ve Pinned ile All listelerine ayrılan menü"/><figcaption>Microsoft’un duyurusundaki menü yapısını anlatan şematik çizim; gerçek uygulama ekran görüntüsü değildir.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p>Microsoft Teams’in iPhone ve iPad uygulamalarındaki alt gezinme çubuğu yeniden düzenleniyor. Microsoft 365 Message Center’daki duyuruya göre görünür uygulama sayısı beşten dörde inecek; çubuğun yanında uygulama listesini açan More seçeneği yer alacak. Değişiklik, iOS ve iPadOS 26 tasarım yönergeleriyle uyum amacı taşıyor. Dağıtım takvimi 10–16 Aralık 2026 olarak verildiği için 13 Aralık itibarıyla yenilik tüm kullanıcılara ulaşmış olmayabilir.</p>
<p>Bu, Teams’e yeni uygulamalar eklendiği anlamına gelmiyor. Değişiklik, mevcut kısayolların ekrandaki yerini ve More içindeki düzenini etkiliyor. Microsoft Support, More düğmesini mobil uygulama çubuğundaki diğer uygulamaları bulma noktası olarak tanımlıyor; yeni duyuru ise bu alanı iki listeye ayırıyor.</p>
<h2 id="four-plus-more">Beş uygulama yerine dört uygulama ve More</h2>
<p>Önceki düzende çubukta en fazla beş uygulama görünürken yeni düzende dört uygulama için yer ayrılıyor. More, beşinci bir uygulama gibi sayılmıyor; diğer Teams uygulamalarına giden ayrı menü düğmesi. Bu ayrım önemli: kullanıcıların erişebildiği uygulamalar silinmiyor, ancak bir bölümü ilk ekrandan menüye taşınıyor.</p>
<div class="table-wrap"><table><thead><tr><th>Alan</th><th>Yeni düzende ne olacak?</th></tr></thead><tbody>
<tr><th>Uygulama çubuğu</th><td>En fazla dört uygulama kısayolu ve More düğmesi</td></tr>
<tr><th>Pinned</th><td>Kullanıcının sabitlediği uygulamalar; çubuğa sığmayanlar ilk sıraya, mevcut sıraları korunarak taşınacak</td></tr>
<tr><th>All</th><td>Diğer uygulamalar; en son kullanılanlar üstte olacak şekilde sıralanacak</td></tr>
<tr><th>Yönetici sabitlemeleri</th><td>Dört yuvaya sığmayan, yönetici tarafından sabitlenmiş uygulamalar da kaldırılmayacak; Pinned bölümüne taşınacak</td></tr>
</tbody></table></div>
<h2 id="pinned-all">Pinned ve All listeleri nasıl çalışacak?</h2>
<p>More menüsünde Pinned ve All adlı iki bölüm bulunacak. Pinned, kullanıcının sabitlediği uygulamaları; All ise diğer uygulamaları gösterecek. All listesinin en son kullanılan uygulamalardan başlayarak sıralanması, arada bir açılan araçları uzun bir sabit kısayol dizisi içinde arama ihtiyacını azaltabilir. Buna karşılık, her gün kullanılan bir uygulama çubukta görünür değilse kullanıcı More menüsünü açmak zorunda kalacak.</p>
<p>Duyuruya göre çubuktaki dört yuvaya sığmayan uygulamalar güncelleme ilk açıldığında Pinned bölümünün üstüne taşınacak ve kendi aralarındaki mevcut sıraları korunacak. Buna yönetici tarafından sabitlenen uygulamalar da dahil. Kullanıcılar çubuktaki ve Pinned listesindeki sıralamayı değiştirebilecek, More içinden uygulama sabitleyip sabitlemeyi kaldırabilecek; artık ihtiyaç duymadıkları uygulama ve ajanları kaldırabilecek.</p>
<h2 id="what-to-check">Güncelleme gelince neyi kontrol etmeli?</h2>
<p>İlk açılışta daha önce çubukta bulunan bir uygulamayı göremezseniz, önce More içindeki Pinned bölümüne bakın. Uygulama listede yoksa All bölümünü kontrol edin; burada yakın zamanda kullandığınız uygulamalar üst sıralarda görünmeli. Önemli bir uygulamayı yeniden görünür yapmak için More içinden sabitleme seçeneğini kullanın veya çubuk ile Pinned listesinin sırasını ihtiyacınıza göre düzenleyin.</p>
<p>Kuruluşlar için acil bir işlem zorunluluğu belirtilmiyor. Ancak Teams uygulamalarını yönetici politikalarıyla sabitleyen kurumların, en önemli dört uygulamanın çubukta ilk sırada kalıp kalmadığını gözden geçirmesi öneriliyor. Böylece değişiklik dağıtıldığında çalışanların her gün kullandığı araçlar More içine taşınmış olsa bile öncelik sırası bilinçli biçimde belirlenebilir.</p>
<h2 id="availability">Hangi cihazlara gelecek?</h2>
<p>Duyuru bu düzenlemeyi iOS ve iPadOS 26 veya daha yeni sürümlerde çalışan cihazlarla sınırlıyor. Daha eski işletim sistemi sürümlerinde mevcut görünüm devam edecek. Dağıtımın dünya geneli ile GCC ve GCC High ortamlarında 10 Aralık’ta başlaması, 16 Aralık’ta tamamlanmasının beklenmesi planlanmış. Bu nedenle özellik henüz görünmüyorsa, bu tek başına uygulamanızda bir sorun olduğu anlamına gelmiyor; kademeli dağıtım penceresi sürüyor olabilir.</p>
<p>Teams’in menü değişikliği küçük bir görsel güncellemeden fazlası: görünür çubukta bir uygulama yuvası azalırken, kalan uygulamaları bulma işi daha düzenli bir More menüsüne aktarılıyor. Günlük kullanımda farkı, hangi dört uygulamanın ana çubukta kalacağı ve daha seyrek kullanılan araçların Pinned ile All arasında ne kadar kolay bulunacağı belirleyecek.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{ARCHIVE}" rel="noopener">Microsoft 365 Message Center MC1560919 — Teams mobil uygulama çubuğu ve More menüsü duyurusu (arşiv kopyası)</a></li>
<li><a href="{SUPPORT}" rel="noopener">Microsoft Support — Teams mobil uygulama çubuğu ve More menüsü</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#four-plus-more">Dört uygulama ve More</a><a class="side-link" href="#pinned-all">Pinned ve All</a><a class="side-link" href="#what-to-check">Kullanıcılar ve kurumlar</a><a class="side-link" href="#availability">Dağıtım takvimi</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/mobil/">Mobil haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")

image_path = PUBLIC / IMAGE.lstrip("/")
image_path.parent.mkdir(parents=True, exist_ok=True)
svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" role="img" aria-labelledby="title desc">
<title id="title">Teams mobil menü düzeni: dört kısayol ve More</title><desc id="desc">Gerçek uygulama ekranı olmayan şematik görsel. Dört görünür kısayol, More düğmesi, Pinned ve All listeleri.</desc>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#071a31"/><stop offset="1" stop-color="#133b63"/></linearGradient><linearGradient id="accent" x1="0" x2="1"><stop stop-color="#38bdf8"/><stop offset="1" stop-color="#4ade80"/></linearGradient><filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#020817" flood-opacity=".32"/></filter></defs>
<rect width="1200" height="630" rx="28" fill="url(#bg)"/><g opacity=".12" stroke="#b9d9fa"><path d="M0 105h1200M0 525h1200M80 0v630M1120 0v630"/></g>
<rect x="72" y="64" width="7" height="54" rx="4" fill="url(#accent)"/><text x="100" y="99" fill="#9bc9f4" font-family="Arial,sans-serif" font-size="19" font-weight="700" letter-spacing="3">TEAMS MOBİL · YENİ GEZİNME DÜZENİ</text>
<text x="72" y="178" fill="#fff" font-family="Arial,sans-serif" font-size="48" font-weight="700">Dört kısayol, yeni bir More menüsü</text><text x="72" y="220" fill="#b8cce1" font-family="Arial,sans-serif" font-size="22">Sığmayan uygulamalar silinmiyor; listelere taşınıyor.</text>
<g filter="url(#shadow)"><rect x="72" y="274" width="1056" height="275" rx="24" fill="#f7faff"/></g>
<text x="112" y="319" fill="#60758e" font-family="Arial,sans-serif" font-size="15" font-weight="700" letter-spacing="1.5">UYGULAMA ÇUBUĞU</text>
<g font-family="Arial,sans-serif" text-anchor="middle"><g><rect x="112" y="341" width="128" height="89" rx="16" fill="#e7f2ff"/><circle cx="176" cy="374" r="16" fill="#6264a7"/><text x="176" y="417" fill="#24364c" font-size="16" font-weight="700">Sohbet</text></g><g><rect x="253" y="341" width="128" height="89" rx="16" fill="#e7f2ff"/><circle cx="317" cy="374" r="16" fill="#4c9b70"/><text x="317" y="417" fill="#24364c" font-size="16" font-weight="700">Ekipler</text></g><g><rect x="394" y="341" width="128" height="89" rx="16" fill="#e7f2ff"/><circle cx="458" cy="374" r="16" fill="#c77835"/><text x="458" y="417" fill="#24364c" font-size="16" font-weight="700">Takvim</text></g><g><rect x="535" y="341" width="128" height="89" rx="16" fill="#e7f2ff"/><circle cx="599" cy="374" r="16" fill="#3182ce"/><text x="599" y="417" fill="#24364c" font-size="16" font-weight="700">Aramalar</text></g></g>
<rect x="694" y="341" width="128" height="89" rx="16" fill="#e9f8f3" stroke="#1b9a75" stroke-width="2"/><circle cx="758" cy="374" r="16" fill="#1b9a75"/><circle cx="751" cy="374" r="2.3" fill="#fff"/><circle cx="758" cy="374" r="2.3" fill="#fff"/><circle cx="765" cy="374" r="2.3" fill="#fff"/><text x="758" y="417" fill="#13775e" font-family="Arial,sans-serif" font-size="16" font-weight="700">More</text>
<path d="M838 385h33" stroke="#8aa1b9" stroke-width="3" stroke-linecap="round"/><path d="m863 375 11 10-11 10" fill="none" stroke="#8aa1b9" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="890" y="303" width="200" height="211" rx="18" fill="#fff" stroke="#dce6f0"/><text x="914" y="339" fill="#22354b" font-family="Arial,sans-serif" font-size="19" font-weight="700">Diğer uygulamalar</text><rect x="910" y="356" width="160" height="57" rx="12" fill="#e9f8f3"/><text x="929" y="380" fill="#15836a" font-family="Arial,sans-serif" font-size="12" font-weight="700" letter-spacing="1">PINNED</text><text x="929" y="400" fill="#20364d" font-family="Arial,sans-serif" font-size="15">Sabitlenenler</text><rect x="910" y="423" width="160" height="57" rx="12" fill="#f1f5fa"/><text x="929" y="447" fill="#60758e" font-family="Arial,sans-serif" font-size="12" font-weight="700" letter-spacing="1">ALL</text><text x="929" y="467" fill="#20364d" font-family="Arial,sans-serif" font-size="15">Son kullanılanlar</text>
<rect x="72" y="572" width="1056" height="1" fill="#ffffff" opacity=".2"/><text x="72" y="603" fill="#9fb7d0" font-family="Arial,sans-serif" font-size="14">Şematik anlatım · Gerçek uygulama ekran görüntüsü değildir</text><text x="1128" y="603" text-anchor="end" fill="#8ab8df" font-family="Arial,sans-serif" font-size="14" font-weight="700">ACARTECHS</text></svg>'''
image_path.write_text(svg, "utf-8")
print("Wrote", target / "index.html")
print("Wrote", image_path)
