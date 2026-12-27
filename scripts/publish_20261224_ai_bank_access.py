"""Publish a sourced consumer explainer on AI access to bank accounts."""
from html import escape
from pathlib import Path
import json
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "yapay-zeka-banka-hesabina-erisim-salt-okunur-islem-yetkisi-guvenlik"
TITLE = "Yapay zekâ banka hesabına erişince neyi görebilir, neyi yapabilir?"
DESCRIPTION = (
    "ABD’de yayılan yapay zekâ finans özellikleri hesap verisini okuma ile para hareketi yetkisini ayırıyor. İzinleri, veri paylaşımını ve güvenlik adımlarını inceledik."
)
IMAGE = "/assets/magazine/claude-personal-finance-hero.png"
AP = "https://apnews.com/article/ai-agents-personal-finance-privacy-security-safety-63f72f88299f32a39278ca4db9e6df96"
CLAUDE = "https://support.claude.com/en/articles/18185620-use-personal-finance-in-claude"
BOA = "https://web.bankofamerica.com/en/security/library/agentic-ai"
PLAID = "https://plaid.com/blog/google-wallet-gemini-plaid/"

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
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>7 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{IMAGE}" width="3168" height="1782" fetchpriority="high" alt="Claude Personal Finance beta arayüzünde kişisel finans soruları"><figcaption>Ekran görüntüsü: Claude / Anthropic. Özellik, kaynağın yayımlandığı tarihte ABD’de beta olarak sunuluyordu.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Yapay zekâ şirketleri sohbet botlarını banka ve kişisel finans verilerine bağlamaya başladı. Bu bağlantı, uygulamaya göre yalnızca bakiye ve harcamaları analiz etme izni verebilir ya da gerçek işlemlere kadar uzanabilir. Aynı ekranda “hesabı bağla” seçeneğinin görünmesi, iki yetki türünün aynı olduğu anlamına gelmiyor.</strong></p>
<p>Associated Press’in 24 Aralık tarihli haberine göre bazı finans kurumları, müşterilerin yapay zekâ ajanlarına hesap erişimi vermesiyle doğabilecek sorumlulukları sözleşmelerinde ayrıca açıklamaya başladı. Bu, her bankada geçerli tek bir kural olduğu anlamına gelmiyor; sözleşme ve hukuki sonuçlar ülkeye, hesaba ve hizmete göre değişebilir. Anthropic’in Claude kişisel finans özelliği ile Gemini tarafındaki Plaid bağlantıları da şu an ABD’de sunulan örnekler. Türkiye’de aynı özelliklerin kullanılabilir olduğunu varsaymamak gerekiyor.</p>
<h2 id="two-access">Önce iki farklı izni ayırın</h2>
<div class="table-wrap"><table><thead><tr><th>İzin türü</th><th>Ne sağlayabilir?</th><th>Kontrol edilmesi gereken</th></tr></thead><tbody>
<tr><th>Salt okunur hesap bağlantısı</th><td>Bakiye, harcama geçmişi ve hesap bilgilerini yanıt üretmek için görebilir.</td><td>Hangi hesapların seçildiği, hangi dönem verisinin aktarıldığı, verinin saklanması ve erişimin nasıl kaldırıldığı.</td></tr>
<tr><th>İşlem yetkisi olan ajan</th><td>Ürüne göre ödeme hazırlayabilir veya onaydan sonra para/menkul kıymet işlemi yapabilir.</td><td>İşlem öncesi kullanıcı onayı, tutar sınırı, alıcı kontrolü, iptal yolu ve bankanın sorumluluk şartları.</td></tr>
</tbody></table></div>
<p>Claude’un yardım merkezi, Personal Finance özelliğini ABD’deki Pro, Max ve Ultra planları için beta olarak tanımlıyor; Plaid üzerinden seçilen hesapların verisini okuduğunu, para taşıyamadığını veya yatırım yapamadığını belirtiyor. Google ve Plaid’in duyurusu da Gemini ile Google Wallet bağlantısının ABD’de kullanıma açıldığını söylüyor. Bu örnekler başka ülkelerdeki bankalar, yerel yapay zekâ uygulamaları veya gelecekte sunulacak ajanlar için otomatik güvenlik garantisi oluşturmaz.</p>
<h2 id="data">Salt okunur erişim risksiz demek değil</h2>
<p>Bir hizmet para transferi yapamasa da finansal veriyi görebilir. Hesap türü, bakiye ve işlem kayıtları; alışveriş alışkanlığı, gelir-gider düzeni veya abonelikler hakkında hassas çıkarımlara imkân verir. Bu nedenle “para gönderemiyor” bilgisi, “paylaşılacak hassas veri yok” şeklinde yorumlanmamalı.</p>
<p>Hesap bağlamadan önce sağlayıcının gizlilik ve veri saklama açıklamalarını, konuşmaların veya bağlantı verisinin model geliştirmede kullanılıp kullanılmadığını ve bağlantı kesildiğinde geçmiş verilerin silinip silinmediğini kontrol edin. Hesap seçme ekranında tüm hesapları işaretlemek yerine gerçekten analiz edilmesi gereken hesapları seçin. Ortak veya iş hesabı kullanıyorsanız diğer hesap sahiplerinin yetki ve gizlilik beklentilerini de hesaba katın.</p>
<h2 id="checklist">Bağlamadan önce kontrol listesi</h2>
<ol><li><strong>Banka parolanızı ve doğrulama kodunuzu sohbet kutusuna yazmayın.</strong> Bağlantı gerekiyorsa bankanın veya yetkili bağlantı sağlayıcısının kendi kimlik doğrulama ekranını kullanın.</li><li><strong>Yetkiyi en aza indirin.</strong> Yalnızca gereken hesabı ve veri kapsamını seçin; erişim sürekli mi, geçici mi öğrenin.</li><li><strong>“Görüntüleme” ile “işlem yapma”yı ayrı doğrulayın.</strong> Bir ajan para taşıyabiliyorsa işlem onayı, limit ve alıcı doğrulaması bulunup bulunmadığını kontrol edin.</li><li><strong>İptali iki tarafta da arayın.</strong> Uygulamadaki bağlantıyı kaldırmakla banka veya bağlantı sağlayıcısındaki yetkiyi iptal etmek aynı akış olmayabilir.</li><li><strong>Hesap hareketlerini takip edin.</strong> Bildirimleri açın ve yeni bağlantıları ya da işlemleri düzenli inceleyin.</li></ol>
<h2 id="if-shared">Bilgileri yanlışlıkla paylaştıysanız</h2>
<p>Parola veya tek kullanımlık doğrulama kodu bir yapay zekâ sohbetine yazıldıysa, bunu yalnızca sohbeti silerek çözülmüş saymayın. İlgili bankanın resmî kanalından parolayı değiştirin, açık oturumları ve bağlı uygulama izinlerini gözden geçirin, şüpheli hareketleri kontrol edin ve gerekirse bankayla hemen iletişime geçin. Bank of America’nın güvenlik rehberi de yapay zekâ araçlarıyla oturum bilgisi paylaşmama, izinleri ve veri saklamayı anlama, şüphe halinde kimlik bilgilerini yenileyip işlemleri inceleme yönünde tavsiye veriyor.</p>
<p>Bir hesabı yapay zekâya bağlamanın faydası, verilerin tek yerde özetlenmesi veya tekrarlayan soruların kolaylaşması olabilir. Buna karşılık hesabın hangi veriyi hangi süreyle paylaştığı ve işlemleri kimin onayladığı net değilse kolaylık, gereğinden geniş erişim pahasına gelmemeli. Özellikle işlem yapabilen ajanlarda varsayılan ayar en geniş yetki değil, kullanıcı onayı ve düşük limit olmalı.</p>
<section class="quick-answer"><strong>Kısa cevap: Hesap bağlantısı varsa “ne görebilir?” ve “ne yapabilir?” sorularını ayrı ayrı sorun.</strong><p>Claude ve Gemini ile ilgili bu haberlerde anlatılan banka bağlantıları ABD’ye özgüdür. Türkiye’de bir özellik görürseniz ülke desteğini, bankanın koşullarını ve verilen izni ayrıca doğrulayın; parola veya SMS kodunu sohbet mesajı olarak göndermeyin.</p></section>
<section class="source-note"><h2>Kaynaklar</h2><ul><li><a href="{AP}" target="_blank" rel="noopener">Associated Press — AI can help manage your finances. Banks have concerns</a></li><li><a href="{CLAUDE}" target="_blank" rel="noopener">Anthropic Claude Help Center — Use Personal Finance in Claude</a></li><li><a href="{PLAID}" target="_blank" rel="noopener">Plaid — Gemini ve Google Wallet finans bağlantısı</a></li><li><a href="{BOA}" target="_blank" rel="noopener">Bank of America — Agentic AI güvenlik rehberi</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#two-access">Salt okunur ve işlem izni</a><a class="side-link" href="#data">Veri paylaşımı riski</a><a class="side-link" href="#checklist">Bağlantı kontrol listesi</a><a class="side-link" href="#if-shared">Bilgi paylaşıldıysa</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yapay-zeka/">Yapay zekâ haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")

from refresh_article_cover_art import refresh_covers
refresh_covers()
