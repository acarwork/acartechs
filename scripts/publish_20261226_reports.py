"""Publish two original, source-linked technology reports for Dec 26, 2026."""
from html import escape
from pathlib import Path
import json
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
ASSETS = PUBLIC / "assets" / "magazine"
DATE = "2026-12-26"
DATE_LABEL = "26 Aralık 2026"
EDITOR = "Acartechs Editör"

JAPAN_URL = "https://www.digital.go.jp/en/press/20261225_01"
JAPAN_FAQ = "https://www.digital.go.jp/en/press/20261225_01/FAQ"
NASA_URL = "https://www.nasa.gov/blogs/spacestation/2026/12/24/nasa-updates-spacewalk-dates-to-replace-space-station-pump-module/"
NASA_FIRST = "https://www.nasa.gov/blogs/spacestation/2026/12/24/astronauts-complete-first-spacewalk-for-thermal-repairs/"

ARTICLES = [
    {
        "slug": "japonya-mynaportal-basvurularinda-kisisel-veri-sizintisi-ihtimali",
        "category": "teknoloji", "category_label": "Teknoloji",
        "title": "Japonya’nın e-Devlet başvurularında veri sızıntısı ihtimali: 300 bin kayıt inceleniyor",
        "description": "Japonya Dijital Ajansı, Mynaportal üzerinden kullanılan bazı başvuru sistemlerine yetkisiz erişim tespit edildiğini açıkladı. Yaklaşık 300 bin başvuruyla ilişkili veriler inceleniyor; kurum kimlerin etkilendiğini henüz kesinleştirmedi.",
        "image": "/assets/magazine/japan-mynaportal-incident-diagram.png",
        "alt": "Japonya Dijital Ajansı’nın Mynaportal başvuru sistemlerine yetkisiz erişim olayını açıklayan resmî sistem şeması",
        "caption": f'<figcaption>Şema: <a href="{JAPAN_URL}" target="_blank" rel="noopener">Japonya Dijital Ajansı</a> · Görsel değiştirilmeden kullanılmıştır.</figcaption>',
        "image_url": "https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_images/2011e92f-55da-46b2-8112-cadf59f8eb81/7a997b1d/20261225_01.png",
        "sources": [
            ("Japonya Dijital Ajansı — olay açıklaması (25 Aralık 2026)", JAPAN_URL),
            ("Japonya Dijital Ajansı — sık sorulan sorular", JAPAN_FAQ),
            ("Japonya Dijital Ajansı — telif ve kamu verisi politikası", "https://www.digital.go.jp/en/copyright-policy"),
        ],
        "body": '''
<p><strong>Japonya Dijital Ajansı, Mynaportal üzerinden erişilen bazı çevrimiçi başvuru sistemlerinde yetkisiz erişim saptandığını ve kişisel verilerin dışarı sızmış olabileceğini açıkladı. Kurumun 25 Aralık tarihli duyurusunda yaklaşık 300 bin başvuruya ilişkin ad ve adres gibi bilgilerin, 9 bin kişiye ait My Number numarasının ve 11 bin başvuruya ait banka hesap numarasının risk altında olabileceği belirtiliyor. Soruşturma sürüyor; etkilenen kişilerin kim olduğu henüz kesinleşmedi.</strong></p>
<p>Ajans, ilk olarak 19 Aralık’ta bir başvuru sisteminde birden fazla hata fark edildiğini, inceleme sonucunda yetkisiz erişim bulgularına ulaştığını ve aynı gün ilgili çevrimiçi hizmetleri tedbir amacıyla durdurduğunu bildirdi. Açıklanan rakamlar nihai değil: kurum, e-posta ve telefon bilgilerinin sayımının sürdüğünü, toplamın araştırma ilerledikçe değişebileceğini söylüyor.</p>
<h2 id="what-is-affected">Hangi bilgilerden söz ediliyor?</h2>
<p>Duyuru, özellikle tamamlanmadan yarıda bırakılmış başvurularla ilişkili verileri tarif ediyor. Ad, adres, e-posta ve telefon bilgisinin yanı sıra bazı kayıtlarda My Number ve başvuru sırasında girilmiş banka hesap numarası bulunabileceği belirtiliyor. Buradaki “yaklaşık 300 bin”, her bilgi türü için ayrı 300 bin kişi olduğu anlamına gelmiyor; ajans bunu toplam kayıtlar ve alt kümeler üzerinden açıklıyor.</p>
<p>Önemli bir sınır da şu: kurum, hesap bakiyelerinin sızmadığını belirtiyor. Soruşturmanın bu aşamasında kişisel bilgilerin ikinci bir zarara yol açacak biçimde kullanıldığı da doğrulanmış değil. Bu, risk bulunmadığı anlamına gelmez; yalnızca ajansın 25 Aralık açıklamasında doğrulanmış kötüye kullanım bildirmediğini gösterir.</p>
<h2 id="not-card-breach">Bu, My Number Card altyapısının ele geçirildiği anlamına mı geliyor?</h2>
<p>Hayır. Ajansın yayımladığı SSS, olayın My Number Card’ın güvenliğini sağlayan mekanizmanın veya kamuya açık kişisel doğrulama altyapısının ihlal edildiği anlamına gelmediğini özellikle ayırıyor. Sorun, Mynaportal ile kullanılan belirli çevrimiçi başvuru ve şirket kuruluşu tek durak hizmetleriyle ilgili. Bu ayrım, “ulusal kimlik sistemi tamamen kırıldı” gibi kapsamı aşan başlıklardan kaçınmayı gerektiriyor.</p>
<p>Etkilenen hizmetler arasında taşınma başvuruları, bazı pasaport ve ehliyet işlemleri, kamu ödemesi hesabı kaydı ve şirket kuruluşu tek durak hizmetleri sayılıyor. Kurum, askı devam ederken işlemlerin ilgili yerel idarelere veya posta yoluyla yapılmasını öneriyor. Daha önce gönderilen başvurunun durumu Mynaportal’da görünmüyorsa başvuru yapılan kuruma danışılmasını istiyor; özellikle son başvuru tarihi yaklaşanlar için bu pratik bir ayrıntı.</p>
<h2 id="phishing">Kullanıcılar şimdi ne yapmalı?</h2>
<p>Ajans, etkilenmiş olabilecek kişileri belirleyip sırayla bilgilendirmeyi planlıyor. Resmî duyuruya göre belirli bir bildirim tarihi henüz verilmiş değil. Bu nedenle kendisini kurum çalışanı olarak tanıtan bir e-posta, telefon veya SMS’teki bağlantıya doğrudan basmak yerine, hizmetin bilinen resmî adresini tarayıcıya kendiniz yazın ve duyuruları oradan kontrol edin.</p>
<ul><li>Beklenmedik mesajlardaki bağlantıları ve ekleri açmayın; mesajı gönderen numara veya adresin kuruma ait olduğunu tek başına kanıt saymayın.</li><li>Ajans, e-posta veya telefonla parola ya da kredi kartı bilgisi istemeyeceğini belirtiyor. Bu tür bir talep gelirse bilgi vermeyin.</li><li>Son tarihi yaklaşan bir başvurunun teyidi gerekiyorsa mesajdaki numarayı değil, başvurunun yapıldığı yerel kurumun resmî iletişim kanalını kullanın.</li><li>Yalnızca genel duyuruyu okuduğunuz için My Number numaranızı paylaşmayın; ajans kimlerin etkilendiğini belirleyip ayrıca bildireceğini söylüyor.</li></ul>
<h2 id="service-restoration">Hizmetler ne zaman açılacak?</h2>
<p>Japonya Dijital Ajansı, soruşturmayı ve zarar önleme çalışmalarını sürdürdüğünü, hizmetleri Ocak 2027 içinde mümkün olan en kısa sürede geri getirmeyi hedeflediğini açıkladı. Bu bir kesin açılış tarihi değil. Takvim ve etkilenen kişiler hakkındaki ayrıntılar değişebileceğinden, son durum için ajansın olay sayfası ve SSS’si esas alınmalı.</p>
<section class="quick-answer"><strong>Kısa cevap: Japonya’da Mynaportal üzerinden kullanılan bazı başvuru servislerinde yetkisiz erişim saptandı; yaklaşık 300 bin kayıtla ilgili olası sızıntı araştırılıyor.</strong><p>Ajans henüz kimin etkilendiğini netleştirmedi ve doğrulanmış ikincil kötüye kullanım bildirmedi. Kurum, sahte bildirimlere karşı dikkatli olunmasını ve başvuru takibi için yerel idareyle resmî kanaldan iletişim kurulmasını öneriyor.</p></section>
''',
    },
    {
        "slug": "iss-sogutma-pompasi-ikinci-uzay-yuruyusu-27-aralik",
        "category": "teknoloji", "category_label": "Teknoloji",
        "title": "ISS’in soğutma pompası için ikinci uzay yürüyüşü 27 Aralık’ta planlandı",
        "description": "NASA, Uluslararası Uzay İstasyonu’nun arızalı soğutma pompasını değiştirme çalışmalarının ikinci uzay yürüyüşüyle 27 Aralık’ta sürmesini planlıyor. İlk yürüyüşte sıkışan bir bağlantı aparatı için ekipler yeni işlem hazırlıyor.",
        "image": "/assets/magazine/iss-thermal-pump-spacewalk.jpg",
        "alt": "NASA astronotu Anil Menon’un Uluslararası Uzay İstasyonu dışında yaptığı uzay yürüyüşünden gerçek fotoğraf",
        "caption": f'<figcaption>Fotoğraf: <a href="{NASA_FIRST}" target="_blank" rel="noopener">NASA</a> · Anil Menon, 24 Aralık 2026 uzay yürüyüşü.</figcaption>',
        "image_url": "https://www.nasa.gov/wp-content/uploads/2026/12/blog-menon-useva-102-122426.jpg",
        "sources": [
            ("NASA — ikinci uzay yürüyüşünün tarihi ve pompa planı", NASA_URL),
            ("NASA — ilk uzay yürüyüşünün sonuçları", NASA_FIRST),
            ("NASA — görsel kullanım rehberi", "https://www.nasa.gov/nasa-brand-center/images-and-media/"),
        ],
        "body": '''
<p><strong>NASA, Uluslararası Uzay İstasyonu’ndaki (ISS) arızalı dış soğutma pompasını değiştirme çalışmalarının ikinci uzay yürüyüşüyle 27 Aralık Pazar günü sürmesini planlıyor. 24 Aralık’taki ilk yürüyüşte astronotlar dört hızlı bağlantılı sıvı hattının ikisini ayırabildi; bir hattın üzerindeki sıkışmış konumlandırma aparatı ilerlemeyi durdurdu. NASA, astronotların güvende olduğunu ve istasyonun diğer soğutma döngüsünün normal çalıştığını bildiriyor.</strong></p>
<p>İstasyonun dış soğutma döngüleri, sistemlerden ısıyı uzaklaştırmaya yardımcı oluyor. NASA’nın açıklamasına göre 21 Aralık’ta döngülerden biri beklenmedik biçimde kapandı. Ekip, arızalı pompayı değiştirmek için istasyonda bulunan yedek parçayı kullanmayı planlıyor. Kurumun 24 Aralık tarihli güncellemesi, ikinci yürüyüş için “en erken” 27 Aralık ifadesini kullanıyor; bu nedenle takvim operasyonun kesin olarak gerçekleştiği anlamına gelmiyor.</p>
<h2 id="first-spacewalk">İlk yürüyüşte ne yapıldı?</h2>
<p>NASA astronotları Anil Menon ve Kanada Uzay Ajansı astronotu Joshua Kutryk, 24 Aralık’ta 6 saat 20 dakika süren yürüyüşte arızalı pompa modülünün dört hızlı bağlantılı sıvı hattından ikisini söktü. Ayrıca beş elektrik bağlantısının üçünü ayırdı, arızalı ve yedek modül üzerindeki bazı cıvataları gevşetti ve modülün taşınmasına yardım edecek bir tutma çubuğunu konumlandırdı.</p>
<p>Ancak bir sonraki sıvı hattına geçmek için çıkarılması gereken spool positioning device adlı hizalama aparatı sıkıştı. NASA, yerdeki mühendislerin astronotların çektiği görüntülerden yararlanarak bu parçayı güvenli biçimde sökmeye yönelik yeni bir işlem hazırladığını söylüyor. Bu teknik engel, ekibin başarısız olduğu anlamına gelmiyor; sonraki adım için prosedürün yeniden değerlendirilmesine yol açtı.</p>
<h2 id="next-steps">27 Aralık yürüyüşünde hangi adımlar var?</h2>
<p>NASA’nın planına göre Menon ve Kutryk önce kalan iki sıvı hattını ayırmayı ve arızalı pompayı geçici depolama konumuna taşımayı deneyecek. Ardından istasyonda bulunan yedek pompanın yerine alınması, cıvatalarla sabitlenmesi ve sıvı hatları ile elektrik kablolarının bağlanması hedefleniyor. Ajans, gerektiğinde kalan işleri tamamlamak için üçüncü bir yürüyüşü de olası seçenek olarak tutuyor.</p>
<p>Programın başarısı sadece parçayı yerinden çıkarmaya bağlı değil. Soğutma sistemindeki hatların ve elektrik bağlantılarının yeniden kurulması, yedek modülün sabitlenmesi ve sistem durumunun doğrulanması da işin parçası. NASA, planın operasyon sırasında elde edilen bilgilere göre değişebileceğini belirtiyor; bu nedenle her adımın tamamlanmış olduğunu önceden varsaymamak gerekir.</p>
<h2 id="crew-and-station">İstasyonda acil durum var mı?</h2>
<p>NASA’nın 21 Aralık açıklaması, mürettebatın güvende olduğunu ve istasyonun Loop A adlı ikinci dış soğutma döngüsünün normal çalıştığını söylüyor. Kontrol ekipleri, arızalı döngü kapatılırken yaşam destek sistemleri, kritik elektrik altyapısı ve bilimsel donanımı önceliklendirdi. Bu bilgiler, arızanın teknik önemini azaltmaz; ancak “astronotlar tehlikede” gibi ajansın bildirmediği bir sonucu da desteklemez.</p>
<p>İki dış döngünün de çalışması, istasyon operasyonları için yedeklilik sağlar. Bu nedenle görev, yalnızca arızalı parçanın değiştirilmesi değil, istasyonun ısı kontrol sisteminde normal çalışma ve yedekliliğin geri kazanılması bakımından da önemli. NASA, ikinci yürüyüşün canlı yayın ayrıntılarını yaklaşan operasyon öncesinde paylaşacağını belirtiyor.</p>
<h2 id="what-to-watch">Gelişme nasıl takip edilmeli?</h2>
<p>NASA’nın görev günlüğü, yürüyüşün tarihini, başlangıç saatini ve operasyon sonrasındaki durumu güncelleyebilir. 27 Aralık için verilen tarih “en erken” plan niteliğinde olduğu için hava, araç veya prosedür gereksinimleri takvimi değiştirebilir. Haber, NASA’nın resmî açıklamasındaki bilgilerle sınırlıdır; görev tamamlandıktan sonra gerçekleşen işler ayrı bir güncelleme gerektirir.</p>
<section class="quick-answer"><strong>Kısa cevap: NASA, ISS’in arızalı soğutma pompasını değiştirmek için ikinci uzay yürüyüşünü 27 Aralık’ta yapmayı planlıyor.</strong><p>İlk yürüyüşte iki sıvı hattı ayrıldı; sıkışan bir aparat için yeni prosedür hazırlanıyor. Mürettebat güvende ve diğer soğutma döngüsü normal çalışıyor; 27 Aralık tarihi kesin tamamlanma değil, planlanan en erken tarih.</p></section>
''',
    },
]


def fetch_image(url: str, target: Path) -> None:
    request = urllib.request.Request(url, headers={"User-Agent": "Acartechs editorial image attribution contact: editor@acartechs.com"})
    with urllib.request.urlopen(request, timeout=45) as response:
        data = response.read()
        content_type = response.headers.get("Content-Type", "")
    if not content_type.lower().startswith("image/") or len(data) < 10000:
        raise RuntimeError(f"Official image fetch did not return an image: {url} ({content_type}, {len(data)} bytes)")
    target.write_bytes(data)


home = (PUBLIC / "index.html").read_text("utf-8")
head_template = home[:home.index("<main")]
footer = home[home.index("<footer"):]

for item in ARTICLES:
    slug, title, description, image = item["slug"], item["title"], item["description"], item["image"]
    asset = ASSETS / Path(image).name
    fetch_image(item["image_url"], asset)
    head = head_template
    replacements = {
        r"<title>.*?</title>": f"<title>{escape(title)} · Acartechs</title>",
        r'<meta name="description" content="[^"]*">': f'<meta name="description" content="{escape(description, quote=True)}">',
        r'<link rel="canonical"[^>]+>': f'<link rel="canonical" href="https://acartechs.com/{slug}/">',
        r'<meta property="og:type" content="[^"]*">': '<meta property="og:type" content="article">',
        r'<meta property="og:url" content="[^"]*">': f'<meta property="og:url" content="https://acartechs.com/{slug}/">',
        r'<meta property="og:title" content="[^"]*">': f'<meta property="og:title" content="{escape(title, quote=True)} · Acartechs">',
        r'<meta property="og:description" content="[^"]*">': f'<meta property="og:description" content="{escape(description, quote=True)}">',
        r'<meta property="og:image" content="[^"]*">': f'<meta property="og:image" content="https://acartechs.com{image}">',
    }
    for pattern, value in replacements.items():
        head = re.sub(pattern, value, head, count=1, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', '', head, flags=re.S)
    head = head.replace(' class="active"', "")
    schema = {
        "@context": "https://schema.org", "@type": "NewsArticle", "headline": title,
        "description": description, "mainEntityOfPage": f"https://acartechs.com/{slug}/",
        "image": f"https://acartechs.com{image}", "inLanguage": "tr-TR",
        "author": {"@type": "Organization", "name": EDITOR, "url": "https://acartechs.com/yazar/acartechs-editor/"},
        "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"},
        "datePublished": f"{DATE}T09:00:00+03:00",
    }
    head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(schema, ensure_ascii=False) + "</script></head>")
    sources = "".join(f'<li><a href="{escape(url, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a></li>' for label, url in item["sources"])
    read_minutes = 6 if slug.startswith("japonya") else 5
    body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/{item['category']}/">{escape(item['category_label'])}</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/{item['category']}/">{escape(item['category_label'])}</a><time datetime="{DATE}">{DATE_LABEL}</time></div>
<h1>{escape(title)}</h1><p>{escape(description)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">{EDITOR}</a><span>{read_minutes} dk okuma</span><span>Haber</span></div></header>
<figure class="article-visual"><img class="article-cover" src="{image}" width="1600" height="900" fetchpriority="high" alt="{escape(item['alt'], quote=True)}">{item['caption']}</figure>
<div class="article-layout"><div class="article-text">{item['body']}
<section class="source-note"><h2>Kaynaklar</h2><ul>{sources}</ul></section>
</div><aside><section class="side-panel"><h2>Bu yazıda</h2><a class="side-link" href="#{'what-is-affected' if slug.startswith('japonya') else 'first-spacewalk'}">{'Etkilenen bilgiler' if slug.startswith('japonya') else 'İlk yürüyüşte yapılanlar'}</a><a class="side-link" href="#{'not-card-breach' if slug.startswith('japonya') else 'next-steps'}">{'Kart altyapısı ile farkı' if slug.startswith('japonya') else 'İkinci yürüyüş planı'}</a><a class="side-link" href="#{'phishing' if slug.startswith('japonya') else 'crew-and-station'}">{'Kullanıcılar için öneriler' if slug.startswith('japonya') else 'Mürettebat ve istasyon durumu'}</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/teknoloji/">Teknoloji haberleri →</a><a class="side-link" href="/haberler/">Haber arşivi →</a></section></aside></div></article></div></main>'''
    target = PUBLIC / slug
    target.mkdir(parents=True, exist_ok=True)
    (target / "index.html").write_text(head + body + footer, "utf-8")
    print("Wrote", target / "index.html")

print("Published two original reports with source-linked official images.")
