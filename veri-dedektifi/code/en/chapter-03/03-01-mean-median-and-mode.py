# Veri Dedektifi — Chapter 3: The Average Lie
# Mean, median and mode
# Kaynak: chapters/en/03-ortalama-yalani.md, satır 150
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd
from scipy import stats

income = [18, 22, 24, 25, 27, 29, 31, 33, 35, 38,
          42, 47, 52, 61, 75, 95, 130, 240, 850, 4200]
s = pd.Series(income, name="monthly_income")

print("n        :", len(s))
print("mean     :", round(s.mean(), 1))
print("median   :", round(s.median(), 1))
print("trimmed  :", round(stats.trim_mean(s, 0.1), 1))
