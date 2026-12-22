# Taslak: Bir haber kapağı açılmadığında neyi kontrol ettik?

**Durum:** Editoryal taslak; yayında değil.  
**İçerik türü:** Acartechs’te yaşanmış teknik sorun üzerinden uygulamalı rehber.  
**Örnek:** TÜBİTAK BİLGEM’in BİLGE modelleri haberindeki kapak görseli.

Bir haber kartında başlık ve özet doğru görünürken kapak alanının boş kalması, yalnızca görsel bir kusur değildir. Ana sayfadaki manşet, kategori kartı ve haberin kendisi aynı görsel yolunu kullanmıyorsa okuyucu bir yerde boş çerçeve, başka yerde eski bir resim görebilir. Acartechs’te BİLGE modelleri haberinin kapağında bu sorunla karşılaştık.

Önce görsel adresini sayfanın kendisinden ayırdık. Haber metninin ve görsel dosyasının ayrı ayrı açılıp açılmadığını kontrol ettik. Böylece sorunun haber HTML’inde mi, görsel adresinde mi olduğunu belirledik. Görselin kaynağı TÜBİTAK’ın ilgili tanıtım sayfasıydı; kaynak bağlantısını haber içinde koruduk.

Sonra resmin sitede kullanılabilecek kopyasını `assets/magazine` altında barındırdık ve haber kapağını bu yerel dosyaya bağladık. Aynı dosya yolunun makale, ana sayfa ve haber listesinde kullanıldığını kontrol ettik. Dosyanın sunucudan başarılı yanıt verdiğini ve sayfaların eski adresi göstermediğini doğruladık.

Bu yaklaşım her görsel için otomatik çözüm değildir. Önce kullanım hakkı ve kaynak belirlenmeli; üçüncü taraf görselini indirip yeniden yayımlamak her durumda uygun olmaz. Yerel kopya kullanıldığında dosya boyutu, alternatif metin, en-boy oranı ve kaynak kaydı da kontrol edilmelidir. Görselin yapay zekâyla üretilmiş veya temsili olması hâlinde, gerçek ürün fotoğrafı gibi sunulmamalıdır.

### Yayın öncesi kontrol

- Görsel adresini doğrudan açıp yanıtı kontrol et.
- Haber, ana sayfa ve kategori kartlarında aynı doğru yolu kullan.
- Kırpma ve oranı masaüstü ile mobilde kontrol et.
- Kaynak ve kullanım koşullarını koru; doğrulanamayan görseli yayımlama.
- Görsel metni taşıyorsa, metnin mobil kartta okunup okunmadığını ayrıca kontrol et.

**Kaynak:** [TÜBİTAK Bilim ve Teknik — Türkiye’nin büyük dil modeli TÜBİTAK BİLGE genel kullanıma açılıyor](https://bilimteknik.tubitak.gov.tr/turkiyenin-buyuk-dil-modeli-tubitak-bilge-genel-kullanima-aciliyor/)

**Editoryal not:** Yayına alınmadan önce görsel kullanım izni ve tüm cihazlarda canlı görünümü yeniden teyit edilecek. Bu taslak, yaşanmış Acartechs vakası ve mevcut site dosyaları üzerinden yazıldı; kullanıcıya ait kişisel deneyim iddiası içermez.
