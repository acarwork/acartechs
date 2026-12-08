"""Build the public browser tools using the magazine's shared navigation."""
from pathlib import Path
from html import escape
import re

PUBLIC = Path(__file__).resolve().parents[1] / 'public'
home = (PUBLIC / 'index.html').read_text(encoding='utf-8')
head = home[:home.index('<main')]
footer = home[home.index('<footer'):]
TOOLS = [
 ('kelime-karakter-sayici','Kelime ve karakter sayacı','Metninizin kelime, karakter, cümle ve paragraf sayılarını anında görün.'),
 ('format-donusturucu','Görsel format dönüştürücü','PNG, JPEG ve WebP görsellerini tarayıcınızda dönüştürün.'),
 ('gorsel-sikistirici','Görsel sıkıştırıcı','Kaliteyi ve en büyük kenarı seçerek görsel boyutunu azaltın.'),
 ('pdf-birlestirici','PDF birleştirici','PDF dosyalarını seçin, sıralayın ve tek dosya olarak indirin.'),
 ('pdf-word-excel-donusturucu','PDF’den Word, Excel ve metin çıkar','PDF metnini DOCX, XLSX, TXT veya CSV olarak indirin.'),
 ('gorselden-metne-ocr','Görselden metne OCR','Türkçe ve İngilizce görsellerdeki yazıları düzenlenebilir metne çevirin.'),
]

def page(slug,title,desc,body):
 h = re.sub(r'<title>.*?</title>',f'<title>{escape(title)} · Acartechs</title>',head)
 h = re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{escape(desc,quote=True)}">',h)
 h = re.sub(r'<link rel="canonical"[^>]+>',f'<link rel="canonical" href="https://acartechs.com/{slug}/">',h)
 h = re.sub(r' class="active"','',h)
 h = h.replace('href="/uygulamalar/"','href="/uygulamalar/" class="active"')
 h = h.replace('</head>','<link rel="stylesheet" href="/assets/magazine/tools.css"><script defer src="/assets/magazine/tools.js"></script></head>')
 # Search must search site content, not the tool's form fields.
 h = h.replace('Listedeki içeriklerde ara','Sitede ara')
 out = h+f'<main id="main" class="wrap tools-page"><nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/uygulamalar/">Araçlar ve uygulamalar</a></nav><h1>{title}</h1><p class="tool-lead">{desc}</p>'+body+'</main>'+footer
 (PUBLIC/slug).mkdir(exist_ok=True)
 (PUBLIC/slug/'index.html').write_text(out,encoding='utf-8')

def button(label='İşlemi başlat'):
 return f'<button type="submit" class="tool-primary">{label}</button>'
def file(accept,multiple=False):
 return f'<label>Dosya seç<input name="file" type="file" accept="{accept}" {"multiple" if multiple else ""} required></label>'
def form(slug,fields,note):
 return f'<form class="tool-box" data-tool="{slug}">{fields}<p role="status" aria-live="polite" data-status></p><div data-result></div></form><p class="tool-note">{note}</p>'

privacy='Dosyalarınız sunucuya yüklenmez; işlem bu tarayıcıda yapılır.'
for slug,title,desc in TOOLS:
 if slug=='kelime-karakter-sayici':
  body=form(slug,'<label>Metniniz<textarea name="text" rows="10" placeholder="Metninizi buraya yazın veya yapıştırın"></textarea></label><div class="counter-grid" data-counter aria-live="polite"></div><button type="reset">Temizle</button>', 'Karakterler görünür Unicode karakterlerine göre sayılır. Cümle sayısı noktalama işaretlerine dayanan yaklaşık bir değerdir. Metniniz kaydedilmez.')
 elif slug in ('format-donusturucu','gorsel-sikistirici'):
  fields=file('image/png,image/jpeg,image/webp,image/avif,image/gif,image/bmp')+'<label>Çıktı formatı<select name="format"><option value="image/webp">WebP</option><option value="image/jpeg">JPEG</option><option value="image/png">PNG</option></select></label>'
  fields+='<label>Kalite (JPEG / WebP)<input name="quality" type="range" min="10" max="100" value="80"><output data-quality>80%</output></label><label>En büyük kenar (piksel)<input name="width" type="number" min="64" max="12000" value="1920"></label>'+button('Görseli hazırla')
  body=form(slug,fields,privacy+' En fazla 25 MB ve 40 milyon piksel. JPEG saydam alanları beyazla doldurur. Hareketli görsellerin ilk karesi işlenir. PNG’de kalite ayarı uygulanmaz; dosya her zaman küçülmeyebilir.')
 elif slug=='pdf-birlestirici':
  body=form(slug,file('application/pdf,.pdf',True)+'<ol data-files class="tool-files"></ol><button type="button" data-clear>Listeyi temizle</button>'+button('PDF’leri birleştir'),privacy+' En az iki PDF, toplam en fazla 100 MB. Şifreli veya bozuk dosyalar desteklenmez. Dosyaların sırasını listedeki düğmelerle değiştirebilirsiniz.')
 elif slug=='pdf-word-excel-donusturucu':
  body=form(slug,file('application/pdf,.pdf')+'<label>Çıktı<select name="format"><option value="docx">Word belgesi (.docx)</option><option value="xlsx">Excel çalışma kitabı (.xlsx)</option><option value="txt">Düz metin (.txt)</option><option value="csv">Sayfa ve metin tablosu (.csv)</option></select></label>'+button('Dosyayı hazırla'),privacy+' En fazla 25 MB ve 300 sayfa. Metin aktarılır; PDF’nin özgün sayfa düzeni ve tabloları yeniden kurulmaz. Word’de sayfalar ayrı bölümler olarak, Excel ve CSV’de sayfa numarası ve metin sütunları olarak aktarılır. Taranmış belgeler için <a href="/gorselden-metne-ocr/">OCR aracını</a> kullanın.')
 else:
  body=form(slug,file('image/png,image/jpeg,image/webp')+button('Metni oku')+'<label>Çıkarılan metin<textarea name="text" rows="10"></textarea></label><button type="button" data-copy>Metni kopyala</button><button type="button" data-save>TXT indir</button>',privacy+' İlk kullanımda OCR motoru ve dil dosyaları indirilir; internet bağlantısı gerekir. En fazla 15 MB. Sonucu kontrol edin: küçük, eğik veya bulanık yazılarda tanıma hataları olabilir.')
 page(slug,title,desc,body+'<p><a href="/uygulamalar/">Tüm araçlara dön →</a></p>')

LIMITS={
 'kelime-karakter-sayici':'Metin girilir; dosya seçimi gerekmez. Kelime ve karakter sayımı anlıktır.',
 'format-donusturucu':'En fazla 25 MB / 40 milyon piksel. Çıktı: PNG, JPEG veya WebP. Hareketli görsellerin ilk karesi işlenir.',
 'gorsel-sikistirici':'En fazla 25 MB / 40 milyon piksel. JPEG ve WebP kalite ayarı; PNG dosyası her zaman küçülmeyebilir.',
 'pdf-birlestirici':'En az 2 PDF; toplam en fazla 100 MB. Şifreli ve bozuk PDF’ler desteklenmez.',
 'pdf-word-excel-donusturucu':'En fazla 25 MB / 300 sayfa. Metin katmanı gerekir; özgün sayfa düzeni ve tablolar yeniden kurulmaz.',
 'gorselden-metne-ocr':'PNG, JPEG, WebP; en fazla 15 MB. Türkçe ve İngilizce. İlk kullanımda motor ve dil dosyaları indirilir.'
}
def tool_card(slug,title,description):
 help_link='<p class="tool-note"><a href="/gorselden-metne-ocr/">Taranmış sayfa görselleri için OCR aracını kullanın →</a></p>' if slug=='pdf-word-excel-donusturucu' else ''
 return f'<article class="tool-card"><h3><a href="/{slug}/">{title}</a></h3><p>{description}</p><p class="tool-card-limit">{LIMITS[slug]}</p>{help_link}</article>'
cards=''.join(tool_card(s,t,d) for s,t,d in TOOLS)
page('uygulamalar','Araçlar ve uygulamalar','Dosya, görsel ve metin işleriniz için araçlar; mini oyunlar ve indirilen uygulamalar.', '<section aria-labelledby="browser-tools"><h2 id="browser-tools">Tarayıcı araçları</h2><p class="tool-note">Dosyalar bu tarayıcıda işlenir; sunucuya yüklenmez. PDF ve OCR araçları ilk kullanımda gerekli kütüphaneleri internetten indirir.</p><div class="tools-grid">'+cards+'</div></section><section class="tool-box"><h2>Mini oyunlar</h2><p>İndirmeden tarayıcıda oynanan arcade ve bulmaca oyunları.</p><a href="/mini-oyunlar/">Mini oyunları keşfet →</a></section><section class="tool-box"><h2>İndirilen uygulama</h2><h3>Sayfa Kitap Okuyucu</h3><p>Windows’a kurulan PDF ve EPUB kitap okuyucusu.</p><a href="/indir/">Sayfa Kitap özellikleri ve indirme →</a></section>')
print(f'Built {len(TOOLS)} tools and the applications directory')
