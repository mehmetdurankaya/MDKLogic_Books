# Veri Dedektifi — Bölüm 1: Veri Dedektifi Kimdir?
# Küçük bir tablo kurmak
# Kaynak: chapters/tr/01-dedektif-kimdir.md, satır 208
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

from io import StringIO
import pandas as pd

metin = """tarih,sehir,sicaklik_c
2024-06-01,Istanbul,24.1
2024-06-01,Izmir,29.4
2024-06-01,Ankara,22.8"""

df = pd.read_csv(StringIO(metin))
print(df)
print("\nSatır ve sütun sayısı:", df.shape)
print("Sütunlar:", list(df.columns))
