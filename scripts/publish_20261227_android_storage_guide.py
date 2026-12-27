"""Publish the Android storage cleanup and photo-backup guide."""
from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SLUG = "android-depolama-alani-doldu-guvenli-temizleme-fotograf-yedegi"
URL = f"https://acartechs.com/{SLUG}/"
TITLE = "Android depolama alanı doldu: güvenli temizleme ve fotoğraf yedeği"
DESCRIPTION = "Android telefonda yer açarken önce neyin alanı doldurduğunu görün; önbellek ile uygulama verisini ayırın ve fotoğraf yedeğini doğrulamadan yerel kopyaları silmeyin."
IMAGE = "/assets/magazine/android-storage-phone.jpg"
DATE = "2026-12-27T20:36:00+03:00"
DATE_LABEL = "27 Aralık 2026"
ANDROID = "https://support.google.com/android/answer/7431795?hl=tr"
PHOTOS = "https://support.google.com/photos/answer/6128843?hl=tr"
BACKUP = "https://support.google.com/photos/answer/6174018?hl=tr"
ACCOUNT_STORAGE = "https://support.google.com/googleone/answer/6374270?hl=tr"
PHOTO_PAGE = "https://commons.wikimedia.org/wiki/File:Digital_media_use.jpg"

template = (PUBLIC / "e-devlet-sms-kodu-gelmiyor-sim-kart-bloke-cozumu" / "index.html").read_text("utf-8")
head = template[:template.index("</head>") + len("</head>")]
head = re.sub(r"<title>.*?</title>", f"<title>{escape(TITLE)} · Acartechs</title>", head, count=1, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{escape(DESCRIPTION, quote=True)}">', head, count=1)
head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', head, count=1)
head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{escape(TITLE)} · Acartechs">', head, count=1)
head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{escape(DESCRIPTION, quote=True)}">', head, count=1)
head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', head, count=1)
head = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="https://acartechs.com{IMAGE}">', head, count=1)
head = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{escape(TITLE)} · Acartechs">', head, count=1)
head = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{escape(DESCRIPTION, quote=True)}">', head, count=1)
head = re.sub(r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="https://acartechs.com{IMAGE}">', head, count=1)
head = re.sub(r'<script type="application/ld\+json" data-magazine-schema>.*?</script>', "", head, flags=re.S)
article_schema = {
    "@context": "https://schema.org", "@type": "Article", "headline": TITLE,
    "description": DESCRIPTION, "mainEntityOfPage": URL, "image": f"https://acartechs.com{IMAGE}",
    "inLanguage": "tr-TR", "author": {"@type": "Organization", "name": "Acartechs Editör", "url": "https://acartechs.com/yazar/acartechs-editor/"},
    "publisher": {"@type": "Organization", "name": "Acartechs", "url": "https://acartechs.com"}, "datePublished": DATE,
}
head = head.replace("</head>", '<script type="application/ld+json" data-magazine-schema>' + json.dumps(article_schema, ensure_ascii=False) + "</script></head>")

body_prefix = template[template.index("<body>"):template.index("<main")]
suffix = template[template.index("</main>") + len("</main>"):]
body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/rehberler/">Rehberler</a></nav>
<article><header class="article-intro"><div class="meta"><a class="category" href="/rehberler/">Rehberler</a><time datetime="{DATE}">{DATE_LABEL}</time></div>
<h1>{escape(TITLE)}</h1><p>{escape(DESCRIPTION)}</p><div class="meta"><a rel="author" href="/yazar/acartechs-editor/">Acartechs Editör</a><span>7 dk okuma</span><span>Nasıl yapılır · Android</span></div></header>
<figure class="article-visual"><div class="article-cover-frame"><img class="article-cover-backdrop" src="{IMAGE}" alt="" aria-hidden="true" loading="lazy" decoding="async"><img class="article-cover" src="{IMAGE}" width="1280" height="723" fetchpriority="high" alt="Günlük kullanım sırasında akıllı telefonlarını inceleyen kişiler"></div><figcaption>Fotoğraf: Rawpixel.com / <a href="{PHOTO_PAGE}" target="_blank" rel="noopener">Wikimedia Commons</a>, CC0.</figcaption></figure>
<div class="article-layout"><div class="article-text">
<p><strong>Android telefonda “depolama alanı dolu” uyarısı aldığınızda, rastgele dosya silmek yerine önce Ayarlar’daki Depolama bölümünde hangi kategorinin yer kapladığını bulun. Fotoğraf ve videoları cihazdan kaldıracaksanız, Google Fotoğraflar’da yedeklemenin tamamlandığını ve doğru hesapta olduğunuzu kontrol edin.</strong></p>
<p>Bu rehber, telefonun kendi depolama alanını güvenli biçimde yönetmeye odaklanıyor. Menü adları Android sürümüne ve üretici arayüzüne göre değişebilir; aşağıdaki yolları telefonunuzdaki karşılıklarıyla izleyin. Google’ın yardım belgeleri esas alınmıştır; Acartechs herhangi bir temizleme uygulamasını test ettiğini iddia etmiyor.</p>
<section class="quick-answer"><strong>En güvenli sıra:</strong><p>Önce neyin yer kapladığını görün; gereksiz indirilenleri ve çevrimdışı içerikleri gözden geçirin; uygulama önbelleğini uygulama verisiyle karıştırmayın; fotoğrafları cihazdan temizlemeden önce yedeği doğrulayın.</p></section>
<h2 id="storage-check">1. Önce depolama alanını ölçün</h2>
<p><strong>Ayarlar → Depolama</strong> bölümünü açıp uygulamalar, görseller, videolar, indirilen dosyalar ve diğer kategorilerin kapladığı alanı inceleyin. Google’ın Android yardımına göre kategoriyi seçerek ayrıntıya inebilirsiniz. Menü yolu cihazınızda farklı adla görünebilir; Ayarlar aramasına “Depolama” yazarak bulabilirsiniz.</p>
<p>Telefon depolaması ile Google Hesabı kotası aynı şey değildir. Telefonun dahili alanı doluysa cihazdaki uygulama ve dosyaları yönetmeniz gerekir. Google Hesabı alanı doluysa Drive, Gmail, Fotoğraflar ve Android WhatsApp yedekleri ortak kotayı etkileyebilir; telefondan bir video silmek bu bulut kotasını otomatik olarak boşaltmaz.</p>
<h2 id="safe-cleanup">2. Önce geri alması kolay dosyaları temizleyin</h2>
<ol><li><strong>İndirilenler klasörünü gözden geçirin.</strong> Artık gerekmediğinden emin olduğunuz büyük PDF, kurulum paketi ve videoları tek tek seçin. Dosya adını tanımadığınız için önemli bir belgeyi silmeyin; önce açıp konumunu doğrulayın.</li><li><strong>Çevrimdışı medya indirmelerini kaldırın.</strong> Film, müzik, podcast ve harita indirmelerini kullandığınız uygulamanın kendi indirmeler bölümünden yönetin. Akışta hesabınızda durması, indirilmiş yerel kopyanın da gerekli olduğu anlamına gelmez.</li><li><strong>Kullanmadığınız uygulamaları değerlendirin.</strong> Uygulamayı kaldırmak veya destekleniyorsa arşivlemek yer açabilir. Google, otomatik arşivlemede uygulama simgesinin ve kişisel verilerin korunabildiğini belirtiyor; kullanılabilirlik Google Play ve cihaza bağlıdır. Önce uygulama içindeki yerel taslakların veya çevrimdışı dosyaların eşitlenip eşitlenmediğini kontrol edin.</li><li><strong>Temizliği tekrar ölçün.</strong> İşlemden sonra Ayarlar → Depolama ekranına dönün. Büyük bir kategori hâlâ beklenmedik şekilde yüksek görünüyorsa, dosyaları topluca silmek yerine o kategorinin içeriğini tek tek inceleyin.</li></ol>
<h2 id="cache-data">3. “Önbelleği temizle” ile “verileri temizle” aynı değil</h2>
<p>Google’ın Android yardımında <strong>önbelleği temizle</strong> işlemi geçici dosyaları kaldırır; uygulama yeniden açıldığında bazı içerikleri tekrar yüklemesi gerekebilir. <strong>Depolama alanını/verileri temizle</strong> ise uygulamanın tüm verilerini kalıcı olarak siler. Uygulamanın çevrimdışı dosyaları, yerel taslakları veya oturum bilgileri kaybolabileceği için bu seçeneği rutin yer açma adımı gibi kullanmayın.</p>
<p>Bir uygulama için veri temizlemeyi düşünüyorsanız önce uygulamanın kendi yedekleme ve hesap eşitleme durumunu kontrol edin. Özellikle not, mesajlaşma, kimlik doğrulama ve oyun uygulamalarında içeriklerin buluta kaydedildiğini varsaymayın. Google da önbellek/veri ayarlarının telefona göre değişebileceğini belirtiyor.</p>
<h2 id="photo-backup">4. Fotoğrafları cihazdan kaldırmadan önce yedeği doğrulayın</h2>
<p>Google Fotoğraflar’ı açıp doğru Google hesabında olduğunuzu kontrol edin. Profil menüsündeki yedekleme durumu <strong>“Yedekleme tamamlandı”</strong> demeli; “Yedekleniyor”, “Hazırlanıyor” veya “Yedekleme kapalı” görünüyorsa cihaz kopyalarını silmek için acele etmeyin. Yedekleme ayarlarında WhatsApp veya diğer cihaz klasörlerinin seçili olup olmadığını da inceleyin: kamera klasörünün yedeklenmesi, her uygulamanın medya klasörünün de yedeklendiği anlamına gelmez.</p>
<p>İsterseniz birkaç önemli fotoğrafı aynı hesapla <a href="https://photos.google.com/" target="_blank" rel="noopener">photos.google.com</a> üzerinden açarak yedeğin erişilebilir olduğunu teyit edin. Google Fotoğraflar’daki <strong>“Bu cihazda yer açın”</strong> seçeneği, yedeklenmiş fotoğraf ve videoların cihazdaki kopyalarını kaldırır. Google Fotoğraflar uygulamasında veya web’de görmeye devam edebilirsiniz; ancak cihazın yerleşik galerisinde ya da internet bağlantısı yokken görünmeyebilirler. Bu adım cihazdaki dosyaları gerçekten siler; yalnızca yedek durumunu doğruladıktan sonra kullanın.</p>
<h2 id="whatsapp-backup">5. WhatsApp yedeğini silerek telefon depolaması açmaya çalışmayın</h2>
<p>WhatsApp’ın Google Hesabı’ndaki yedeği, telefonun yerel sohbet verisinden farklıdır ve Google’ın açıklamasına göre hesap kotasını kullanır. Bu yedeği silmek kalıcı olabilir; yeni yedek oluşmadan telefonu değiştirir veya uygulamayı yeniden kurarsanız sohbet geçmişini kaybedebilirsiniz. Alan sorunu Google Hesabı kotasındaysa önce WhatsApp içindeki yedekleme boyutunu ve video dahil etme seçeneğini kontrol edin; yedeği doğrudan silmek son çare olmalıdır.</p>
<h2 id="quick-table">Belirtiye göre doğru adım</h2>
<div class="table-wrap"><table><thead><tr><th>Gördüğünüz durum</th><th>İlk kontrol</th><th>Riskli kestirme</th></tr></thead><tbody>
<tr><th>Telefon depolaması dolu</th><td>Ayarlar → Depolama’da en büyük kategoriyi bulun</td><td>Tanımadığınız dosyaları topluca silmek</td></tr>
<tr><th>Tek uygulama çok yer kaplıyor</th><td>Uygulama içi indirmeler ve önbellek</td><td>“Verileri/depolamayı temizle”ye düşünmeden dokunmak</td></tr>
<tr><th>Fotoğraf ve videolar çok yer kaplıyor</th><td>Google Fotoğraflar’da doğru hesap ve “Yedekleme tamamlandı” durumunu doğrulayın</td><td>Yedeği görmeden galeri kopyalarını silmek</td></tr>
<tr><th>Google hesabı alanı dolu</th><td>Drive, Gmail, Fotoğraflar ve WhatsApp kotasını ayrı inceleyin</td><td>Telefon belleği temizliğinin bulut kotasını da düşüreceğini varsaymak</td></tr>
</tbody></table></div>
<h2 id="faq">Sık sorulanlar</h2>
<h3>Önbelleği temizlemek fotoğrafları veya mesajları siler mi?</h3><p>Android yardımına göre önbellek geçici verileri siler; ancak uygulamalar farklı davranabildiği için önemli içerikleri uygulama içinden yedekleyin. “Depolama alanını/verileri temizle” ayrı ve daha kapsamlıdır; tüm uygulama verilerini kalıcı olarak silebilir.</p>
<h3>Google Fotoğraflar’da “Bu cihazda yer açın” kullanınca fotoğraflar kaybolur mu?</h3><p>Yedeklenmiş öğeler Google Fotoğraflar’da ve photos.google.com’da kalır; cihazdaki kopyaları kaldırılır. İnternet yokken veya telefonun yerleşik galerisinde görünmeyebilir. Yedek tamamlanmadan bu işlemi çalıştırmayın.</p>
<h3>Telefon hafızası ve Google hesabı depolaması aynı mı?</h3><p>Hayır. Biri cihazdaki alanı, diğeri Google servislerinde kullanılan hesap kotasını anlatır. Google Hesabı depolama alanı Drive, Gmail, Fotoğraflar ve Android WhatsApp yedekleri arasında paylaşılabilir.</p>
<section class="source-note"><h2>Resmî kaynaklar</h2><ul><li><a href="{ANDROID}" target="_blank" rel="noopener">Google Android Yardım — Android cihazında depolama alanında yer açma</a></li><li><a href="{PHOTOS}" target="_blank" rel="noopener">Google Fotoğraflar Yardım — Cihazınızda yer açma</a></li><li><a href="{BACKUP}" target="_blank" rel="noopener">Google Fotoğraflar Yardım — Yedekleme durumunu kontrol etme</a></li><li><a href="{ACCOUNT_STORAGE}" target="_blank" rel="noopener">Google One Yardım — Drive, Gmail ve Fotoğraflar’da depolama alanı</a></li></ul></section>
</div><aside><section class="side-panel"><h2>Bu rehberde</h2><a class="side-link" href="#storage-check">Depolama alanını kontrol etme</a><a class="side-link" href="#safe-cleanup">Güvenli temizlik adımları</a><a class="side-link" href="#cache-data">Önbellek ve uygulama verisi</a><a class="side-link" href="#photo-backup">Fotoğraf yedeği</a><a class="side-link" href="#whatsapp-backup">WhatsApp yedeği</a></section><section class="side-panel"><h2>Keşfet</h2><a class="side-link" href="/windows-11-depolama-alani-temizleme-rehberi/">Windows’ta depolama alanı açma rehberi →</a><a class="side-link" href="/rehberler/">Diğer rehberler →</a><a class="side-link" href="/mobil/">Mobil haberleri →</a></section></aside></div></article></div></main>'''

target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body_prefix + body + suffix, "utf-8")
sitemap_path = PUBLIC / "wp-sitemap.xml"
sitemap = sitemap_path.read_text("utf-8")
if URL not in sitemap:
    sitemap = sitemap.replace("</urlset>", f"  <url><loc>{URL}</loc></url>\n</urlset>")
    sitemap_path.write_text(sitemap, "utf-8")
print(f"Wrote {URL}")
