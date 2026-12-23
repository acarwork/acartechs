"""Build the MarketPOS product explainer in the former guides location."""
from pathlib import Path
import re


def build_marketpos_page(public: Path) -> None:
    home = (public / 'index.html').read_text('utf-8')
    head = home[:home.index('<body')]
    head = re.sub(r'<title>.*?</title>', '<title>MarketPOS | Market kasası ve stok yönetimi</title>', head)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="MarketPOS Pro ile barkodlu ve barkodsuz satış, stok takibi ve kasa işlemlerini tek ekranda yönetin.">', head)
    head = re.sub(r'<link rel="canonical"[^>]*>', '<link rel="canonical" href="https://acartechs.com/marketpos/">', head)
    head = re.sub(r'<meta (?:property="og:[^"]+"|name="twitter:[^"]+")[^>]*>', '', head)
    social = '<meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Acartechs"><meta property="og:type" content="website"><meta property="og:title" content="MarketPOS | Market kasası ve stok yönetimi"><meta property="og:description" content="Barkodlu ve barkodsuz satış, stok takibi ve kasa işlemleri MarketPOS Pro ile."><meta property="og:url" content="https://acartechs.com/marketpos/"><meta property="og:image" content="https://acartechs.com/assets/magazine/brand-cover.png"><meta name="twitter:card" content="summary_large_image">'
    head = head.replace('</head>', social + '<link rel="stylesheet" href="/assets/magazine/marketpos.css"></head>')

    body = r'''<body class="marketpos-product-site"><a class="skip" href="#main">İçeriğe geç</a>
  <header class="mp-header"><div class="mp-header-inner">
    <a class="mp-brand" href="/marketpos/" aria-label="MarketPOS ana sayfa"><span class="mp-brand-mark">MP</span><span>MarketPOS<small>PRO</small></span></a>
    <button class="mp-menu-toggle" type="button" aria-expanded="false" aria-controls="mp-primary-nav"><span class="mp-menu-icon" aria-hidden="true">☰</span> Menü</button>
    <nav class="mp-nav" id="mp-primary-nav" aria-label="MarketPOS sayfa menüsü"><a href="#ozellikler">Özellikler</a><a href="#nasil-calisir">Nasıl Çalışır</a><a href="#sss">Sık Sorulanlar</a><a href="#iletisim">İletişim</a></nav>
    <a class="mp-return" href="/">Acartechs'e dön <span aria-hidden="true">↗</span></a>
  </div></header>
  <div class="mp-modal-backdrop" id="mp-coming-soon" hidden>
    <section class="mp-modal" role="dialog" aria-modal="true" aria-labelledby="mp-modal-title" aria-describedby="mp-modal-copy" tabindex="-1">
      <button class="mp-modal-close" type="button" aria-label="Pencereyi kapat">×</button>
      <div class="mp-modal-content">
        <a class="mp-modal-brand" href="/marketpos/" aria-label="MarketPOS"><span class="mp-modal-mark">MP</span><span>MarketPOS<small>PRO</small></span></a>
        <h2 id="mp-modal-title">Çok Yakında</h2>
        <p id="mp-modal-copy">MarketPOS Pro kullanıma açılmaya hazırlanıyor.</p>
        <a class="mp-modal-action" href="/iletisim/">Bilgi alın <span aria-hidden="true">↗</span></a>
        <a class="mp-modal-dismiss" href="#main">Sayfayı incele</a>
      </div>
    </section>
  </div>
<main id="main" class="marketpos-page" tabindex="-1">
  <section class="mp-hero">
    <div class="mp-wrap mp-hero-grid">
      <div class="mp-hero-copy">
        <p class="mp-eyebrow mp-eyebrow-dark"><span></span> MARKETPOS PRO · MARKET KASASI</p>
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

  <section class="mp-section mp-flow" id="nasil-calisir"><div class="mp-wrap mp-flow-grid"><div><p class="mp-eyebrow">BASİT BİR KASA AKIŞI</p><h2>Üç adımda satış.</h2><p>Kasiyerin ürün ararken menüler arasında kaybolmaması için akışı kısa tuttuk.</p><a class="mp-button mp-button-primary" href="#iletisim">Ürünü ve akışı sorun <span aria-hidden="true">↗</span></a></div><ol><li><b>1</b><div><h3>Ürünü bulun</h3><p>Barkodu okutun, kodu yazın ya da ürün adına göre arayın.</p></div></li><li><b>2</b><div><h3>Sepeti tamamlayın</h3><p>Adedi düzenleyin, barkodsuz ürünü ekleyin ve toplamı kontrol edin.</p></div></li><li><b>3</b><div><h3>Ödeme türünü kaydedin</h3><p>Nakit, kart kaydı veya veresiye seçerek satışı tamamlayın.</p></div></li></ol></div></section>

  <section class="mp-local"><div class="mp-wrap mp-local-grid"><div class="mp-local-mark"><span>MP</span><i>●</i></div><div><p class="mp-eyebrow mp-eyebrow-dark">İNTERNET OLMASA DA</p><h2>Kasayı yerel bilgisayarınızda kullanın.</h2><p>MarketPOS masaüstü uygulaması SQLite veritabanıyla yerel çalışır. Ürün ve satış kayıtları uygulamanın bulunduğu bilgisayarda tutulur; bunun için internet bağlantısı gerekmez.</p></div><div class="mp-local-facts"><span><b>01</b> Yerel veritabanı</span><span><b>02</b> Masaüstü kullanım</span><span><b>03</b> Çevrimdışı kasa akışı</span></div></div></section>

  <section class="mp-section mp-honest"><div class="mp-wrap mp-honest-grid"><div><p class="mp-eyebrow mp-eyebrow-dark">AÇIK VE NET</p><h2>İşletmenize uygun mu?</h2><p>Beklentiyi doğru kuralım: MarketPOS şu an yerel masaüstü kasa ve stok akışı için hazırlanıyor.</p></div><div class="mp-honest-card"><h3>Bu sayfada anlatılanlar</h3><p>Windows masaüstü kullanımı, yerel SQLite kayıtları, barkodlu ve barkodsuz ürün akışı, satış ve stok yönetimi.</p><hr><h3>Bu sayfanın vaat etmedikleri</h3><p>Bulutlar arası senkronizasyon, çevrimiçi ödeme alma, e-belge/e-fatura gönderimi veya yasal mali fiş entegrasyonu vaat edilmiyor. Dijital satış özeti veya bilgi fişi, mali fiş yerine geçmez.</p></div></div></section>

  <section class="mp-section mp-faq" id="sss"><div class="mp-wrap mp-faq-grid"><div><p class="mp-eyebrow mp-eyebrow-dark">SIK SORULANLAR</p><h2>Kısa cevaplar.</h2></div><div><details><summary>İnternet kesilirse satış yapabilir miyim?</summary><p>Uygulama yerel SQLite veritabanıyla çalışır; temel kasa akışı internet bağlantısına bağlı değildir.</p></details><details><summary>Barkodsuz ürünü ekleyebilir miyim?</summary><p>Evet. Ürün ekleme ekranında barkodsuz ürün seçip ürün adı, fiyat ve birim bilgilerini girebilirsiniz.</p></details><details><summary>Kart ödemesini uygulama mı alıyor?</summary><p>Hayır. “Kart kaydı” satışta ödeme türünü belirtir; MarketPOS ödeme terminali veya banka işlemi gerçekleştirdiğini iddia etmez.</p></details><details><summary>Satış fişi mali fiş midir?</summary><p>Hayır. Uygulamadaki bilgi fişi ve satış özeti yasal mali fiş ya da e-belge değildir.</p></details></div></div></section>

  <section class="mp-cta" id="iletisim"><div class="mp-wrap mp-cta-inner"><span class="mp-cta-mark">MP</span><div><p class="mp-eyebrow">MARKETPOS PRO</p><h2>Kasanızdaki iş akışını sadeleştirin.</h2><p>Uygulama ve kullanım hakkında bilgi almak için bize ulaşın.</p></div><a class="mp-button mp-button-light" href="/iletisim/">İletişime geçin <span aria-hidden="true">↗</span></a></div></section>
</main>
<footer class="mp-footer"><div class="mp-footer-inner"><a class="mp-footer-brand" href="/marketpos/">MarketPOS</a><span>bir Acartechs ürünü</span><nav aria-label="MarketPOS alt bilgisi"><a href="/iletisim/">İletişim</a><a href="/gizlilik-politikasi/">Gizlilik</a><a href="/cerez-politikasi/">Çerezler</a></nav></div></footer>
<script>(function(){var button=document.querySelector('.mp-menu-toggle');var nav=document.querySelector('#mp-primary-nav');if(button&&nav){button.addEventListener('click',function(){var open=button.getAttribute('aria-expanded')==='true';button.setAttribute('aria-expanded',String(!open));nav.classList.toggle('is-open',!open)});nav.addEventListener('click',function(event){if(event.target.closest('a')){button.setAttribute('aria-expanded','false');nav.classList.remove('is-open')}});document.addEventListener('keydown',function(event){if(event.key==='Escape'){button.setAttribute('aria-expanded','false');nav.classList.remove('is-open')}})}var backdrop=document.querySelector('#mp-coming-soon');var dialog=backdrop&&backdrop.querySelector('.mp-modal');var close=backdrop&&backdrop.querySelector('.mp-modal-close');var dismiss=backdrop&&backdrop.querySelector('.mp-modal-dismiss');if(!backdrop||!dialog||!close)return;var key='marketpos-coming-soon-dismissed';var previousFocus=null;function storageHasDismissed(){try{return sessionStorage.getItem(key)==='1'}catch(error){return false}}function closeModal(){if(backdrop.hidden)return;backdrop.hidden=true;document.documentElement.classList.remove('mp-modal-open');document.body.classList.remove('mp-modal-open');try{sessionStorage.setItem(key,'1')}catch(error){}if(previousFocus&&previousFocus.isConnected)previousFocus.focus();else document.querySelector('#main').focus()}function openModal(){if(storageHasDismissed())return;previousFocus=document.activeElement===document.body?document.querySelector('#main'):document.activeElement;backdrop.hidden=false;document.documentElement.classList.add('mp-modal-open');document.body.classList.add('mp-modal-open');close.focus()}close.addEventListener('click',closeModal);if(dismiss)dismiss.addEventListener('click',function(event){event.preventDefault();closeModal()});backdrop.addEventListener('click',function(event){if(event.target===backdrop)closeModal()});document.addEventListener('focusin',function(event){if(!backdrop.hidden&&!dialog.contains(event.target))close.focus()});document.addEventListener('keydown',function(event){if(backdrop.hidden)return;if(event.key==='Escape'){event.preventDefault();closeModal();return}if(event.key!=='Tab')return;var items=Array.prototype.slice.call(dialog.querySelectorAll('a[href],button:not([disabled]),[tabindex]:not([tabindex="-1"])')).filter(function(item){return !item.hidden&&item.getClientRects().length});if(!items.length){event.preventDefault();dialog.focus();return}var first=items[0],last=items[items.length-1];if(event.shiftKey&&document.activeElement===first){event.preventDefault();last.focus()}else if(!event.shiftKey&&document.activeElement===last){event.preventDefault();first.focus()}});openModal()})();</script>
</body></html>'''
    folder = public / 'marketpos'
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'index.html').write_text(head + body, 'utf-8')


if __name__ == '__main__':
    build_marketpos_page(Path(__file__).resolve().parents[1] / 'public')

