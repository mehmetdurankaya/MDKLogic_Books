# Veri Dedektifi — Bölüm 5: Olasılık: Belirsizliğin Dili
# Zar gerçekten adil mi?
# Kaynak: chapters/tr/05-olasilik.md, satır 162
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np

rng = np.random.default_rng(7)
zarlar = rng.integers(1, 7, 10000)
print("6 gelme oranı:", round((zarlar == 6).mean(), 3))
print("beklenen     :", round(1/6, 3))
