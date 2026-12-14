# Veri Dedektifi — Bölüm 9: Regresyon: Açıklama İddiası
# Tek değişkenli model
# Kaynak: chapters/tr/09-regresyon.md, satır 142
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
import pandas as pd
import statsmodels.api as sm

rng = np.random.default_rng(21)
n = 200
df = pd.DataFrame({
    "metrekare": rng.integers(60, 220, n),
    "merkez": rng.choice([0, 1], n, p=[0.7, 0.3]),
    "bina_yasi": rng.integers(0, 60, n),
})
df["fiyat"] = (500_000 + 45_000 * df.metrekare + 400_000 * df.merkez
               - 8_000 * df.bina_yasi + rng.normal(0, 900_000, n))
