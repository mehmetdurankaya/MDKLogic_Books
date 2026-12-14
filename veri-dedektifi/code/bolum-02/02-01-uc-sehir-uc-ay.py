# Veri Dedektifi — Bölüm 2: Veriyi Tanımak
# Üç şehir, üç ay
# Kaynak: chapters/tr/02-veriyi-tanimak.md, satır 163
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd
from io import StringIO

metin = """sehir,ay,ay_adi,ortalama_sicaklik,gunesli_gun,istasyon
Istanbul,1,Ocak,6.1,8,Kadikoy
Istanbul,2,Subat,6.6,9,Kadikoy
Istanbul,3,Mart,8.4,12,Kadikoy
Izmir,1,Ocak,9.3,14,Konak
Izmir,2,Subat,10.1,15,Konak
Izmir,3,Mart,12.6,19,Konak
Ankara,1,Ocak,1.6,9,Cankaya
Ankara,2,Subat,3.1,11,Cankaya
Ankara,3,Mart,7.5,15,Cankaya"""

df = pd.read_csv(StringIO(metin))
print(df.head(3))
print("\nŞekil:", df.shape)
