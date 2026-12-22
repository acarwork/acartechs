"""Build the MarketPOS product explainer in the former guides location."""
from pathlib import Path
import re


def build_marketpos_page(public: Path) -> None:
    home = (public / 'index.html').read_text('utf-8')
    head = home[:home.index('<main')]
    foot = home[home.index('<footer'):]
    head = re.sub(r'<title>.*?</title>', '<title>MarketPOS | Market kasası ve stok yönetimi</title>', head)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="MarketPOS Pro ile barkodlu ve barkodsuz satış, stok takibi ve kasa işlemlerini tek ekranda yönetin.">', head)
    head = re.sub(r'<link rel="canonical"[^>]*>', '<link rel="canonical" href="https://acartechs.com/marketpos/">', head)
    head = re.sub(r'<meta (?:property="og:[^"]+"|name="twitter:[^"]+")[^>]*>', '', head)
    social = '<meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Acartechs"><meta property="og:type" content="website"><meta property="og:title" content="MarketPOS | Market kasası ve stok yönetimi"><meta property="og:description" content="Barkodlu ve barkodsuz satış, stok takibi ve kasa işlemleri MarketPOS Pro ile."><meta property="og:url" content="https://acartechs.com/marketpos/"><meta property="og:image" content="https://acartechs.com/assets/magazine/brand-cover.png"><meta name="twitter:card" content="summary_large_image">'
    head = head.replace('</head>', social + '<link rel="stylesheet" href="/assets/magazine/marketpos.css"></head>')

    body = r'''<main id="main" class="marketpos-page" tabindex="-1">
  <section class="mp-hero">
    <div class="mp-wrap mp-hero-grid">
      <div class="mp-hero-copy">
        <p class="mp-eyebrow mp-launch"><span></span> MARKETPOS PRO · ÇOK YAKINDA KULLANIMA AÇILIYOR</p>
        <p class="mp-eyebrow"><span></span> MARKETPOS PRO · MARKET KASASI</p>
        <h1>Kasada hız.<br><em>İşletmede kontrol.</em></h1>
        <p class="mp-lead">Barkod okutun, barkodsuz ürünü ekleyin, satışı tamamlayın. Ürün ve stok işlemleri aynı anlaşılır akışta.</p>
        <div class="mp-hero-actions"><a class="mp-button mp-button-primary" href="#ozellikler">Özellikleri keşfet <span aria-hidden="true">↓</span></a><a class="mp-button mp-button-quiet" href="/iletisim/">MarketPOS hakkında bilgi alın <span aria-hidden="true">↗</span></a></div>
        <p class="mp-hero-note">Windows için masaüstü kasa uygulaması · Yerel SQLite veritabanı · İnternetsiz kullanım</p>
      </div>
      <div class="mp-visual" role="img" aria-label="Market kasası iş akışını anlatan tanıtım illüstrasyonu">
        <div class="mp-visual-orbit mp-orbit-one"></div><div class="mp-visual-orbit mp-orbit-two"></div>
        <div class="mp-visual-glow"></div>
        <div class="mp-terminal">
          <div class="mp-terminal-top"><span class="mp-mark">MP</span><span>MARKETPOS PRO</span><i>● ● ●</i></div>
          <div class="mp-terminal-status"><span></span> ÇEVRİMDIŞI KASA <b>SQLite</b></div>
          <div class="mp-terminal-content">
            <div class="mp-terminal-left"><small>YENİ SATIŞ <b>·</b> SEPET 1</small><div class="mp-scan"><span>▦</span><div><strong>Barkod okutun</strong><small>Ürün adı veya barkod</small></div><b>↵</b></div><div class="mp-line mp-line-head"><span>ÜRÜN</span><span>ADET</span><span>TOPLAM</span></div><div class="mp-line"><span>Torku Premio Bisküvi</span><span>1</span><b>65,00 ₺</b></div><div class="mp-line"><span>Ülker Gofret 36 g</span><span>2</span><b>25,00 ₺</b></div><div class="mp-terminal-total"><small>TOPLAM TUTAR</small><strong>90,00 <i>₺</i></strong></div></div>
            <div class="mp-terminal-right"><small>HIZLI ÜRÜNLER</small><div class="mp-quick-grid"><span>MEYVE<br>&amp; SEBZE</span><span>EKMEK</span><span>SÜT</span><span>İÇECEK</span><span>ATIŞTIRMALIK</span><span>+ YENİ KISIM</span></div><div class="mp-pay">NAKİT SATIŞI TAMAMLA <b>→</b></div></div>
          </div>
          <div class="mp-terminal-bottom"><span>SEPET 1</span><span>SEPET 2</span><span>＋</span><span>ÜRÜN EKLE</span><span>STOK YÖNETİMİ</span><span>SON SATIŞ / İADE</span></div>
        </div>
        <div class="mp-float mp-float-scan"><span>▥</span><div><b>Barkod hazır</b><small>Ürün bilgisi ekranda</small></div></div>
        <div class="mp-float mp-float-stock"><span>↗</span><div><b>Stok hareketi</b><small>Satışla birlikte güncellenir</small></div></div>
        <p class="mp-visual-caption">MarketPOS iş akışını anlatan tanıtım çizimi · Gerçek uygulama ekran görüntüsü değildir</p>
      </div>
    </div>
    <div class="mp-wrap mp-proof"><div><b>01</b><span><strong>Satış</strong><small>Barkodlu ve barkodsuz ürün</small></span></div><div><b>02</b><span><strong>Stok</strong><small>Giriş, düzeltme ve sayım</small></span></div><div><b>03</b><span><strong>Kasa</strong><small>Ödeme kaydı ve satış geçmişi</small></span></div></div>
  </section>

  <section class="mp-section mp-intro" id="ozellikler"><div class="mp-wrap mp-intro-grid"><div><p class="mp-eyebrow mp-eyebrow-dark">KASADAKİ GÜNLÜK İŞLER İÇİN</p><h2>Ürünü okutun.<br>İşinize devam edin.</h2></div><p>MarketPOS, market kasasında sık yapılan işleri sade bir ekranda toplar. Barkodla hızlı satıştan barkodsuz reyon ürünlerine, stok düzeltmeden satış geçmişine kadar temel akış elinizin altında.</p></div></section>

  <section class="mp-section mp-feature-section"><div class="mp-wrap"><div class="mp-section-heading"><div><p class="mp-eyebrow mp-eyebrow-dark">KASADAN YÖNETİME</p><h2>Her işlem, doğru yerinde.</h2></div><p>Yoğun saatte kasa akışını bölmeden; ürün, stok ve satış kayıtlarına kolayca geçin.</p></div>
    <div class="mp-feature-grid">
      <article class="mp-feature mp-feature-large"><div class="mp-feature-icon">▥</div><p class="mp-feature-label">01 · SATIŞ</p><h3>Barkod okutun, ürün sepete gelsin.</h3><p>Katalogda kayıtlı barkodu taratın veya ürün adını arayın. Adet ve toplamı kasada görün; farklı işlemler için ayrı sepetler kullanın.</p><div class="mp-mini-receipt"><span>ÜRÜN SEPETİ</span><i></i><i></i><i></i><b>TOPLAM <strong>90,00 ₺</strong></b></div></article>
      <article class="mp-feature mp-feature-green"><div class="mp-feature-icon">＋</div><p class="mp-feature-label">02 · BARKODSUZ ÜRÜN</p><h3>Reyon ürününü de kasada ekleyin.</h3><p>Meyve-sebze gibi barkodsuz ürünleri ad, fiyat ve birim bilgisiyle oluşturup hızlı erişim alanına yerleştirin.</p><div class="mp-chip-row"><span>Elma</span><span>Domates</span><span>+ Yeni ürün</span></div></article>
      <article class="mp-feature mp-feature-stock"><div class="mp-feature-icon">▤</div><p class="mp-feature-label">03 · ÜRÜN VE STOK</p><h3>Stok kaydını güncel tutun.</h3><p>Ürün kartlarını düzenleyin, alış ve satış fiyatını yönetin; sayım sonucunu stok düzeltmesi olarak kaydedin.</p><div class="mp-stock-bar"><span>Ürün stoğu</span><b>Stok hareketi</b><i></i></div></article>
      <article class="mp-feature mp-feature-dark"><div class="mp-feature-icon">₺</div><p class="mp-feature-label">04 · ÖDEME</p><h3>Ödeme türünü satışla kaydedin.</h3><p>Nakit, kart kaydı veya veresiye seçin. Müşteri ve veresiye kayıtlarını ayrı bölümden takip edin.</p><div class="mp-pay-tags"><span>Nakit</span><span>Kart kaydı</span><span>Veresiye</span></div></article>
      <article class="mp-feature mp-feature-wide"><div class="mp-feature-icon">◷</div><div><p class="mp-feature-label">05 · TAKİP</p><h3>Geçmiş satış ve iadeye ulaşın.</h3><p>Son satışları inceleyin, işlem geçmişini açın ve gün sonu satış özetini görüntüleyin. Yönetici, kasiyer yetkilerini iş yerine göre düzenleyebilir.</p></div><div class="mp-history"><span><i>✓</i> Satış kaydedildi <b>₺</b></span><span><i>↶</i> İade işlemi <b>…</b></span><span><i>▤</i> Gün sonu özeti <b>↗</b></span></div></article>
    </div>
  </div></section>

  <section class="mp-section mp-flow"><div class="mp-wrap mp-flow-grid"><div><p class="mp-eyebrow">BASİT BİR KASA AKIŞI</p><h2>Üç adımda satış.</h2><p>Kasiyerin ürün ararken menüler arasında kaybolmaması için akışı kısa tuttuk.</p><a class="mp-button mp-button-primary" href="/iletisim/">Ürünü ve akışı sorun <span aria-hidden="true">↗</span></a></div><ol><li><b>1</b><div><h3>Ürünü bulun</h3><p>Barkodu okutun, kodu yazın ya da ürün adına göre arayın.</p></div></li><li><b>2</b><div><h3>Sepeti tamamlayın</h3><p>Adedi düzenleyin, barkodsuz ürünü ekleyin ve toplamı kontrol edin.</p></div></li><li><b>3</b><div><h3>Ödeme türünü kaydedin</h3><p>Nakit, kart kaydı veya veresiye seçerek satışı tamamlayın.</p></div></li></ol></div></section>

  <section class="mp-local"><div class="mp-wrap mp-local-grid"><div class="mp-local-mark"><span>MP</span><i>●</i></div><div><p class="mp-eyebrow mp-eyebrow-dark">İNTERNET OLMASA DA</p><h2>Kasayı yerel bilgisayarınızda kullanın.</h2><p>MarketPOS masaüstü uygulaması SQLite veritabanıyla yerel çalışır. Ürün ve satış kayıtları uygulamanın bulunduğu bilgisayarda tutulur; bunun için internet bağlantısı gerekmez.</p></div><div class="mp-local-facts"><span><b>01</b> Yerel veritabanı</span><span><b>02</b> Masaüstü kullanım</span><span><b>03</b> Çevrimdışı kasa akışı</span></div></div></section>

  <section class="mp-section mp-honest"><div class="mp-wrap mp-honest-grid"><div><p class="mp-eyebrow mp-eyebrow-dark">AÇIK VE NET</p><h2>İşletmenize uygun mu?</h2><p>Beklentiyi doğru kuralım: MarketPOS şu an yerel masaüstü kasa ve stok akışı için hazırlanıyor.</p></div><div class="mp-honest-card"><h3>Bu sayfada anlatılanlar</h3><p>Windows masaüstü kullanımı, yerel SQLite kayıtları, barkodlu ve barkodsuz ürün akışı, satış ve stok yönetimi.</p><hr><h3>Bu sayfanın vaat etmedikleri</h3><p>Bulutlar arası senkronizasyon, çevrimiçi ödeme alma, e-belge/e-fatura gönderimi veya yasal mali fiş entegrasyonu vaat edilmiyor. Dijital satış özeti veya bilgi fişi, mali fiş yerine geçmez.</p></div></div></section>

  <section class="mp-section mp-faq"><div class="mp-wrap mp-faq-grid"><div><p class="mp-eyebrow mp-eyebrow-dark">SIK SORULANLAR</p><h2>Kısa cevaplar.</h2></div><div><details><summary>İnternet kesilirse satış yapabilir miyim?</summary><p>Uygulama yerel SQLite veritabanıyla çalışır; temel kasa akışı internet bağlantısına bağlı değildir.</p></details><details><summary>Barkodsuz ürünü ekleyebilir miyim?</summary><p>Evet. Ürün ekleme ekranında barkodsuz ürün seçip ürün adı, fiyat ve birim bilgilerini girebilirsiniz.</p></details><details><summary>Kart ödemesini uygulama mı alıyor?</summary><p>Hayır. “Kart kaydı” satışta ödeme türünü belirtir; MarketPOS ödeme terminali veya banka işlemi gerçekleştirdiğini iddia etmez.</p></details><details><summary>Satış fişi mali fiş midir?</summary><p>Hayır. Uygulamadaki bilgi fişi ve satış özeti yasal mali fiş ya da e-belge değildir.</p></details></div></div></section>

  <section class="mp-cta"><div class="mp-wrap mp-cta-inner"><span class="mp-cta-mark">MP</span><div><p class="mp-eyebrow">MARKETPOS PRO</p><h2>Kasanızdaki iş akışını sadeleştirin.</h2><p>Uygulama ve kullanım hakkında bilgi almak için bize ulaşın.</p></div><a class="mp-button mp-button-light" href="/iletisim/">İletişime geçin <span aria-hidden="true">↗</span></a></div></section>
</main>'''
    folder = public / 'marketpos'
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'index.html').write_text(head + body + foot, 'utf-8')

    old = public / 'rehberler'
    old.mkdir(parents=True, exist_ok=True)
    redirect_head = re.sub(r'<title>.*?</title>', '<title>MarketPOS | Acartechs</title>', head)
    redirect_head = re.sub(r'<link rel="canonical"[^>]*>', '<link rel="canonical" href="https://acartechs.com/marketpos/">', redirect_head)
    redirect_head = redirect_head.replace('</head>', '<meta http-equiv="refresh" content="0;url=/marketpos/"></head>')
    fallback = '<main id="main"><div class="wrap body-width"><h1>MarketPOS</h1><p>Rehberler bölümü MarketPOS ürün sayfasına taşındı.</p><a class="more-link" href="/marketpos/">MarketPOS sayfasını aç →</a></div></main>'
    (old / 'index.html').write_text(redirect_head + fallback + foot, 'utf-8')
    refresh_marketpos_navigation(public)


def refresh_marketpos_navigation(public: Path) -> None:
    old_path = 'href="/rehberler/"'
    for page in public.rglob('index.html'):
        text = page.read_text('utf-8')
        if '/assets/magazine/site.css' not in text:
            continue
        text = text.replace('placeholder="Haber, rehber veya konu ara…"', 'placeholder="Haber, konu veya araç ara…"')
        text = text.replace('aria-label="Haber, rehber ve araçlarda ara"', 'aria-label="Haber, konu ve araçlarda ara"')
        def rename_link(match: re.Match[str]) -> str:
            link = match.group(0).replace(old_path, 'href="/marketpos/"')
            link = re.sub(r'--category-color:[^"]+', '--category-color:#10b981', link)
            link = re.sub(r'<path d="[^"]+"', '<path d="M3 8h18v13H3zM2 8l2-5h16l2 5M8 8v13m8-13v13M2 12h20"', link)
            link = link.replace('<span>Rehberler</span>', '<span>MarketPOS</span>')
            if page.parent.name != 'marketpos':
                link = link.replace(' class="active" aria-current="page"', '')
            return link
        if old_path in text:
            text = re.sub(r'<a\b(?=[^>]*href="/rehberler/")[^>]*>.*?</a>', rename_link, text, flags=re.S)
        if page.parent.name == 'marketpos':
            def activate_marketpos(match: re.Match[str]) -> str:
                nav = re.sub(r' class="active" aria-current="page"', '', match.group(0))
                return re.sub(r'<a href="/marketpos/"', '<a class="active" aria-current="page" href="/marketpos/"', nav, count=1)
            text = re.sub(r'<nav class="nav wrap"[^>]*>.*?</nav>', activate_marketpos, text, count=1, flags=re.S)
        page.write_text(text, 'utf-8')


if __name__ == '__main__':
    build_marketpos_page(Path(__file__).resolve().parents[1] / 'public')

