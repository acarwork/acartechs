"""Publish two original, sourced technology reports for 25 Dec 2026."""
from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
ASSETS = PUBLIC / "assets" / "magazine"
DATE = "2026-12-25"
DATE_LABEL = "25 Aralık 2026"
DATE_ISO = "2026-12-25T20:47:21+03:00"
EDITOR = "Acartechs Editör"

ARTICLES = [
    {
        "slug": "google-deepmind-yapay-zeka-ajanlari-gercek-zamanli-guvenlik-denetimi",
        "category": "yapay-zeka", "category_label": "Yapay Zekâ",
        "title": "Google DeepMind, yapay zekâ ajanlarına işlem öncesi güvenlik denetimi getiriyor",
        "description": "Google DeepMind’ın yeni katmanı, ajanların komut, bağlantı ve dosya işlemlerini çalıştırmadan önce inceliyor. Sonuçlar erken testlere ait; kapsamı ve sınırları da önemli.",
        "image": "/assets/magazine/google-agent-security-oversight.svg",
        "alt": "Yapay zekâ ajanının komut ve bağlantılarını çalıştırmadan önce denetleyen güvenlik katmanını anlatan özgün Acartechs çizimi",
        "sources": [
            ("Google DeepMind — Bringing real-time security oversight to AI agents", "https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/"),
            ("Google DeepMind — Teknik makale: A stateful neuro-symbolic security oversight agent", "https://deepmind.google/documents/63/SecurityOversightAgent.pdf"),
        ],
        "toc": [("risk", "Ajanlarda yeni saldırı yüzeyi"), ("how", "Denetim nasıl çalışıyor?"), ("results", "Test sonuçları ne söylüyor?"), ("availability", "Kimler kullanabiliyor?")],
        "body": '''
<p><strong>Google DeepMind, yapay zekâ ajanlarının komut çalıştırma, web bağlantısı açma ve dosyalara erişme gibi eylemlerini gerçekleşmeden önce inceleyen bir güvenlik katmanını tanıttı. Sistem; sabit kuralları, güvenlik araçlarını ve gerektiğinde yapay zekâ değerlendirmesini birlikte kullanıyor. Şirket, bazı testlerde başarılı prompt injection girişimlerinin azaldığını bildiriyor; ancak sonuçlar erken değerlendirmelere ve belirli test düzeneklerine ait.</strong></p>
<p>Google DeepMind’ın 21 Aralık tarihli açıklaması, sohbet botlarından daha fazla yetkiye sahip ajanların karşılaştığı yeni bir riske odaklanıyor. Bir ajan web sayfası okuyabilir, depo içindeki kodu inceleyebilir veya komut çalıştırabilir. Bu içeriklerin içine gizlenmiş talimatlar, ajanı kullanıcının vermediği bir işlemi yapmaya ya da veriyi başka yere göndermeye yöneltebilir. Güvenlik katmanı bu nedenle yalnızca kullanıcının ilk isteğine veya ajanın son yanıtına değil, ara adımlardaki gerçek araç çağrılarına bakıyor.</p>
<h2 id="risk">Ajanlarda yeni saldırı yüzeyi</h2>
<p>Geleneksel bir sohbet yanıtı çoğunlukla metin üretir. Otonom ajan ise aynı görev içinde dosya okuyabilir, kod indirebilir, bir komut başlatabilir veya ağa istek gönderebilir. Zararlı bir yönerge sıradan görünen bir belgeye ya da kod deposuna saklanırsa, ajan bu metni kendi yetkileriyle uygulamaya kalkabilir. Bu saldırı türü genellikle dolaylı prompt injection olarak adlandırılıyor.</p>
<p>Tek başına izin listeleri bağlama göre karar vermekte yetersiz kalabilir; yalnızca bir dil modelinin verdiği güvenlik kararı da yanıltıcı içerikten etkilenebilir. Google’ın önerdiği yaklaşım, rutin ve açık işlemleri kodla denetlemek, belirsiz veya bağlama bağlı durumlarda seçici biçimde model değerlendirmesi kullanmak. Böylece her küçük işlem için kullanıcıdan onay istemek yerine riskli eylemlere odaklanılması hedefleniyor.</p>
<h2 id="how">Denetim nasıl çalışıyor?</h2>
<p>Google’ın teknik açıklamasına göre ajan bir araç çağrısı önerdiğinde sistem önce eylemi dosya okuma, diske yazma veya dış ağa bağlanma gibi daha küçük işlemlere ayırıyor. Ardından bu çağrıyı oturumdaki bağlamla karşılaştırıyor: hangi dosyalar açıldı, hangi kaynaklar güvenilir, kullanıcı neye izin verdi ve daha önce hangi işlem engellendi? Kurallar ve ortam kontrolleri açık vakaları ele alıyor; yalnızca çözülemeyen anlamsal sorular daha pahalı bir yapay zekâ değerlendirmesine taşınıyor.</p>
<p>Bir işlem güvenli görünüyorsa devam edebiliyor; riskli bir eylem engellenebiliyor veya kullanıcı onayı bekleyebiliyor. Şirket özellikle tanınmayan bir siteye veri gönderme ve kaydedilmemiş işi silme gibi yüksek etkili adımları örnek veriyor. Bu yaklaşım, bir ajanı her koşulda güvenli kılan bağımsız bir kalkan değil; hesap izinleri, yalıtım ve mevcut model güvenlikleriyle birlikte çalışan ek bir katman.</p>
<h2 id="results">Test sonuçları ne söylüyor?</h2>
<p>Google, Gray Swan AI değerlendirmesinde mevcut önlemlere bu katman eklendiğinde Gemini 3.8 Flash kullanan ajana yönelik başarılı prompt injection saldırılarının yaklaşık üçte bire indiğini bildiriyor. Şirketin kendi saldırı testinde, yalnızca yapay zekâ temelli bir izleyiciye kıyasla saldırıların dört kat daha seyrek geçtiğini; çok ajanlı kırmızı takım denemelerinde ise başarı oranının yarıya düştüğünü söylüyor. Google’ın canlı iç iş akışlarında eylemlerin yaklaşık yüzde 99’u kesintiye uğramadan geçiyor.</p>
<p>Bu sayılar farklı testleri ve karşılaştırma tabanlarını anlatıyor; tek bir ortak ölçüm gibi okunmamalı. Sonuçlar Google’ın teknik yazısı ve makalesinde raporlanmış olsa da bağımsız, farklı ürünleri kapsayan uzun dönemli bir güvenlik sertifikası anlamına gelmiyor. Şirket de hiçbir korumanın bütün saldırıları engelleyemeyeceğini ve çalışmanın sürdüğünü belirtiyor.</p>
<h2 id="availability">Kimler kullanabiliyor?</h2>
<p>Google’a göre koruma, şirket içindeki geliştirici işlemlerinin on milyonlarcasında kullanılıyor. Dış kullanıma açılan ilk dağıtım ise Google Antigravity’nin Auto modunda ve Gemini uygulamasındaki kod çalıştırma tarafında başladı; ilk aşamada komut yürütme ve web bağlantısı gibi eylemler kapsanıyor. Duyuru, özelliğin bütün Gemini kullanıcılarına veya her tür ajan işlemine aynı anda geldiğini söylemiyor. Hesabınızda görünmüyorsa, bu tek başına arıza olduğu anlamına gelmez; dağıtım kademeli yapılıyor.</p>
<p>Ajan kullanan kişiler ve ekipler için temel önlem değişmiyor: modele yalnızca görev için gereken dosya, hesap ve ağ izinlerini verin; hassas bilgileri bilinmeyen sayfalara göndermeyi onaylamayın; önemli dosyaları sürüm kontrolünde veya yedekte tutun. Bir güvenlik katmanının varlığı, bu kontrolleri devreden çıkarmak için gerekçe değil.</p>
<section class="quick-answer"><strong>Kısa cevap: Google DeepMind, ajanların araç çağrılarını eylem gerçekleşmeden önce inceleyen hibrit bir denetim katmanını sınırlı dağıtımla kullanıma açtı.</strong><p>Google’ın açıkladığı azalma oranları belirli test koşullarına aittir. Bu özellik tüm saldırıları durdurduğu veya her kullanıcıya açıldığı anlamına gelmiyor.</p></section>
''',
    },
    {
        "slug": "supre-cevrimici-odeme-kart-bilgileri-skimmer-saldirisi",
        "category": "teknoloji", "category_label": "Teknoloji",
        "title": "Supré’nin çevrimiçi mağazasında altı hafta süren kart bilgisi hırsızlığı ortaya çıktı",
        "description": "Avustralyalı moda markası Supré, 10 Kasım–24 Aralık arasında çevrimiçi ödeme yapan 32 binden fazla müşterinin bilgilerinin ele geçirilmiş olabileceğini açıkladı. Saldırıda sahte ödeme penceresi kullanıldı.",
        "image": "/assets/magazine/supre-checkout-skimming.svg",
        "alt": "Gerçek ödeme formunun üzerine yerleştirilen sahte kart giriş penceresini anlatan özgün Acartechs siber güvenlik çizimi",
        "sources": [
            ("ABC News — Supré customers' card details stolen in six-week mass skimming attack", "https://www.abc.net.au/news/2026-12-24/supre-card-details-skimming-attack/107535746"),
            ("The Guardian — Supré apologises to 32,000 online shoppers", "https://www.theguardian.com/australia-news/2026/dec/25/supre-apologises-to-32000-online-shoppers-after-hackers-stole-credit-card-details-over-six-weeks"),
        ],
        "toc": [("timeline", "Ne oldu, hangi tarihler etkileniyor?"), ("method", "Sahte ödeme penceresi nasıl çalıştı?"), ("company", "Şirket ne yaptı?"), ("check", "Alışveriş yapanlar ne yapmalı?")],
        "body": '''
<p><strong>Avustralyalı moda perakendecisi Supré, çevrimiçi mağazasında 10 Kasım ile 24 Aralık arasında alışveriş yapan 32 binden fazla müşterinin ödeme ve kişisel bilgilerinin yetkisiz kişilerce ele geçirilmiş olabileceğini bildirdi. Araştırmacıların incelediği saldırıda, gerçek ödeme formunun üstüne benzeyen ikinci bir pencere kondu; müşteri kart bilgilerini burada yeniden yazınca veriler saldırganlara iletildi.</strong></p>
<p>ABC News’ün 24 Aralık’ta yayımlayıp 25 Aralık’ta güncellediği habere göre saldırı, bağımsız araştırmacıların tespitinin ardından Supré tarafından durduruldu. The Guardian, şirket açıklamasına dayanarak doğrudan bilgilendirilen müşteri sayısını 32.462 olarak aktardı. Bu sayı, şirketin potansiyel olarak etkilendiğini söylediği kullanıcıları ifade ediyor; her bir müşterinin kartında kötüye kullanım gerçekleştiğini göstermiyor.</p>
<h2 id="timeline">Ne oldu, hangi tarihler etkileniyor?</h2>
<p>Supré’nin çevrimiçi ödeme akışındaki kötü amaçlı kodun 10 Kasım’dan 24 Aralık’a kadar veri topladığı bildirildi. ABC’nin görüştüğü güvenlik uzmanlarının analizinde kart numarası, son kullanma tarihi ve güvenlik kodunun yanı sıra ad, e-posta, telefon ve posta adresi gibi bilgilerin de toplandığı belirtildi. Verilen tarihler yalnızca Supré’nin Avustralya çevrimiçi mağazasındaki ilgili ödeme akışı için geçerli; bu olay başka markaların veya bütün internet alışverişlerinin etkilendiğini göstermiyor.</p>
<h2 id="method">Sahte ödeme penceresi nasıl çalıştı?</h2>
<p>Bu saldırı türü, çevrimiçi ödeme sayfasına eklenen kart veri hırsızlığı kodu (skimmer) olarak biliniyor. ABC’nin aktardığı teknik incelemeye göre saldırganlar Supré’nin altyapısını doğrudan ele geçirmek yerine, sitede çalışan üçüncü taraf bir web izleme aracından yararlandı. Kod, gerçek kart alanlarını gizleyip onların üstüne kopya alanlar yerleştirdi. Kullanıcı bilgileri girdikten sonra sahte pencere kayboldu ve gerçek ödeme adımı tekrar göründü; işlem ikinci kez istenince bazı müşteriler bunu sıradan bir site hatası sanmış olabilir.</p>
<p>Bu ayrım önemli: olay “müşteri ödeme sırasında sahte forma bilgi girdi” diye özetlenebilir; ama haber, Supré’nin bütün müşteri veri tabanının veya tüm kullanıcı hesaplarının ele geçirildiğini söylemiyor. ABC’nin uzmanlarla yaptığı inceleme, söz konusu ödeme formunda toplanan alanlara odaklanıyor.</p>
<h2 id="company">Şirket ne yaptı?</h2>
<p>Supré, sorunun ardından ilgili üçüncü taraf izleme aracını devre dışı bıraktığını, potansiyel olarak etkilenen müşterilere ulaştığını ve Avustralya’daki bilgi güvenliği kurumlarını bilgilendirdiğini söyledi. Şirketin açıklamasına göre hem iç ekipleri hem bağımsız uzmanlar sitenin yeniden güvenli çalıştığını kontrol etti. Bu, şirketin mevcut duruma ilişkin beyanıdır; geçmiş dönemde toplanan bilgilerin kullanılıp kullanılmadığını veya her bir müşteri için bir dolandırıcılık işlemi yapıldığını tek başına kanıtlamaz.</p>
<p>ABC, aynı ödeme hırsızlığı kampanyasının başka çevrimiçi mağazalarda da görüldüğünü bildiren Sansec araştırmasına değiniyor. Ancak bu bağlantı, adı geçen tüm sitelerin Supré olayında kullanılan aynı kodla veya aynı yöntemle etkilendiği anlamına gelmiyor. Her vaka için ayrı teknik kanıt gerekiyor.</p>
<h2 id="check">Supré’den alışveriş yapanlar ne yapmalı?</h2>
<p>Belirtilen tarihlerde Supré’nin çevrimiçi mağazasından alışveriş yaptıysanız, önce markadan gelen bildirimi kontrol edin. Ardından kart hareketlerini ve bankanızdan gelen işlem uyarılarını gözden geçirin. Tanımadığınız bir işlem varsa kartın arkasındaki veya bankanın resmî uygulamasındaki iletişim kanalından bankaya ulaşın; kartı yenileme veya işlemi itiraz etme adımlarını bankanızla netleştirin. Bir bildirim beklediğiniz hâlde gelmediyse, şüpheli bir durum gördüğünüzde bankayı aramak için bildirimi beklemeyin.</p>
<p>Olaydan sonra “hesabınızı korumak için tıklayın” diyen mesajlara karşı da dikkatli olun. E-posta veya SMS içindeki bağlantıdan parola, kart numarası ya da tek kullanımlık kod girmek yerine markanın adresini kendiniz yazın ve bankanın resmî kanalını kullanın. ABC’nin haberinde Apple Pay, Google Pay veya PayPal kullananların aynı biçimde etkilenmiş olduğuna dair bulgu aktarılmıyor; bu, tüm dijital cüzdanların her koşulda risk dışı olduğu şeklinde genellenmemeli.</p>
<p>Supré Türkiye’de yaygın bir perakende hizmeti değil; dolayısıyla olayın doğrudan etkisi, belirtilen dönemde bu markanın Avustralya çevrimiçi mağazasını kullanmış olabilecek kişilerle sınırlı. Buna karşın vaka, alışveriş sitesinin bilinen ve çalışan ödeme sayfasında bile üçüncü taraf bir betiğin ödeme alanını değiştirebileceğini gösteren somut bir örnek.</p>
<section class="quick-answer"><strong>Kısa cevap: Supré, çevrimiçi ödeme sayfasındaki sahte kart formunun 10 Kasım–24 Aralık arasında veri toplamış olabileceğini ve 32 binden fazla müşteriyi bilgilendirdiğini açıkladı.</strong><p>Supré’den o tarihlerde alışveriş yaptıysanız kart hareketlerinizi izleyin; şüpheli işlem veya bildirim varsa markanın ya da bankanızın resmî kanalıyla görüşün.</p></section>
''',
    },
]

home = (PUBLIC / "index.html").read_text("utf-8")
head_template = home[:home.index("<main")]
footer = home[home.index("<footer"):]

def cover(title: str, kicker: str, illustration: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" role="img" aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">Acartechs için konuya özel özgün vektör haber kapağı.</desc><defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#071426"/><stop offset="1" stop-color="#123d59"/></linearGradient><pattern id="grid" width="72" height="72" patternUnits="userSpaceOnUse"><path d="M72 0H0V72" fill="none" stroke="#b4ddff" stroke-opacity=".07"/></pattern><linearGradient id="mint" x2="1"><stop stop-color="#40d7bf"/><stop offset="1" stop-color="#76aeea"/></linearGradient></defs><rect width="1600" height="900" fill="url(#bg)"/><rect width="1600" height="900" fill="url(#grid)"/><rect x="90" y="85" width="12" height="68" rx="6" fill="#43d9bd"/><text x="130" y="130" fill="#a9d9f8" font-family="Arial,sans-serif" font-size="25" font-weight="700" letter-spacing="4">{escape(kicker)}</text><text x="95" y="235" fill="#f5f9ff" font-family="Arial,sans-serif" font-size="46" font-weight="700">ACARTECHS · HABER ANALİZİ</text>{illustration}<text x="95" y="780" fill="#f5f9ff" font-family="Arial,sans-serif" font-size="38" font-weight="700">{escape(title[:70])}</text><text x="98" y="835" fill="#a8c4dc" font-family="Arial,sans-serif" font-size="23">25 ARALIK 2026</text></svg>'''

ART = {
    "google-deepmind-yapay-zeka-ajanlari-gercek-zamanli-guvenlik-denetimi": '''<rect x="105" y="350" width="500" height="300" rx="25" fill="#102944" stroke="#3679a3" stroke-width="4"/><text x="145" y="410" fill="#83d8cd" font-family="Arial" font-size="25" font-weight="700">AJAN EYLEMİ</text><rect x="150" y="455" width="405" height="42" rx="12" fill="#1d4662"/><rect x="150" y="520" width="330" height="42" rx="12" fill="#1d4662"/><rect x="150" y="585" width="375" height="22" rx="11" fill="#2b5a72"/><path d="M635 500h145" stroke="url(#mint)" stroke-width="12" stroke-linecap="round"/><path d="m746 465 45 35-45 35" fill="none" stroke="#55dcc6" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="M955 330 1120 400v130c0 120-85 180-165 215-80-35-165-95-165-215V400z" fill="#102d49" stroke="url(#mint)" stroke-width="11"/><path d="m880 520 55 54 115-132" fill="none" stroke="#70e2ca" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><rect x="1200" y="390" width="280" height="230" rx="22" fill="#102944" stroke="#3679a3" stroke-width="4"/><text x="1235" y="445" fill="#def1ff" font-family="Arial" font-size="24" font-weight="700">KARAR</text><rect x="1235" y="475" width="190" height="38" rx="19" fill="#163d57"/><text x="1260" y="502" fill="#75e1cd" font-family="Arial" font-size="20" font-weight="700">İZİN</text><rect x="1235" y="535" width="190" height="38" rx="19" fill="#163d57"/><text x="1260" y="562" fill="#8fc9ee" font-family="Arial" font-size="20" font-weight="700">SOR / DURDUR</text>''',
    "supre-cevrimici-odeme-kart-bilgileri-skimmer-saldirisi": '''<rect x="130" y="335" width="560" height="325" rx="28" fill="#102944" stroke="#3b85aa" stroke-width="4"/><rect x="165" y="375" width="490" height="52" rx="14" fill="#193d58"/><circle cx="195" cy="401" r="9" fill="#54dcc5"/><rect x="228" y="390" width="210" height="22" rx="11" fill="#34617a"/><text x="170" y="475" fill="#dceeff" font-family="Arial" font-size="23" font-weight="700">KART BİLGİLERİ</text><rect x="170" y="500" width="450" height="45" rx="12" fill="#f0f6fc"/><rect x="170" y="565" width="210" height="45" rx="12" fill="#f0f6fc"/><rect x="400" y="565" width="220" height="45" rx="12" fill="#f0f6fc"/><rect x="225" y="480" width="470" height="220" rx="20" fill="none" stroke="#ff7c84" stroke-width="6" stroke-dasharray="15 13"/><circle cx="690" cy="485" r="36" fill="#7b2538" stroke="#ff9ca5" stroke-width="4"/><path d="m677 472 26 26m0-26-26 26" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M760 500h130" stroke="#73c9dc" stroke-width="12" stroke-linecap="round"/><path d="m862 465 45 35-45 35" fill="none" stroke="#73c9dc" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><rect x="960" y="385" width="370" height="240" rx="27" fill="#102944" stroke="#52d9c1" stroke-width="5"/><text x="1002" y="445" fill="#9fd9ef" font-family="Arial" font-size="24" font-weight="700">GERÇEK ÖDEME SAYFASI</text><rect x="1005" y="480" width="280" height="35" rx="17" fill="#1d4662"/><rect x="1005" y="535" width="230" height="35" rx="17" fill="#1d4662"/><path d="m1375 500 65 65 115-140" fill="none" stroke="#66dfc5" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/><text x="965" y="700" fill="#b9d0e1" font-family="Arial" font-size="23">Sahte pencere → ödeme verisi riski</text>''',
}

for item in ARTICLES:
    slug, title, description, image = item["slug"], item["title"], item["description"], item["image"]
    (ASSETS / Path(image).name).write_text(cover(title, item["category_label"].upper(), ART[slug]), "utf-8")
    head = head_template
    for pattern, value in {
        r"<title>.*?</title>": f"<title>{escape(title)} · Acartechs</title>",
        r'<meta name="description" content="[^"]*">': f'<meta name="description" content="{escape(description, quote=True)}">',
        r'<link rel="canonical"[^>]+>': f'<link rel="canonical" href="https://acartechs.com/{slug}/">',
        r'<meta property="og:type" content="[^"]*">': '<meta property="og:type" content="article">',
        r'<meta property="og:url" content="[^"]*">': f'<meta property="og:url" content="https://acartechs.com/{slug}/">',
        r'<meta property="og:title" content="[^"]*">': f'<meta property="og:title" content="{escape(title, quote=True)} · Acartechs">',
        r'<meta property="og:description" content="[^"]*">': f'<meta property="og:description" content="{escape(description, quote=True)}">',
        r'<meta property="og:image" content="[^"]*">': f'<meta property="og:image" content="https://acartechs.com{image}">',
    }.items():
        head = re.sub(pattern, value, head, count=1, flags=re.S)
    head = head.replace(' class="active"', "")
    schema = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": title, "description": description,
              "mainEntityOfPage": f"https://acartechs.com/{slug}/", "image": f"https://acartechs.com{image}",
              "inLanguage": "tr-TR", "author": {"@type": "Organization", "name": EDITOR, "url": "https://acartechs.com/yazar/acartechs-editor/"},
              "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"}, "datePublished": DATE_ISO}
    head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")
    links = "".join(f'<li><a href="{escape(url, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a></li>' for label, url in item["sources"])
    toc = "".join(f'<a class="side-link" href="#{ident}">{escape(label)}</a>' for ident, label in item["toc"])
    body = f'''<main tabindex="-1" id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/{item['category']}/">{escape(item['category_label'])}</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/{item['category']}/">{escape(item['category_label'])}</a><time datetime="{DATE_ISO}">{DATE_LABEL}</time></div><h1>{escape(title)}</h1><p>{escape(description)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">{EDITOR}</a><span>6 dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{image}" width="1600" height="900" fetchpriority="high" alt="{escape(item['alt'], quote=True)}"></figure><div class="article-layout"><div class="article-text">{item['body']}<section class="source-note"><h2>Kaynaklar</h2><ul>{links}</ul></section></div><aside><section class="side-panel"><h2>Bu haberde</h2>{toc}</section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/{item['category']}/">{escape(item['category_label'])} haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    target = PUBLIC / slug
    target.mkdir(parents=True, exist_ok=True)
    (target / "index.html").write_text(head + body + footer, "utf-8")
    print("Wrote", target / "index.html")

# Make sitemap additions repeatable.
sitemap = PUBLIC / "wp-sitemap.xml"
if sitemap.exists():
    xml = sitemap.read_text("utf-8")
    for item in ARTICLES:
        url = f"https://acartechs.com/{item['slug']}/"
        if url not in xml:
            xml = xml.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
    sitemap.write_text(xml, "utf-8")
from refresh_article_cover_art import refresh_covers
refresh_covers()
print("Published two article pages with topic-specific editorial covers; sitemap entries ensured.")
