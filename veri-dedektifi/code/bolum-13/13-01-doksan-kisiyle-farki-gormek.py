# Veri Dedektifi — Bölüm 13: A/B Testi ve Deney Tasarımı
# 90 kişiyle farkı görebilir miyiz?
# Kaynak: chapters/tr/13-ab-testi.md, satır 145
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
from scipy import stats

rng = np.random.default_rng(99)
n = 90
kontrol = rng.random(n) < 0.10
tedavi = rng.random(n) < 0.22

tablo = np.array([[kontrol.sum(), n - kontrol.sum()],
                  [tedavi.sum(), n - tedavi.sum()]])
_, p, _, _ = stats.chi2_contingency(tablo, correction=False)

print("kontrol:", int(kontrol.sum()), "/", n, "=", round(kontrol.mean()*100, 1), "%")
print("tedavi :", int(tedavi.sum()), "/", n, "=", round(tedavi.mean()*100, 1), "%")
print("p:", round(p, 3))
