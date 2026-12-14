<p align="center">
  <img src="assets/cover.jpg" alt="Veri Dedektifi" width="340">
</p>

# Veri Dedektifi

*Verinin Ardındaki Gerçeği Keşfetmek*

**Mehmet Duran Kaya**

[Türkçe](README.md) · [English](README.en.md)

## Kitap hakkında

Veri her gün önünüze bir iddia koyuyor: "ortalama maaş", "en çok satan ürün", "yüzde 30 daha etkili". Bu kitap, o iddiaların arkasına bakmayı öğretiyor. Bir dedektifin beş sorusuyla başlıyor; ortalamanın hangi durumda yalan söylediğini, dağılımın şeklinin neden ortalamadan daha çok şey anlattığını, bir örneklemin evreni ne kadar temsil ettiğini, korelasyonun neden nedensellik olmadığını ve grafiklerin hangi numaralarla yanılttığını gösteriyor. Her bölümde çalışan bir Python laboratuvarı var: pandas, numpy, matplotlib, scipy ve statsmodels ile aynı adımları kendiniz atıyorsunuz. Sonunda elinizde bir formül değil, bir alışkanlık kalıyor: sayıyı görmeden önce soruyu sormak.

### Kime hitap ediyor

- Veri okuryazarlığını sıfırdan öğrenmek isteyen yetişkinler
- Öğrenciler ve öğretmenler: ders ile gerçek hayat arasındaki köprü
- Yazılımcılar: pandas ve scipy ile istatistiği pratiğe dökmek isteyenler
- Karar vericiler: önüne gelen rapora güvenip güvenemeyeceğini bilmek isteyenler

## Künye

| | |
|---|---|
| Yayın | MDKLogic |
| Bölümler | 15 |
| Sayfa / Pages | 206 |
| Dil / Language | Türkçe |
| Format | EPUB, MOBI, AZW3, TXT, PDF, DOCX |
| Yıl / Year | 2026 |
| Web | [mdklogic.com](https://mdklogic.com) |

## İçindekiler

1. Veri Dedektifi Kimdir?
2. Veriyi Tanımak
3. Ortalama Yalanı
4. Dağılımlar: Verinin Şekli
5. Olasılık: Belirsizliğin Dili
6. Örneklemden Evrene
7. Hipotez Testi: Şans mı, Gerçek mi?
8. Korelasyon: Birlikte Yürüyenler
9. Regresyon: Açıklama İddiası
10. Nedensellik Yanılsaması
11. Grafikler Nasıl Yalan Söyler?
12. Kirli Veri, Eksik Kanıt
13. A/B Testi ve Deney Tasarımı
14. Rapor Yazmak ve Tekrarlanabilirlik
15. Veri Etiği ve Dedektifin Sorumluluğu

**Arka bölümler:** Sonsöz: Dedektif Olarak Kalmak · Kaynakça ve İleri Okumalar · Laboratuvar Dizini

## Alıştırmalar

*Kitaptaki tüm uygulama alıştırmaları, bölüm sırasıyla.*

### 1. Veri Dedektifi Kimdir?

1. Son bir haftada gördüğünüz üç sayısal iddiayı yazın (reklam, haber, sosyal medya
   olabilir). Her biri için beş sorudan en az ikisini cevaplayın.
2. Bir market rafında "en çok satan" etiketi gördünüz. Bu etiketin hangi ölçümü
   kullandığını tahmin edin. Tahmininizi doğrulamak için neye bakardınız?
3. Kendi telefonunuzdaki adım sayısı uygulamasına bakın. Bu sayı "günlük hareketinizi"
   ne kadar iyi temsil ediyor? Hangi hareketler sayılmıyor?

**Düşünme görevi.** Bir arkadaşınıza "veriler yalan söylemez" cümlesini savunun.
Sonra aynı cümleyi çürütün. İki tarafı da yazın. Hangi tarafı yazarken daha çok
zorlandınız? Bu kitap boyunca o zorlandığınız tarafı arayacağız.

### 2. Veriyi Tanımak

1. Kendi telefonunuzdaki bir uygulamanın gösterdiği üç sayıyı seçin. Her biri için
   "bu sütunun" tipi, birimi ve kapsamı nedir? Yazın.
2. Bir market fişini tabloya dönüştürün: sütunlar `ürün`, `adet`, `birim_fiyat`,
   `toplam`. Sonra `toplam = adet × birim_fiyat` kontrolünü yapın. Tutmayan satır var mı?
3. "Ülkemizde ortalama internet hızı 40 Mbps" cümlesini ele alın. Bu sayı hangi tip
   veriden geliyor, birimi ne, kapsamı ne? Beş sorudan hangileri cevaplanabiliyor?

**Düşünme görevi.** Bir arkadaşınız size "5.000 kişilik anket yaptık" diyor. "Kaç
soru sorduk?" diye sorduğunuzda "20" diyor. Sizce bu bir veri setinde 5.000 gözlem mi,
20 değişken mi? İkisini de yazın ve hangisinin ne anlama geldiğini bir cümleyle
açıklayın.

### 3. Ortalama Yalanı

1. Kendi mahallenizdeki beş daire ilanının kirasını not edin. Ortalama ve medyanı
   hesaplayın. Fark var mı? Varsa neden?
2. Bir markette 10 ürünün fiyatını toplayın. Sepet tutarınız ile aynı ürünlerin
   "ortalama fiyatı" aynı şey mi? Neden değil?
3. "Kullanıcılarımız günde ortalama 42 dakika uygulamada kalıyor" cümlesini eleştirin.
   Hangi üç ek bilgiyi isterdiniz?

**Düşünme görevi.** Bir arkadaşınız "bu ay ortalama 3 saat spor yaptım" diyor. Bu sayı
onun sporu ne kadar düzenli yaptığını anlatır mı? Anlatmıyorsa, hangi iki sayıyı daha
istersiniz? Cevabınızı bir cümleyle yazın.

### 4. Dağılımlar: Verinin Şekli

1. Son bir haftadaki günlük adım sayılarınızı yazın. Ortalama, medyan ve IQR hesaplayın.
   Hafta sonu ile hafta içi farklı mı? Histogram çift tepeli mi çıkıyor?
2. Bir market rafındaki 20 ürünün fiyatını not edin. En pahalı ve en ucuz ürünü
   çıkardığınızda ortalama ne kadar değişiyor? Bu, hangi ölçünün daha dayanıklı olduğunu
   gösteriyor?
3. "p99 gecikme 200 ms" cümlesini bir arkadaşınıza, hiç istatistik bilmeyen birine nasıl
   açıklarsınız? İki cümleyle yazın.

**Düşünme görevi.** Bir sınavda sınıf ortalaması 70, medyanı 70 ama dağılım çift tepeli
çıkıyor: bir grup 45 civarında, bir grup 90 civarında. Öğretmen bu sınıfa tek bir
"ortalama 70" notu yazarsa neyi gizlemiş olur? Bu bilgiyi nasıl kullanabilir?

### 5. Olasılık: Belirsizliğin Dili

1. Bir zarla 20 atış yapın. 6 gelme oranını yazın. Beklenen değerden sapma ne kadar?
   Sonra 200 atış yapın. Sapma küçüldü mü?
2. Bir aile hekimliği kliniğinde grip testi %80 duyarlı. Grip mevsiminde nüfusun %20'si
   grip. Test pozitif çıkarsa gerçekten grip olma olasılığı kaç? Aynı hesabı grip
   mevsimi dışında (%1) tekrarlayın.
3. Bir piyango biletinin beklenen değerini hesaplayın. Sonucu bir cümleyle yorumlayın:
   bu bir yatırım mı, bir eğlence harcaması mı?

**Düşünme görevi.** Bir gazetenin "Bu yiyecek kanser riskini %18 artırıyor" başlığını
gördünüz. Bu cümleyi doğru okumak için hangi üç sayıyı isterdiniz? Yazın ve her biri için
"neden bu sayı" sorusunu bir cümleyle cevaplayın.

### 6. Örneklemden Evrene

1. Bir arkadaşınıza "bu şehirde insanlar kahveyi nasıl seviyor" sorusunu sormak için
   nasıl bir örneklem kurardınız? Üç adımda yazın.
2. Bir haber sitesindeki "okuyucu anketi" sonucunu bulun. Kaç kişi katılmış? Örneklem
   yöntemi ne? Sonucu hangi kitleye genelleyebilirsiniz?
3. 400 kişilik bir örneklemde %50 civarı bir oran için hata payı yaklaşık ±%5'tir. Peki
   1.600 kişilik örneklemde kaç olur? (İpucu: karekök.)

**Düşünme görevi.** Bir üniversite "öğrencilerimizin %90'ı memnun" diyor. Anket mezuniyet
töreninde yapılmış. Bu sonucu nasıl bir cümleyle raporlardınız? Mezun olmayan öğrenciler
hakkında ne söyleyebilirsiniz?

### 7. Hipotez Testi: Şans mı, Gerçek mi?

1. Bir arkadaşınız "yeni kahve makinesi daha iyi, 12 kişiye sorduk, 9'u beğendi" diyor.
   Bu bir hipotez testi midir? Ne eksik?
2. Bir çalışan anketinde iki departmanın memnuniyet ortalaması 3,8 ve 4,0 çıktı (5
   üzerinden), p = 0,04. Karar verir misiniz? Hangi ek bilgiyi isterdiniz?
3. "Bu ilaç saç dökülmesini %20 azaltıyor, p < 0,001" cümlesinde hangi sayı eksik?
   Neden önemli?

**Düşünme görevi.** Bir gazete "günde iki kahve içenler daha uzun yaşıyor, p = 0,01"
diyor. Bu sonuç doğru olsa bile hangi üç alternatif açıklama hâlâ mümkün? Yazın.
(Bölüm 10'da bu listenin tamamını göreceksiniz.)

### 8. Korelasyon: Birlikte Yürüyenler

1. Son 10 gündeki uyku sürenizi ve ertesi günkü enerji seviyenizi (1-10) not edin.
   Korelasyon kaç çıkıyor? 10 gözlemde bu sayıya güvenilir mi?
2. Bir gazete grafiğinde iki eğrinin birlikte hareket ettiğini görürseniz, hangi üç
   açıklamayı sırayla düşünürsünüz?
3. "Sıfır korelasyon, bağımsızlık demek değildir" cümlesini bir örnekle açıklayın.
   Örneğiniz doğrusal olmayan bir ilişki içersin.

**Düşünme görevi.** Bir arkadaşınız "kitap okuyan çocuklar daha başarılı, o hâlde çocuğuma
kitap okutmalıyım" diyor. Bu çıkarım hangi noktada sağlam, hangi noktada kırılıyor? İki
cümleyle yazın.

### 9. Regresyon: Açıklama İddiası

1. Kendi harcamalarınızı düşünün. Aylık harcamanızı tek bir değişkenle açıklamaya
   çalışsanız hangisi olurdu? İkinci değişken ne olurdu?
2. "R² = 0,95, o hâlde model mükemmel" diyen birine üç soru sorun.
3. 100 metrekarelik bir evin fiyatını tahmin eden bir model, 400 metrekarelik bir villa
   için neden güvenilmez? Bir cümleyle açıklayın.

**Düşünme görevi.** Bir model "çalışan sayısı arttıkça şirket kârı artıyor" diyor
(katsayı pozitif, R² = 0,7). Bu bir yönetim tavsiyesi olarak kullanılabilir mi? Hangi iki
alternatif açıklama mümkün?

### 10. Nedensellik Yanılsaması

1. Şu üç cümleyi alın ve her biri için mümkün olan üç alternatif açıklamayı yazın:
   "Spor yapanlar daha mutlu", "pahalı okulda okuyanlar daha çok kazanıyor", "erken
   kalkanlar daha üretken".
2. Bir hayatta kalma yanlılığı örneği bulun (kendi hayatınızdan veya haberlerden). Görünmeyen
   grup kim?
3. Simpson paradoksunu bir gazete haberinde arayın. Bulamasanız da, bir örnek kurun.

**Düşünme görevi.** Bir arkadaşınız "ben her sabah soğuk duş alıyorum ve hiç hastalanmıyorum,
demek ki işe yarıyor" diyor. Bu bir kanıt mı? Hangi karşılaştırma grubu eksik? Bu soruyu
ona nasıl sorarsınız — onu kırmadan?

### 11. Grafikler Nasıl Yalan Söyler?

1. Son bir haftada gördüğünüz bir haber grafiğini seçin. Eksen başlangıcını, birimini ve
   kaynağını yazın. Üçünden biri eksikse, grafiği yeniden çizin.
2. Aynı veriyle iki farklı grafik üretin: biri "kriz var", diğeri "her şey yolunda" desin.
   İkisi de dürüst olsun. Nasıl yaptınız?
3. Bir pasta grafiği bulun. Kaç dilim var? Çubuk grafiğe çevrilse hangi bilgi kazanılırdı?

**Düşünme görevi.** Bir sunumda "kullanıcı memnuniyeti %82'den %84'e çıktı" grafiği var.
Grafik, %2'lik farkı dev bir sıçrama gibi gösteriyor. Sunum sahibini uyarır mısınız?
Nasıl bir cümleyle — hem doğru hem nazik?

### 12. Kirli Veri, Eksik Kanıt

1. Kendi telefonunuzdaki kişi listesinde kaç kişinin soyadı yok, kaç kişinin numarası
   ülke koduyla yazılmış? Bir tutarsızlık var mı?
2. Bir anket dosyasında eksik değerleri silmek yerine "bilinmiyor" olarak kodlamanın iki
   avantajını ve bir dezavantajını yazın.
3. Yaş sütununda 999 yerine 0 olan 5 satır var. Bu ne anlama gelebilir? Hangi iki kontrolle
   karar verirsiniz?

**Düşünme görevi.** Bir arkadaşınız "eksik verileri ortalama ile doldurdum, artık eksik
yok" diyor. Ona şu soruyu sorun: *doldurduğun değerlerle gerçek değerleri ayırt
edebiliyor musun?* Edemiyorsa hangi analiz yanlış çıkar?

### 13. A/B Testi ve Deney Tasarımı

1. Bir arkadaşınız web sitesindeki yazı tipini değiştirip "dönüşüm %8 arttı" diyor. Ona
   sırayla hangi dört soruyu sorarsınız?
2. Kendi hayatınızda bir A/B testi tasarlayın: sabah mı akşam mı daha verimli çalışıyorsunuz?
   Nasıl rastgele atama yaparsınız? Kaç gün yeterli?
3. "Test iki gün sürdü ve anlamlı çıktı" cümlesindeki üç problemi yazın.

**Düşünme görevi.** Bir ekip "test yaptık, anlamlı çıkmadı, değişikliği yayına almadık"
diyor. Sizce bu karar doğru mu? Hangi iki ek bilgiyle kararınız değişirdi?

### 14. Rapor Yazmak ve Tekrarlanabilirlik

1. Son bir ayda okuduğunuz bir haberin "sınırlar" bölümünü yazın. Haberde olmayan üç sınırı
   siz ekleyin.
2. Bir arkadaşınıza "veri hash'i nedir" sorusunu iki cümleyle açıklayın.
3. "Satışlar %12 arttı" cümlesini belirsizlik içerecek şekilde yeniden yazın. Aralığı
   uydurun ama genişliğini gerekçelendirin.

**Düşünme görevi.** Bir yönetici size "raporu kısaltın, sınırlar bölümünü çıkarın,
kafa karıştırıyor" diyor. Ne yaparsınız? Sınırları korumanın iş değerini nasıl
açıklarsınız?

### 15. Veri Etiği ve Dedektifin Sorumluluğu

1. Kendi sosyal medya hesabınızdaki herkese açık bilgilerle, sizi tanımayan birinin sizi
   tanımlayıp tanımlayamayacağını düşünün. Hangi üç bilgi yeterli olurdu?
2. Bir belediyenin açık veri portalında "mahalle + tarih + tüketim" varsa, hangi ek
   değişken riski artırır?
3. "Model ayrımcı değil, veri ayrımcı" cümlesine katılıyor musunuz? İki cümleyle savunun
   ya da çürütün.

**Kapanış görevi.** Bu kitaptan aklınızda kalan tek bir refleks seçin. Onu bir cümleye
sıkıştırın ve telefonunuzun not defterine yazın. Sonra bir sonraki haberde o refleksi
kullanın. Kitap orada bitiyor — dedektiflik orada başlıyor.

<sub>15 alıştırma</sub>

## Kod

Kodun tamamı klasörde: [`code/`](code/README.md) — **96 Python dosyası**, 15 bölüm, iki dilde.

| Bölüm | Python | Klasör |
|---|---|---|
| Dedektif Çantası: Python Kurulumu | 2 | [`code/bolum-00/`](code/bolum-00/) |
| 1. Veri Dedektifi Kimdir? | 2 | [`code/bolum-01/`](code/bolum-01/) |
| 2. Veriyi Tanımak | 4 | [`code/bolum-02/`](code/bolum-02/) |
| 3. Ortalama Yalanı | 3 | [`code/bolum-03/`](code/bolum-03/) |
| 4. Dağılımlar: Verinin Şekli | 4 | [`code/bolum-04/`](code/bolum-04/) |
| 5. Olasılık: Belirsizliğin Dili | 2 | [`code/bolum-05/`](code/bolum-05/) |
| 6. Örneklemden Evrene | 2 | [`code/bolum-06/`](code/bolum-06/) |
| 7. Hipotez Testi: Şans mı, Gerçek mi? | 3 | [`code/bolum-07/`](code/bolum-07/) |
| 8. Korelasyon: Birlikte Yürüyenler | 4 | [`code/bolum-08/`](code/bolum-08/) |
| 9. Regresyon: Açıklama İddiası | 4 | [`code/bolum-09/`](code/bolum-09/) |
| 10. Nedensellik Yanılsaması | 2 | [`code/bolum-10/`](code/bolum-10/) |
| 11. Grafikler Nasıl Yalan Söyler? | 2 | [`code/bolum-11/`](code/bolum-11/) |
| 12. Kirli Veri, Eksik Kanıt | 6 | [`code/bolum-12/`](code/bolum-12/) |
| 13. A/B Testi ve Deney Tasarımı | 4 | [`code/bolum-13/`](code/bolum-13/) |
| 14. Rapor Yazmak ve Tekrarlanabilirlik | 2 | [`code/bolum-14/`](code/bolum-14/) |
| 15. Veri Etiği ve Dedektifin Sorumluluğu | 2 | [`code/bolum-15/`](code/bolum-15/) |

## Telif ve lisans

© 2026 Mehmet Duran Kaya. Tüm hakları saklıdır.

Alıştırmalar, kod ve metin, kitabı edinenlerin kendi projelerinde kullanması için paylaşılmıştır; izinsiz çoğaltılıp satılamaz.

<p align="center">
  <img src="assets/logo.svg" alt="MDKLogic" width="88">
</p>
<p align="center"><sub>MDKLogic · <a href="https://mdklogic.com">mdklogic.com</a></sub></p>
