# Veri Dedektifi — Bölüm 7: Hipotez Testi: Şans mı, Gerçek mi?
# İki grubu karşılaştırmak
# Kaynak: chapters/tr/07-hipotez-testi.md, satır 163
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
print("A ortalama:", round(a.mean(), 2))
print("B ortalama:", round(b.mean(), 2))
print("t:", round(t, 3), "| p:", round(p, 3))
