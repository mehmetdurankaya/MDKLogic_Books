# Veri Dedektifi — Bölüm 6: Örneklemden Evrene
# Merkezi limit teoremi
# Kaynak: chapters/tr/06-orneklemden-evrene.md, satır 163
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
from scipy import stats

rng = np.random.default_rng(2024)
evren = rng.exponential(10, 1_000_000)   # çarpık evren
print("evren ortalaması:", round(evren.mean(), 2),
      "| çarpıklık:", round(stats.skew(evren), 2))

for n in (2, 10, 100, 1000):
    ortalamalar = [rng.choice(evren, n).mean() for _ in range(2000)]
    print(f"n={n:5d} -> std: {np.std(ortalamalar):.2f} | çarpıklık: {stats.skew(ortalamalar):.2f}")
