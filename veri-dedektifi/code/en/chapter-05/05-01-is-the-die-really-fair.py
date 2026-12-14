# Veri Dedektifi — Chapter 5: Probability: The Language of Uncertainty
# Is the die really fair?
# Kaynak: chapters/en/05-olasilik.md, satır 164
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np

rng = np.random.default_rng(7)
dice = rng.integers(1, 7, 10000)
print("share of 6s:", round((dice == 6).mean(), 3))
print("expected    :", round(1/6, 3))
