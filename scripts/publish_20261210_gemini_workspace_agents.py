"""Generate Acartechs' sourced December 10, 2026 technology story."""
from html import escape
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "google-gemini-is-ajani-workspace-minis-2026"
TITLE = "Google Gemini iş ajanını Workspace’e taşıyor: erişim kademeli açılıyor"
DESCRIPTION = (
    "Gemini iş ajanı Gmail, Chat ve diğer Workspace uygulamalarına geliyor. "
    "Minis önizlemede; yeni ve mevcut müşteriler için erişim planlara göre farklı takvimlerde açılıyor."
)
PHOTO = "https://storage.googleapis.com/gweb-cloudblog-publish/images/GettyImages-2231487616.max-2600x2600.jpg"
PHOTO_PAGE = "https://workspace.google.com/blog/product-announcements/built-for-trust-and-control-new-ai-agent-protections-and-developer-tools-in-google-workspace"
WORKSPACE = "https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace?hl=en"
CLOUD = "https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent"
BETA = "https://knowledge.workspace.google.com/p/gemini-agent-beta"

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
<h1>{TITLE}</h1><p>{DESCRIPTION}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>5 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" style="height:auto;max-height:none" src="{PHOTO}" width="2600" height="1462" fetchpriority="high" alt="Bir ofiste bir çalışma arkadaşının dizüstü bilgisayar başındaki iki kişiyle konuştuğu ekip toplantısı"><figcaption>Fotoğraf: <a href="{PHOTO_PAGE}" rel="noopener">Google Workspace</a></figcaption></figure>
<div class="article-layout"><div class="article-text">
<p>Google, Gemini iş ajanını Gmail, Chat, Docs, Sheets ve Slides gibi Workspace uygulamalarına taşıyor. Şirketin 10 Aralık tarihli Workspace duyurusuna göre kullanıcılar, e-posta yanıtı taslağı hazırlama veya farklı mesaj dizilerindeki bilgileri bir tabloya toplama gibi çok adımlı işleri ajana devredebilecek. Dağıtım bugün başlasa da herkese aynı anda açılmıyor; erişim kullanılan Workspace planına ve hesabın yeni ya da mevcut olmasına göre değişiyor.</p>
<h2 id="neler-yapacak">Gemini hangi işleri üstlenebilecek?</h2>
<p>Google’ın örneğinde Gmail’in AI Inbox’ında önemli görülen bir müşteri iletisi, tek adımla Gemini’ye aktarılıyor. Ajan Drive’daki proje takvimini bulup yanıta bağlam ekleyebiliyor; e-postayı kullanıcı adına göndermeden önce taslağı incelemeye bırakıyor. Benzer biçimde, tedarikçilerle yazışmalardan Sheets’te bütçe tablosu veya proje mesajlarından Slides sunumu hazırlama senaryoları da duyuruda sıralanıyor.</p>
<p>Bu, her işin arka planda otomatik tamamlanacağı anlamına gelmiyor. Dışarıya e-posta gönderme gibi sonuç doğuran adımlarda kullanıcı onayı gerekiyor. Gemini, Workspace uygulamalarının yanı sıra Google’ın belirttiği bazı üçüncü taraf iş araçlarına da bağlanabiliyor; hangi bağlantıların kullanılabildiği ve ajanın hangi verilere erişeceği kurum yöneticisinin ayarlarına bağlı.</p>
<h2 id="minis">“Minis” ekipte ayrı kimlikle çalışacak</h2>
<p>Google, belirli bir işi veya sürekli tekrarlanan görevi üstlenmesi için “minis” adını verdiği uzman yardımcı ajanları da önizlemeye açıyor. İlk aşama ekip mini’leriyle başlıyor. Her ekip mini’sine ayrı bir Workspace hesabı ve e-posta adresi veriliyor; başlangıçta özel dosya, posta veya sohbetlere varsayılan erişimi bulunmuyor. Ekip, gereken klasörleri ya da yazışmaları ayrıca paylaşabiliyor.</p>
<p>Şirket yöneticileri yeni Gemini yönetim konsolundan ajanları, izinleri, kullanım ve harcamayı yönetebilecek. Google’a göre kurumsal hesaplarda çalışanların ekip mini’si oluşturma izni varsayılan olarak kapalı; yönetici bunu belirli gruplar için açabiliyor. Kişisel mini’ler ile Chat, Docs ve e-postada çok kullanıcılı iş birliği sonraki haftalarda dalgalar hâlinde sunulacak.</p>
<h2 id="kimler">Hangi Workspace planlarına ne zaman geliyor?</h2>
<p>Yeni self-servis Business Standard ve Business Plus müşterileri için Gemini ajanı Workspace uygulamalarında ve web ile mobildeki bağımsız deneyimde kademeli olarak açılıyor. Business Starter planında ise duyurulan ilk kapsam, web ve mobildeki bağımsız ajan; uygulama içi erişim bu plan için belirtilmiyor. Uygun Business ve Enterprise planlarını hâlihazırda kullanan kurumların dağıtımı önümüzdeki haftalara yayılacak. Google, daha erken erişim isteyen uygun müşterileri Gemini Beta programına yönlendiriyor.</p>
<p>İlk dağıtım Enterprise Starter, Google Workspace for Education ve kişisel Google One hesaplarını kapsamıyor. Bu nedenle “Gemini tüm kullanıcılara açıldı” demek doğru değil. Google’ın duyuruları Türkiye’de hangi hesapların hangi gün erişeceğini veya Türkçe desteğin kapsamını netleştirmiyor; küresel dağıtım ifadesi tek başına yerel hesabın erişime açıldığını göstermiyor. Kurum kullanıcıları uygunluğu yönetici konsolundan kontrol edebilir.</p>
<h2 id="kontrol">Kurumlar açılmadan önce neyi gözden geçirmeli?</h2>
<p>Bir ajana posta, Drive veya müşteri verisi bağlamadan önce kurumun hangi planı kullandığını, hangi grupların özelliği göreceğini ve dış iletişimde hangi onayların isteneceğini kontrol etmek gerekiyor. Ekip mini’sine yalnızca görevi için gereken dosya ve sohbetleri paylaşmak, erişimi belirli gruplarla sınırlamak ve kullanım kayıtlarını izlemek de yöneticinin elindeki temel kontroller arasında. Google’ın açıkladığı özellikler kurumsal yönetim seçeneklerini tarif ediyor; herhangi bir kurum için KVKK uyumluluğu ya da verinin Türkiye’de tutulacağı garantisini vermiyor.</p>
<p>Özetle yenilik, Gemini’nin yalnızca soruya yanıt veren bir sohbet penceresi olmaktan çıkıp Workspace içindeki iş akışlarını devralabilmesi. Ancak erişim kademeli, mini’ler önizlemede ve kritik dış işlemler kullanıcı onayına bağlı. Türkiye’deki hesapların açılış tarihi ise Google tarafından ayrıca belirtilmiş değil.</p>
<section class="source-note"><h2>Kaynaklar</h2><ul>
<li><a href="{WORKSPACE}" rel="noopener">Google Workspace Blog — Gemini ajanı ve minis duyurusu</a></li>
<li><a href="{CLOUD}" rel="noopener">Google Cloud Blog — Gemini ajanı, erişim ve yönetim ayrıntıları</a></li>
<li><a href="{BETA}" rel="noopener">Google Workspace Yardım — Gemini Beta programı</a></li>
</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#neler-yapacak">İş akışları</a><a class="side-link" href="#minis">Ekip mini’leri</a><a class="side-link" href="#kimler">Erişim planları</a><a class="side-link" href="#kontrol">Yönetici kontrolleri</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/yapay-zeka/">Diğer yapay zekâ haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Wrote", target / "index.html")
