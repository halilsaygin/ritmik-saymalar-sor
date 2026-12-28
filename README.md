# Ritmik Saymalar Sor

**Pardus ETAP (Etkileşimli Tahta)** ve Linux masaüstleri için geliştirilmiş, öğrencilerin ritmik sayma becerisini oyunla geliştiren bir eğitim uygulaması.

## Oyun Nedir?

Ritmik Saymalar Sor, ekranda gösterilen sayıdan yola çıkarak ritmik saymadaki sıradaki sayıyı üç seçenek arasından bulmayı ister. Doğru cevapta sesli ve renkli geri bildirim verilir, yanlış cevap kırmızıyla işaretlenir; kalan süreyi gösteren çubuk yeşilden sarıya, sarıdan kırmızıya döner. Böylece öğrenci hem doğru saymayı hem de hızlı düşünmeyi oyun içinde tekrar eder.

Öğretmen "Yeni Oyun" ekranından sayma düzenini (2'şer, 3'er ... 10'ar), başlangıç sayısını, oyun modunu, soru başına süreyi, hata sınırını ve **Başarı Sınırı**'nı ayarlar. Turu neyin bitireceğini belirleyen Başarı Sınırı'nda toplam süre (varsayılan 60 sn) ve son doğru sınırı (varsayılan 100) bulunur; onay kutusu kaldırılırsa oyun sonsuz oynanır. Ayarlar "Bu ayarı varsayılan yap" ile kalıcı olarak kaydedilebilir. Yeni Oyun penceresi açıkken oyunun sayaçları durur; vazgeçilince kaldığı yerden devam eder, yeni oyun başlatılınca sıfırdan başlar.

## Öne Çıkanlar

- **Ritmik sayma pratiği:** 2'şerden 10'ar kadar dokuz sayma düzeni; 0'dan başlayan sayma veya rastgele başlangıç seçeneği.
- **Üç oyun modu:** Sadece Süreli, Sadece Yanlış Sayılı ve Hem Süreli Hem Yanlış Sayılı (varsayılan).
- **Başarı Sınırı:** Toplam oyun süresi (60 sn) ve son doğru sınırı (100); süre 1 sn, hedef 10'ar adımlarla ayarlanır, kapatılınca oyun sınırsız olur.
- **Varsayılan ayar kilidi:** "Bu ayarı varsayılan yap" işaretlenirse Başarı Sınırı ayarları sonraki açılışlarda korunur; kaldırılınca program varsayılanları geçerli olur.
- **Anlık geri bildirim:** Doğru ve yanlış cevap sesleri, yanlış seçenekte kırmızı vurgu, yeşil–sarı–kırmızı süre çubuğu.
- **Akıllı tahtaya uygun arayüz:** Dokunmatik kullanıma uygun büyük düğmeler, F11 ile tam ekran, üst barda hata / skor / kalan süre rozetleri.

## Ekran Görüntüleri

### Oyun Ekranı

| | |
|---|---|
| ![Oyun ekranı](screenshots/01-oyun-ekrani.png)<br>*2'şer saymada sıradaki sayı sorulur; üst barda hata, skor/hedef ve kalan süre görünür.* | ![Yanlış cevap](screenshots/02-yanlis-cevap.png)<br>*Yanlış cevap kırmızıyla vurgulanır ve hata sayacı artar.* |

### Yeni Oyun ve Başarı Sınırı

| | |
|---|---|
| ![Yeni Oyun](screenshots/03-yeni-oyun.png)<br>*Yeni Oyun ekranı: sayma düzeni, başlangıç sayısı, oyun modu, süre/hata sınırı ve Başarı Sınırı.* | ![Sınırsız oyun](screenshots/04-sinirsiz-oyun.png)<br>*"Sınırı aç" kaldırılınca Başarı Sınırı devre dışı kalır, oyun sonsuz oynanır.* |

### Oyun Sonu

| | |
|---|---|
| ![Oyun sonu](screenshots/05-oyun-sonu.png)<br>*Hedefe ulaşınca ya da süre dolunca toplam skor gösterilir.* | |

## Kimler İçin?

- Ritmik saymayı yeni öğrenen ilkokul ve ortaokul öğrencileri
- Sayma hızını ve doğruluğunu süreyle birlikte geliştirmek isteyenler
- Etkileşimli tahta ve Pardus ETAP kullanan öğretmenler
- Sınıf içi etkinlik ve bireysel pratik için hızlı bir oyun arayanlar

---

*Ritmik Saymalar Sor v1.2.0 — ritmik saymak artık bir oyun.*
