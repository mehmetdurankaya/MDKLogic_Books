# Veri Dedektifi — The Detective's Kit: Installing Python
# First table: verifying the installation
# Kaynak: chapters/en/00-dedektif-cantasi.md, satır 108
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

df = pd.DataFrame({
    "person": ["A", "B", "C", "D", "E"],
    "hours": [4, 7, 6, 9, 5],
    "spend": [120, 210, 190, 260, 150],
})

print(df.head())
print("\nmean hours:", round(df.hours.mean(), 1))
print("median spend:", df.spend.median())
