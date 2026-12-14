# Veri Dedektifi — Chapter 13: A/B Testing and Experimental Design
# Can ninety people see the difference?
# Kaynak: chapters/en/13-ab-testi.md, satır 145
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
from scipy import stats

rng = np.random.default_rng(99)
n = 90
control = rng.random(n) < 0.10
treatment = rng.random(n) < 0.22

table = np.array([[control.sum(), n - control.sum()],
                  [treatment.sum(), n - treatment.sum()]])
_, p, _, _ = stats.chi2_contingency(table, correction=False)

print("control:", int(control.sum()), "/", n, "=", round(control.mean()*100, 1), "%")
print("treatment:", int(treatment.sum()), "/", n, "=", round(treatment.mean()*100, 1), "%")
print("p:", round(p, 3))
