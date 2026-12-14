# Veri Dedektifi — Chapter 6: From Sample to Population
# The central limit theorem
# Kaynak: chapters/en/06-orneklemden-evrene.md, satır 157
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
from scipy import stats

rng = np.random.default_rng(2024)
universe = rng.normal(170, 10, 1_000_000)
print("population mean:", round(universe.mean(), 2))

for n in (10, 100, 1000):
    means = [rng.choice(universe, n).mean() for _ in range(2000)]
    print(f"n={n:5d} -> std of the means: {np.std(means):.2f}")
