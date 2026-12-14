# Veri Dedektifi — Dedektif Çantası: Python Kurulumu
# İlk tablo: kurulumu doğrulamak
# Kaynak: chapters/tr/00-dedektif-cantasi.md, satır 110
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

df = pd.DataFrame({
    "kisi": ["A", "B", "C", "D", "E"],
    "saat": [4, 7, 6, 9, 5],
    "harcama": [120, 210, 190, 260, 150],
})

print(df.head())
print("\nortalama saat:", round(df.saat.mean(), 1))
print("medyan harcama:", df.harcama.median())
