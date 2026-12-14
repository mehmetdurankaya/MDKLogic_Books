# Veri Dedektifi — Bölüm 6: Örneklemden Evrene
# Merkezi limit teoremi
# Kaynak: chapters/tr/06-orneklemden-evrene.md, satır 159
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
from scipy import stats

rng = np.random.default_rng(2024)
evren = rng.normal(170, 10, 1_000_000)
print("evren ortalaması:", round(evren.mean(), 2))

for n in (10, 100, 1000):
    ortalamalar = [rng.choice(evren, n).mean() for _ in range(2000)]
    print(f"n={n:5d} -> ortalamaların std'si: {np.std(ortalamalar):.2f}")
