# Veri Dedektifi — Chapter 7: Hypothesis Testing: Chance or Real?
# Comparing two groups
# Kaynak: chapters/en/07-hipotez-testi.md, satır 164
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
from scipy import stats

rng = np.random.default_rng(11)
a = rng.normal(50.0, 12, 40)
b = rng.normal(50.6, 12, 40)

t, p = stats.ttest_ind(a, b)
print("A mean:", round(a.mean(), 2))
print("B mean:", round(b.mean(), 2))
print("t:", round(t, 3), "| p:", round(p, 3))
