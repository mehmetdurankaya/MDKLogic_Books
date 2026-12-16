# Veri Dedektifi — Bölüm 8: Korelasyon: Birlikte Yürüyenler
# Korelasyon katsayısı
# Kaynak: chapters/tr/08-korelasyon.md, satır 131
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
import pandas as pd

rng = np.random.default_rng(5)
sicaklik = np.arange(10, 40, 2)
dondurma = 20 + 4.5 * sicaklik + rng.normal(0, 12, len(sicaklik))
bogulma = 2 + 0.35 * sicaklik + rng.normal(0, 3, len(sicaklik))

df = pd.DataFrame({"sicaklik": sicaklik, "dondurma": dondurma,
                   "bogulma": bogulma})
print(df.corr().round(2))
