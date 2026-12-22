"""Build the transparent institutional author profile for Acartechs."""
from html import escape
from pathlib import Path
import json
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
SLUG = "yazar/acartechs-editor"
TITLE = "Acartechs Editör: editoryal imza ve çalışma yöntemi"
DESCRIPTION = "Acartechs Editör, Acartechs yazılarında kullanılan kurumsal imzadır. Kaynak kontrolü, uygulamalı rehberler ve düzeltme süreci."
home = (PUBLIC / "index.html").read_text("utf-8")
head = home[:home.index("<main")]
footer = home[home.index("<footer"):]
head = re.sub(r"<title>.*?</title>", f"<title>{escape(TITLE)} · Acartechs</title>", head)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{escape(DESCRIPTION, quote=True)}">', head)
head = re.sub(r'<link rel="canonical"[^>]+>', f'<link rel="canonical" href="https://acartechs.com/{SLUG}/">', head)
head = re.sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="profile">', head)
head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="https://acartechs.com/{SLUG}/">', head)
head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{escape(TITLE, quote=True)} · Acartechs">', head)
head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{escape(DESCRIPTION, quote=True)}">', head)
head = re.sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="https://acartechs.com/assets/magazine/brand-cover.png">', head)

body = f'''<main tabindex="-1" id="main"><div class="wrap">
<nav class="breadcrumb" aria-label="Konum"><a href="/">Ana sayfa</a> / <a href="/kunye/">Künye</a></nav>
<article><header class="article-intro"><div class="meta"><span>Editoryal profil</span></div><h1>Acartechs Editör</h1><p>{escape(DESCRIPTION)}</p></header>
<div class="article-layout"><div class="article-text">
<p><strong>“Acartechs Editör”, Acartechs’teki kurumsal yazı imzasıdır; belirli bir kişinin veya doğrulanmamış uzmanlık unvanının yerine geçmez.</strong> Yayın, teknoloji haberleri, kullanım rehberleri ve uygulama notlarını aynı imzayla sunar.</p>
<h2>Kaynak ve anlatım yöntemi</h2>
<p>Haberlerde mümkün olduğunda duyurunun, ürün belgesinin veya araştırmanın aslına bağlantı verilir. Resmî açıklama, yayıncının yorumu ve henüz doğrulanmamış beklenti birbirinden ayrılır. Bir başlığın iddiası kaynak metinde yoksa kesin bilgi gibi aktarılmaz.</p>
<h2>Uygulamalı rehberler</h2>
<p>Bir rehberde işlem adımları veya canlı bir site kontrolü yapıldıysa yazı, kapsamı ve doğrulanabilen sonucu açıklar. Cihaz, uygulama sürümü ya da test koşulu sonucu etkiliyorsa bunlar metinde belirtilir. Gerçek kullanım yapılmayan bir konuda kişisel deneyim iddiası kullanılmaz.</p>
<p><a href="/haber-kapagi-gorunmuyor-acartechs-bilge-gorselini-nasil-duzelttik/">Acartechs’te BİLGE haber görselinin kaybolması üzerine yaptığımız uygulama notunu okuyun →</a></p>
<h2>Hata bildirimi ve düzeltmeler</h2>
<p>Bir yanlışlık gördüyseniz yazının adresini, ilgili cümleyi ve varsa destekleyici kaynağı <a href="mailto:acarr.ffatih@gmail.com">acarr.ffatih@gmail.com</a> adresine iletebilirsiniz. Doğrulanan düzeltmeler yayın ilkelerine göre yapılır; ilk yayın tarihi korunur.</p>
<p><a href="/yayin-ilkeleri/">Yayın ilkeleri</a> · <a href="/kunye/">Künye ve iletişim bilgileri</a></p>
</div><aside><section class="side-panel"><h2>Yayın alanları</h2><a class="side-link" href="/yapay-zeka/">Yapay zekâ</a><a class="side-link" href="/mobil/">Mobil</a><a class="side-link" href="/bilgisayar/">Bilgisayar</a><a class="side-link" href="/yazilim/">Yazılım</a><a class="side-link" href="/oyun/">Oyun</a></section></aside></div></article></div></main>'''
schema = {"@context":"https://schema.org","@type":"Organization","name":"Acartechs Editör","url":"https://acartechs.com/yazar/acartechs-editor/","parentOrganization":{"@type":"Organization","name":"Acartechs","url":"https://acartechs.com/"}}
head = head.replace("</head>", '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + '</script></head>')
target = PUBLIC / SLUG
target.mkdir(parents=True, exist_ok=True)
(target / "index.html").write_text(head + body + footer, "utf-8")
print("Built", target / "index.html")
