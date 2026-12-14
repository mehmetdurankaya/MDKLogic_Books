# Veri Dedektifi — Chapter 9: Regression: The Claim of Explanation
# The single-variable model
# Kaynak: chapters/en/09-regresyon.md, satır 144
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
    "sqm": rng.integers(60, 220, n),
    "central": rng.choice([0, 1], n, p=[0.7, 0.3]),
    "age": rng.integers(0, 60, n),
})
df["price"] = (500_000 + 45_000 * df.sqm + 400_000 * df.central
               - 8_000 * df.age + rng.normal(0, 900_000, n))
