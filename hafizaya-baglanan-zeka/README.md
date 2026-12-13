<p align="center">
  <img src="assets/cover.jpg" alt="Hafızaya Bağlanan Zekâ" width="340">
</p>

# Hafızaya Bağlanan Zekâ

*Yapay zekâya dışarıdan hafıza kazandırmanın bilimsel ve pratik rehberi (RAG)*

**Mehmet Duran Kaya**

[Türkçe](README.md) · [English](README.en.md)

## Kitap hakkında

Yapay zekâ her şeyi bilir ama hiçbir şeyi hatırlamaz — çünkü konuşma bitince elindeki her şey silinir. Bu kitap, o boşluğu kendi elinizle doldurmanın rehberi: bir modelin neden unuttuğunu, bilginin nasıl parçalanıp anlam vektörlerine dönüştüğünü ve dışarıdan hafıza (RAG) kuran otuz satırlık bir hattın nasıl çalıştığını adım adım gösteriyor. Sonunda sistemi ölçmeyi, ucuzlatmayı, güvenli hale getirmeyi ve otuz günlük bir planla üretime almayı da öğreniyorsunuz. Teoriden değil, çalışan koddan başlıyor.

### Kime hitap ediyor

- Yapay zekâ meraklıları: kavramları sezgiyle anlamak isteyenler
- Yazılım geliştiriciler: kendi RAG hattını kurmak isteyenler
- Bilgisayar mühendisliği öğrencileri: ders ile üretim arasındaki köprü
- Profesyoneller: iş süreçlerine hafızalı asistan katmak isteyenler

## Künye

| | |
|---|---|
| Yayın | MDKLogic |
| Bölümler | 18 |
| Sayfa / Pages | 502 |
| Dil / Language | Türkçe |
| Format | EPUB, MOBI, AZW3, TXT, PDF, DOCX |
| Yıl / Year | 2026 |
| Web | [mdklogic.com](https://mdklogic.com) |

## İçindekiler

1. Merhaba, Ben Bir Dil Modeliyim — Ama Sizi Hatırlamıyorum
2. İnsan Nasıl Hatırlar, Makine Neden Hatırlamaz
3. Bağlam Penceresi: Zekânın Masası Ne Kadar Büyük?
4. Kelimeler Sayıya Dönüşünce: Gömme Vektörleri
5. "Yakın" Ne Demek? Benzerliğin Ölçüsü
6. Bir Kitabı Nasıl Bölersin: Parçalama Sanatı
7. Hafızanın Dolabı: Vektör Veritabanları
8. İlk Çalışan Sistem: Otuz Satırda Hafıza
9. Doğru Parçayı Bulmak: Getirme Kalitesi
10. Modelin Eline Ne Veriyoruz: Prompt ve Dayanak
11. İki Arama Birden: Hibrit Getirme ve Yeniden Sıralama
12. "İyi Çalışıyor" Demek Yetmez: Değerlendirme
13. Para, Saniye ve Ölçek
14. Gizlilik, Güvenlik ve Telif
15. İlişkilerin Haritası: Grafik RAG
16. Hatırlayan Ajan: Kısa ve Uzun Dönem Hafıza
17. Sadece Metin Değil: Görsel, Ses, Tablo
18. Kendi Hafızanı Kur: 30 Günlük Yol Haritası

## Alıştırmalar

*Kitaptaki tüm uygulama alıştırmaları, bölüm sırasıyla.*

### 1. Merhaba, Ben Bir Dil Modeliyim — Ama Sizi Hatırlamıyorum

Kullandığınız herhangi bir dil modeline şunu sorun:

1. "Benim adım X, bugün İzmir'de hava nasıl?" Ardından aynı sohbette ekleyin:
   "Adımı hatırlıyor musun?"
2. Sohbeti kapatıp yeni bir sohbet açın. "Benim adımı hatırlıyor musun?" diye sorun.
3. İkinci denemede bir şirket süreç belgesi yükleyip, belgede açıkça yazan bir
   maddeyi sorun. Sonra o belgeyi kaldırıp aynı soruyu tekrar sorun.

Göreceğiniz şey şu: aynı konuşma içinde bilgi tutulabiliyor, konuşma bitince
kayboluyor. Belge yüklüyken cevap isabetli, belge yokken genel bir tahmine dönüyor.

### 2. İnsan Nasıl Hatırlar, Makine Neden Hatırlamaz

Deney 1 — Yeniden yazma. On beş yıl önceki bir günü hatırlayın. Ayrıntıları
yazın: nerede, kiminle, ne giymiştiniz, ne konuşmuştunuz. Bir hafta sonra aynı günü
yeniden yazın. İki metni karşılaştırın. Farklar sizin hafızanızın "kayıt" değil
"yeniden kurma" olduğunun kanıtıdır.

Deney 2 — İpucu. Aklınıza bir kelime getirin (örneğin "deniz"). Otuz saniye
boyunca onunla ilgili ne gelirse not edin. Sonra "deniz" yerine "tuz" ile başlayın.
Aynı ağın farklı dallarına girdiğinizi göreceksiniz. Başlangıç noktası, gideceğiniz
yeri belirliyor.

Deney 3 — Bağlam. Bir arkadaşınıza çocukluk şehrini sorun. Sonra ona o şehirde
bir sokak adı verin. İkinci durumda çok daha fazla ayrıntı anlatacaktır. Bağlam,
aramayı açıyor.

### 3. Bağlam Penceresi: Zekânın Masası Ne Kadar Büyük?

Deney 1 — Token sayın. Bir metin parçasını modelin tokenizer'ıyla sayın. Aynı
metnin kelime sayısıyla token sayısı arasındaki farkı görün. Türkçede farkın
İngilizceden büyük olduğunu fark edeceksiniz.

Deney 2 — Sessiz kesme. Uzun bir belgeyi modele verin ve belgenin ortasındaki bir
ayrıntıyı sorun. Sonra aynı ayrıntıyı belgenin başına taşıyıp tekrar sorun. İki
cevabı karşılaştırın. Fark, pencerenin değil düzenin sonucu.

Deney 3 — Gürültü. Aynı soruyu önce 3 parçayla, sonra 20 parçayla sorun. 20
parçayla cevabın daha iyi olmadığını, hatta bazen bozulduğunu göreceksiniz. Fazla
bağlam, daha iyi bağlam değil.

### 4. Kelimeler Sayıya Dönüşünce: Gömme Vektörleri

Karar tablosu. Kendi projeniz için dört satırı doldurun: dil, metin uzunluğu,
çalışma yeri, çapraz dil ihtiyacı. Sonra üç aday modeli aynı 20 soruyla test edin.
Hangisinin doğru parçayı ilk 3'e soktuğunu sayın. Seçimi ölçüm yapsın, popülerlik
değil.

### 6. Bir Kitabı Nasıl Bölersin: Parçalama Sanatı

Sıralama: Eğer belgenizde başlık/madde varsa yapı tabanlı seçin. Yoksa cümle
tabanlı. Sabit boyutu yalnızca ilk deneme için kullanın. Anlamsal parçalamayı, diğer
üçü ölçüldükten ve yetersiz kaldıktan sonra deneyin.

### 7. Hafızanın Dolabı: Vektör Veritabanları

Plan: İndeksi iki kopya hâlinde tutun: canlı ve gölge. Yeni kopyayı arka planda
kurun, hazır olunca tek adımda geçin. Böylece kesinti olmaz ve geri dönüş kapısı açık
kalır.

### 8. İlk Çalışan Sistem: Otuz Satırda Hafıza

RAG hatalarını ayırmanın tek yolu, **ara adımı görmek**tir. Cevaba bakıp "kötü" demek
işe yaramaz. Getirilen parçalara bakmak gerekir. Parça doğruysa sorun üretimde; parça
yanlışsa sorun getirmede.

### 9. Doğru Parçayı Bulmak: Getirme Kalitesi

Sıra her zaman aynı: önce hangi şerit olduğunu belirle, sonra o şeridin çözümünü uygula.
Şeridi belirlemeden çözüm uygulamak, ilaçları karıştırmak gibi.

### 10. Modelin Eline Ne Veriyoruz: Prompt ve Dayanak

Doğruluk yüksek, sadakat düşük olabilir. Yani cevap doğru ama kaynak onu desteklemiyor.
Bu, en sinsi durum: sistem doğru cevap veriyor, ama yanlış nedenle. Ve kaynak
değiştiğinde cevap da bozulur.

<sub>9 alıştırma</sub>

## Kitabı edin

- Baskı ve e-kitap: yakında.

- [mdklogic.com](https://mdklogic.com)

## Kod

Kodun tamamı klasörde: [`code/`](code/README.md) — **54 Python dosyası**, 9 bölüm.

| Bölüm | Python | Klasör |
|---|---|---|
| 3. Bağlam Penceresi: Zekânın Masası Ne Kadar Büyük? | 1 | [`code/bolum-03/`](code/bolum-03/) |
| 7. Hafızanın Dolabı: Vektör Veritabanları | 1 | [`code/bolum-07/`](code/bolum-07/) |
| 8. İlk Çalışan Sistem: Otuz Satırda Hafıza | 8 | [`code/bolum-08/`](code/bolum-08/) |
| 9. Doğru Parçayı Bulmak: Getirme Kalitesi | 4 | [`code/bolum-09/`](code/bolum-09/) |
| 10. Modelin Eline Ne Veriyoruz: Prompt ve Dayanak | 1 | [`code/bolum-10/`](code/bolum-10/) |
| 11. İki Arama Birden: Hibrit Getirme ve Yeniden Sıralama | 6 | [`code/bolum-11/`](code/bolum-11/) |
| 12. "İyi Çalışıyor" Demek Yetmez: Değerlendirme | 2 | [`code/bolum-12/`](code/bolum-12/) |
| 14. Gizlilik, Güvenlik ve Telif | 3 | [`code/bolum-14/`](code/bolum-14/) |
| 15. İlişkilerin Haritası: Grafik RAG | 1 | [`code/bolum-15/`](code/bolum-15/) |

## Telif ve lisans

© 2026 Mehmet Duran Kaya. Tüm hakları saklıdır.

Alıştırmalar ve metin, kitabı edinenlerin kendi projelerinde kullanması için paylaşılmıştır; izinsiz çoğaltılıp satılamaz.

<p align="center">
  <img src="assets/logo.svg" alt="MDKLogic" width="88">
</p>
<p align="center"><sub>MDKLogic · <a href="https://mdklogic.com">mdklogic.com</a></sub></p>
