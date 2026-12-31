"""Publish three original, source-attributed CES 2027 stories for 31 Dec 2026."""
from __future__ import annotations

from pathlib import Path
from html import escape
import ast
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
DAY = "31 Aralık 2026"
AUTHOR = '<a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a>'

ARTICLES = [
    {
        "slug": "khadas-vim-5-block-sesle-uygulama-ces-2027",
        "category": "bilgisayar",
        "label": "Bilgisayar",
        "title": "Khadas, sesle uygulama taslağı çıkaran VIM 5 Block’u CES’te gösterecek",
        "description": "4,7 inç dokunmatik ekranlı VIM 5 Block, sesle tarif edilen uygulamayı cihaz üzerinde denemeyi hedefliyor. Khadas, çalışan prototipi CES 2027’de sergileyecek; fiyat ve satış ayrıntıları henüz yok.",
        "image": "/assets/magazine/khadas-vim5-block-ces-2027.jpg",
        "width": 1920,
        "height": 1440,
        "alt": "Khadas VIM 5 Block olarak tanıtılan küçük dokunmatik ekranlı AI geliştirme terminalinin şirket basın görseli",
        "caption": 'Görsel: <a href="https://www.khadas.com/" target="_blank" rel="noopener">Khadas</a> basın görseli.',
        "stamp": "2026-12-31T23:14:00+03:00",
        "aside": [("VIM 5 Block ne yapacak?", "#vim5"), ("VIM 5 geliştirici kartından farkı", "#edge"), ("Mind Pro 96GB ne sunuyor?", "#mindpro"), ("Fiyat ve çıkış tarihi", "#availability")],
        "sources": [
            ("Khadas / PR Newswire — VIM 5 Block ve Mind Pro duyurusu", "https://www.prnewswire.com/news-releases/khadas-brings-ai-creation-and-local-ai-computing-to-ces-2027-with-vim-5-block-and-mind-pro-96gb-302976984.html"),
            ("Khadas — Mind Pro ürün bilgileri", "https://www.khadas.com/mind-pro"),
        ],
        "body": '''<p><strong>Khadas, sesle tarif edilen küçük uygulamaları oluşturup 4,7 inç dokunmatik ekranda denemeyi amaçlayan VIM 5 Block’u CES 2027’de çalışan prototip olarak sergileyecek. Şirket, ürünü 2027’nin ilk çeyreğinde piyasaya çıkarmayı hedefliyor; fiyatı, satış ülkelerini ve son ürün özelliklerini henüz açıklamadı.</strong></p>
<p>Duyurunun ilginç yanı, yapay zekâyı yalnızca bilgisayarda çalışan bir sohbet penceresi olarak değil, giriş ekranı, Linux araçları ve bağlantı noktaları bulunan küçük bir geliştirme cihazı olarak konumlandırması. Ancak bu, sesle söylenen her fikrin tek seferde tamamlanmış ve güvenli bir uygulamaya dönüşeceği anlamına gelmiyor. Khadas’ın anlattığı senaryo bir prototip tanıtımı; bağımsız bir ürün testi veya uygulama mağazası yayını değil.</p>
<h2 id="vim5">4,7 inçlik cihazda uygulama taslağı nasıl denenecek?</h2>
<p>Khadas’a göre kullanıcı yapmak istediği uygulamayı sesli komutla tarif edebilecek, yapay zekânın ürettiği arayüzü cihazın 4,7 inç ekranında açabilecek ve değişiklik isteyebilecek. Şirketin açıklamasında kodu düzenleme ve hata ayıklama için Mudra OS içindeki Linux araçlarından yararlanma, ayrıca sensör ve kontrol modülleri bağlama seçeneği de var. Bu yaklaşım, fikirden prototipe geçişi tek bir küçük cihazda göstermeyi hedefliyor.</p>
<p>Yine de duyuruda hangi modellerin cihaz üzerinde, hangilerinin bulut üzerinden çalışacağı; internetsiz kullanımın kapsamı; desteklenecek programlama dilleri ve üretilen uygulamaların güvenlik denetimi açıklanmıyor. Dolayısıyla “tamamen çevrimdışı AI bilgisayarı” ya da “konuşarak üretime hazır uygulama” gibi ifadeler için henüz dayanak yok. Bu ayrıntılar, prototipi gerçek bir geliştirici aracına dönüştürüp dönüştürmeyeceğini belirleyecek.</p>
<h2 id="edge">VIM 5 Block ile VIM 5 geliştirici kartı aynı ürün değil</h2>
<p>Aynı duyuruda geçen VIM 5 Edge AI tek kart bilgisayarı, daha çok gömülü sistem ve uçta yapay zekâ geliştirenlere yönelik açık donanım platformu. Khadas, Amlogic A311Y3 işlemci, 8 TOPS NPU, doğal 4K60 HDMI girişi, MIPI CSI kamera bağlantısı ve 40 pin GPIO başlığı açıkladı. Örneğin üretim hattındaki kameradan gelen görüntüyle eksik parçayı tespit edip GPIO üzerinden uyarı vermek, şirketin verdiği kullanım senaryolarından biri; bu, hazır bir fabrikada denenmiş sonuç değil.</p>
<p>VIM 5 Block taşınabilir ekranlı ürün fikri, VIM 5 ise kamera ve çevre birimleri bağlanabilen geliştirme kartı olarak ayrılıyor. İkisinin A311Y3 platformunu paylaşması, aynı kullanıcıya veya aynı iş akışına hitap ettikleri anlamına gelmiyor.</p>
<h2 id="mindpro">Mind Pro 96GB, ayrı bir mini bilgisayar</h2>
<p>Khadas ayrıca Mind Pro’nun 96 GB LPDDR5X bellekli yapılandırmasını ve 0,43 litrelik kasasını duyurdu. Şirket bunun büyük dil modellerini yerel olarak çalıştırmaya, belgeleri işlemeye ve geliştirme araçlarını birlikte kullanmaya elverişli olacağını söylüyor. Bellek kapasitesi, tek başına model hızı veya tüm modellerin cihazda sorunsuz çalışacağı garantisi değil; yazılım uyumluluğu, model boyutu ve işlemci/GPU performansı da sonucu belirliyor.</p>
<p>VIM 5 Block için Khadas ilk çeyrek 2027 hedefini verirken fiyat ve aksesuar bilgisinin daha sonra açıklanacağını belirtiyor. Mind Pro’nun ilgili yapılandırması için de duyuruda Türkiye fiyatı veya yerel satış tarihi bulunmuyor. CES’teki prototip gösterimi, bu cihazların Türkiye’de satışa çıktığı anlamına gelmiyor.</p>
<section class="quick-answer"><strong>Kısa cevap: Khadas, sesle uygulama fikri oluşturup küçük ekranda denemeye odaklanan VIM 5 Block prototipini CES 2027’de gösterecek.</strong><p>Şirket ilk çeyrek 2027 hedefi verdi; fiyat, çevrimdışı çalışma kapsamı ve Türkiye satışı henüz açıklanmadı. VIM 5 geliştirici kartı ile Mind Pro mini bilgisayar ise ayrı ürünler.</p></section>''',
    },
    {
        "slug": "doogee-ces-2027-yedi-genis-ekranli-telefon",
        "category": "mobil",
        "label": "Mobil",
        "title": "DOOGEE, CES 2027’de 5,26–7,45 inç arası yedi geniş ekranlı telefonu gösterecek",
        "description": "Wide ailesi; küçük Wide Mini’den 7,45 inçlik Wide Ace Pro’ya kadar farklı ekran oranları sunuyor. DOOGEE modelleri CES’te tanıtacak, ancak fiyat ve satış takvimi açıklanmış değil.",
        "image": "/assets/magazine/doogee-wide-series-ces-2027.jpg",
        "width": 1200,
        "height": 1200,
        "alt": "DOOGEE’nin CES 2027 için tanıttığı farklı boyut ve arka ekran tasarımlarına sahip Wide serisi telefonların resmî görseli",
        "caption": 'Görsel: <a href="https://www.doogee.com/blogs/news/ces-2027-is-almost-here-doogee-brings-a-broad-lineup-to-las-vegas-with-new-members-joining-the-wide-family" target="_blank" rel="noopener">DOOGEE</a>.',
        "stamp": "2026-12-31T23:15:00+03:00",
        "aside": [("Yedi model nasıl ayrılıyor?", "#models"), ("Geniş ekranın artısı ve sınırı", "#format"), ("Yazılım ve yatay uygulamalar", "#software"), ("Türkiye satışı var mı?", "#availability")],
        "sources": [
            ("DOOGEE — CES 2027 ürün duyurusu", "https://www.doogee.com/blogs/news/ces-2027-is-almost-here-doogee-brings-a-broad-lineup-to-las-vegas-with-new-members-joining-the-wide-family"),
            ("DOOGEE — CES 2027’de yedi Wide modeli", "https://www.prnewswire.com/news-releases/gaming-streaming-and-one-hand-grip-experience-the-7-doogee-wide-screen-phones-at-ces-2027-302976862.html"),
        ],
        "body": '''<p><strong>DOOGEE, 6–9 Ocak tarihli CES 2027’de Wide ailesinden yedi farklı telefon sergileyeceğini açıkladı. Duyurudaki ekran ölçüleri 5,26 inçlik Wide Mini’den 7,45 inçlik Wide Ace Pro’ya uzanıyor; arka ekrana sahip modeller, dahili fanlı bir oyun telefonu ve 16:10 ekran oranlı seçenekler de listede. Fiyatlar, işlemci/RAM yapılandırmaları ve satış tarihleri henüz paylaşılmadı.</strong></p>
<p>Bu ürün ailesinin ortak fikri ekranı yalnızca büyütmek değil, telefonun en-boy oranını video, oyun ve bölünmüş ekran kullanımına göre değiştirmek. DOOGEE’nin duyurusu aynı zamanda bir şirket ürün tanıtımı; Acartechs’in elinde henüz cihaz örneği veya bağımsız performans ölçümü yok. Bu nedenle oyun hızı, pil ömrü ve kamera kalitesi hakkında sonuç çıkarmak mümkün değil.</p>
<h2 id="models">Wide ailesinde yedi model, farklı kullanım fikirleri</h2>
<p>Üretici; 5,26 inç 15:10 ekranlı Wide Mini’yi tek elle kullanım ve yapay zekâ asistanı, 6,18 inç 16:9.5 ekranlı Wide Lite’ı daha taşınabilir bir seçenek olarak konumlandırıyor. Daha önce tanıtılmış Wide Core’da 6,38 inç 16:10 ekran ve 6.500 mAh pil açıklanmış. Wide View aynı ekran ölçüsüne 1,95 inç arka ekran ekliyor; View Ultra’da arka tarafta daha büyük AMOLED ekran ve video çekerken metni lensin yanında gösteren teleprompter işlevi bulunuyor.</p>
<p>Oyun tarafındaki Wide Ace, 6,18 inçlik geniş ekranın yanında arka hoparlör ve dahili soğutma fanıyla listeleniyor. Ailenin en büyük modeli Wide Ace Pro ise 7,45 inç, 16:9 Full HD ekranı ve 120 Hz’e kadar yenileme hızıyla neredeyse küçük tablet boyutuna yaklaşıyor. Bu özelliklerin tamamı DOOGEE’nin duyurduğu ürün bilgileri; gerçek parlaklık, ısınma ve oyun performansı cihazlar incelenmeden bilinmiyor.</p>
<h2 id="format">Ekran oranı oyun ve videoda ne değiştirir?</h2>
<p>Geniş ekran oranı, telefonu yatay kullandığında oyun kontrollerinin parmakların altında kalmasını veya split-screen pencerelerinin daha ferah görünmesini sağlayabilir. DOOGEE’nin 6,38 inç 16:10 örneği için verdiği yaklaşık 86 mm ekran eni, oranı aynı diyagonaldeki 20:9 bir panelle kıyaslayan teorik bir ölçü. Bu, kullanımda otomatik olarak daha iyi deneyim demek değil: uygulamanın yatay düzeni, tuşların yerleşimi, cihazın ağırlığı ve elde tutuş da önemli.</p>
<p>Uyumsuz uygulamalar görüntünün etrafında boş şerit gösterebilir ya da arayüzü yatayda doğru düzenleyemeyebilir. DOOGEE, Instagram, Facebook, TikTok, Waze ve Uber gibi uygulamalardaki yatay uyumluluğu genişlettiğini; bazı modellerde ilk testlerin tamamlandığını, diğer boyutlarda çalışmaların sürdüğünü söylüyor. Bu ifade “bütün uygulamalar kusursuz çalışıyor” anlamına gelmiyor.</p>
<h2 id="software">Ortak işletim sistemi ve yapay zekâ iddiaları</h2>
<p>DOOGEE, Ocak 2027’den itibaren yeni modellerinde ortak bir işletim sistemi kullanmayı, Wide serisindeki asistanı da sistem düzeyinde sunmayı planlıyor. Şirket; sesle hava durumuna bakma, arama yapma, mesaj gönderme, not ve hatırlatıcı oluşturma gibi işlevler sıralıyor. Bu işlevlerin dilleri, çevrimdışı çalışma biçimi, hangi üçüncü taraf servislere bağlandığı ve kişisel veriyi nasıl işlediği duyuruda ayrıntılandırılmadı.</p>
<p>Dolayısıyla asistanı Türkçe kullanabileceğimiz, her modelde aynı özelliklerin açılacağı veya kullanıcı verilerinin cihazdan çıkmayacağı henüz doğrulanmış değil. Ortak yazılım vaadinin pratikte anlam kazanması için dil desteği, güncelleme süresi ve model bazında donanım gereksinimlerinin açıklanması gerekecek.</p>
<h2 id="availability">CES gösterimi satış anlamına gelmiyor</h2>
<p>DOOGEE, modelleri Las Vegas Convention Center’daki CES fuar alanında göstereceğini belirtiyor. Şirket henüz her modelin işlemcisini, bellek ve kamera ayrıntılarını, fiyatını ya da satışa çıkacağı pazarları açıklamadı. Bu nedenle Wide serisinin Türkiye’de satışa sunulacağına dair şu an bilgi yok. Fuar prototipleriyle son satış ürünleri arasında değişiklik olup olmayacağı da açıklanmadı.</p>
<section class="quick-answer"><strong>Kısa cevap: DOOGEE, CES’te yedi farklı en-boy oranlı Wide telefonunu sergileyecek; serinin ekranı 5,26–7,45 inç aralığında.</strong><p>Arka ekran, fan ve 120 Hz gibi özellikler belirli modellere ait. Türkiye fiyatı, çıkış takvimi ve cihazların işlemci/RAM bilgileri henüz duyurulmadı.</p></section>''',
    },
    {
        "slug": "lg-onspire-ces-2027-arac-ici-yapay-zeka-cozumleri",
        "category": "teknoloji",
        "label": "Teknoloji",
        "title": "LG, Onspire ile araç içi yapay zekâ çözümlerini tek çatı altında topladı",
        "description": "LG Onspire; algılama, işlem, bağlantı, ekran ve yapay zekâ yazılımını otomobil üreticilerine yönelik bir sistem yaklaşımında birleştiriyor. CES’teki gösterim davetli müşterilerle sınırlı; seri üretim takvimi açıklanmadı.",
        "image": "/assets/magazine/lg-onspire-ces-2027.jpg",
        "width": 1280,
        "height": 720,
        "alt": "LG Onspire araç içi yapay zekâ çözümünün CES 2027 için hazırlanmış resmî tanıtım görseli",
        "caption": 'Görsel: <a href="https://www.lgcorp.com/media/release/30951?emptySubMenu=false&amp;hostEn=www.lgcorp.com&amp;hostKo=www.lg.co.kr&amp;nav=LG&amp;nav=Media&amp;nav=Press+Release&amp;ogContent=Innovation+for+a+Better+Life+-+Official+LG+website&amp;ogContent=Media+%3E+Press+Release&amp;ogContent=http%3A%2F%2Fwww.lgcorp.com%2Fimages%2Fcommon%2Fdefault_og_image_new.jpg" target="_blank" rel="noopener">LG Electronics</a>.',
        "stamp": "2026-12-31T23:16:00+03:00",
        "aside": [("Onspire neyi birleştiriyor?", "#five"), ("Sürücü ekranı ve AI ajanı", "#agent"), ("NVIDIA, Qualcomm ve Google ortaklıkları", "#partners"), ("Bir otomobilde ne zaman göreceğiz?", "#availability")],
        "sources": [
            ("LG Electronics — LG Onspire basın duyurusu", "https://www.lgcorp.com/media/release/30951"),
            ("LG Newsroom — CES 2027 duyuruları", "https://www.lg.com/us/newsroom/ces-2027"),
            ("Yonhap — LG’nin CES 2027 araç içi AI duyurusu", "https://en.yna.co.kr/view/AEN20261231001800320?section=k-biz%2Findex"),
        ],
        "body": '''<p><strong>LG Electronics, otomobil üreticilerine yönelik araç içi yapay zekâ çözümlerini LG Onspire adı altında birleştireceğini duyurdu. Sistem; yolcu ve çevreyi algılama, yüksek performanslı bilgi işlem, bağlantı, ekranlar ve AI yazılımı olmak üzere beş alanı birlikte tasarlıyor. LG, Onspire’ı CES 2027’de davetli otomotiv müşterilerine gösterecek; belirli bir araçta seri üretime geçiş tarihi veya tüketiciye sunulacak model açıklanmadı.</strong></p>
<p>Bu, yeni bir binek otomobilin ya da telefona benzer bağımsız bir AI cihazının lansmanı değil. LG’nin araç üreticilerine sunduğu bilgi-eğlence, telematik, sürücü destek ve yazılım parçalarını daha bütünleşik bir mimari altında anlatma girişimi. Temel haber değeri, yapay zekânın araçta tek bir sesli asistan olarak değil, sensörlerden ekranlara uzanan araç işlevlerinin koordinasyonunda düşünülmesi.</p>
<h2 id="five">Beş alan tek bir araç deneyimi olarak kurgulanıyor</h2>
<p>LG’nin ilk alanı Occupant Intelligence: sürücü ve yolcuların durumunu anlamak üzere sürücü izleme sistemleri ile tavan konsolundaki algılama teknolojilerini kapsıyor. Compute Core, araç içi bilgi-eğlence sistemiyle gelişmiş sürücü destek sistemlerini (ADAS) yüksek performanslı bilgisayar mimarisinde bir araya getirmeyi hedefliyor. Connectivity Hub ise telematik ve araç bağlantılarını topluyor.</p>
<p>Diğer iki alan Cognitive Display ve AI &amp; Software Solutions. LG, geniş baş üstü ekranı ve biçim değiştirebilen ekranları, sürüş koşuluna ve kullanıcı ihtiyacına göre bilgiyi öne çıkaran arayüzler olarak tanımlıyor. Yazılım katmanındaki “master agent” ise farklı AI ajanlarını ve çözüm alanlarını bağlayıp araç içi işlevleri koordine etmeyi amaçlıyor. Bunlar LG’nin çözüm mimarisine ilişkin açıklaması; bağımsız güvenlik testi veya seri üretim araçta doğrulanmış özellik listesi değil.</p>
<h2 id="agent">Gösterim senaryosu otonom sürüş vaadi değil</h2>
<p>LG’nin örneğinde sistem, Amerikan futbolu maçına giden sürücünün arkadaşlarıyla maç öncesi buluşmak istediğini anlıyor; trafik ve konum bilgilerini değerlendirerek uygun park yeri arayışını anlatıyor. Sürüş sırasında ekranda trafik bilgisinin öne çıkması, araç güvenli biçimde durduktan sonra daha ayrıntılı maç içeriğinin gösterilmesi de senaryonun parçası. Bu akış, şirketin CES’te sunacağı konsept gösterimi olarak okunmalı; Onspire’ın bugün her otomobilde kendi başına park yeri bulduğu veya aracı otonom biçimde sürdüğü sonucu çıkarılamaz.</p>
<p>Özellikle “master agent” ifadesi tam otonom sürüşle karıştırılmamalı. LG’nin duyurusu, araç içindeki farklı sistem ve yazılımların bağlamdan yararlanarak koordinasyonunu anlatıyor. Sürüş kararlarının hangi güvenlik kurallarına göre sınırlandığı, sürücü onayının hangi işlemlerde gerektiği ve sistemin hata durumunda nasıl davrandığı için henüz ayrıntılı teknik belge yok.</p>
<h2 id="partners">Ortaklıklar ve bağlantı testinin kapsamı</h2>
<p>LG, NVIDIA ile sürücü destek ve yüksek performanslı bilgi işlem alanlarında, Qualcomm ile bilgi-eğlence ve ADAS iş yüklerini tek çip üzerinde birleştirmeye dönük çalışmalardan söz ediyor. Google Gemini’ın App Function teknolojisiyle araç içi ajan deneyimlerini geliştirdiğini belirtiyor. Bu iş birlikleri, Onspire’ın belirli bir üreticinin aracına veya her ülkede aynı şekilde geleceğini göstermiyor.</p>
<p>Bağlantı tarafında LG, akıllı telematik çözümünün T-Mobile US’in 5G Standalone ağı üzerinde gerçek sürüşte doğrulandığını söylüyor. Bu ifade, Türkiye’deki 5G altyapısında aynı testin yapıldığı veya yerel operatörlerle hizmetin hazır olduğu anlamına gelmiyor.</p>
<h2 id="availability">Tüketiciler ne zaman kullanabilecek?</h2>
<p>LG’nin duyurusunda Onspire için tüketici fiyatı, seri üretime geçiş tarihi, anlaşmalı otomobil markaları veya Türkiye’ye özel bir plan yok. CES sunumu davetli otomotiv müşterilerine yönelik. Dolayısıyla şimdilik duyurulan şey, ürünleştirilmiş bir otomobil modeli değil; LG’nin AI odaklı araç elektroniğini nasıl bütünleştirmeyi planladığını gösteren bir çözüm çatısı.</p>
<section class="quick-answer"><strong>Kısa cevap: LG Onspire, beş araç teknolojisi alanını AI ajanı etrafında birleştirmeyi amaçlayan otomobil üreticisi çözüm ailesi.</strong><p>CES’te davetli müşterilere gösterilecek. Seri üretim aracı, Türkiye planı veya tüketiciye çıkış tarihi açıklanmadı; gösterim otonom sürüşün doğrulandığı anlamına gelmiyor.</p></section>''',
    },
]

template = ast.parse((ROOT / "scripts/publish_20261228_gemini_five_news.py").read_text("utf-8"))
helpers = [n for n in template.body if isinstance(n, ast.FunctionDef) and n.name in {"make_page", "card"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "article-template", "exec"), globals())

for article in ARTICLES:
    if not (PUBLIC / article["image"].lstrip("/")).is_file():
        raise FileNotFoundError(article["image"])

paths = [PUBLIC / "index.html", PUBLIC / "haberler" / "index.html"]
paths += [PUBLIC / f"{category}/index.html" for category in sorted({a["category"] for a in ARTICLES})]
for path in paths:
    html = path.read_text("utf-8")
    for article in ARTICLES:
        html = html.replace(card(article), "")
    path.write_text(html, "utf-8")

home_path = PUBLIC / "index.html"
home = home_path.read_text("utf-8")
for article in reversed(ARTICLES):
    (PUBLIC / article["slug"]).mkdir(parents=True, exist_ok=True)
    (PUBLIC / article["slug"] / "index.html").write_text(make_page(article, home), "utf-8")
    for path in paths:
        html, count = re.subn(r'(<div class="feed">)', lambda m: m.group(1) + card(article), path.read_text("utf-8"), count=1)
        if count != 1:
            raise RuntimeError(f"No feed container in {path.relative_to(PUBLIC)}")
        path.write_text(html, "utf-8")

home = home_path.read_text("utf-8")
track = home.index('<div class="front-carousel-track"')
slides = list(re.finditer(r'<article class="front-slide[^\"]*".*?</article>', home[track:], re.S))
if len(slides) < len(ARTICLES):
    raise RuntimeError("Expected at least three homepage carousel slides")
for i in reversed(range(len(ARTICLES))):
    match = slides[i]
    start, end = track + match.start(), track + match.end()
    home = home[:start] + card(ARTICLES[i], slide=True, lead=(i == 0)) + home[end:]

home = home_path.read_text("utf-8")
ticker = re.search(r'(<div class="pulse-links" data-news-ticker[^>]*>)(.*?)</div>', home, re.S)
if ticker:
    links = ticker.group(2)
    for article in reversed(ARTICLES):
        if f'href="/{article["slug"]}/"' not in links:
            links = f'<a href="/{article["slug"]}/">{escape(article["title"])}</a>' + links
    links = re.sub(r' class="is-active"', "", links)
    links = re.sub(rf'(<a href="/{ARTICLES[0]["slug"]}/")', r'\1 class="is-active"', links, count=1)
    home = home[:ticker.start(2)] + links + home[ticker.end(2):]
home_path.write_text(home, "utf-8")

sitemap_path = PUBLIC / "wp-sitemap.xml"
sitemap = sitemap_path.read_text("utf-8")
for article in ARTICLES:
    url = f'https://acartechs.com/{article["slug"]}/'
    if url not in sitemap:
        sitemap = sitemap.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")
sitemap_path.write_text(sitemap, "utf-8")
print("Added three Gemini-reviewed stories to article pages, homepage, archive, categories, carousel, ticker and sitemap.")
