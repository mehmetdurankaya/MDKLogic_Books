# Veri Dedektifi — Chapter 8: Correlation: Those Who Walk Together
# Partial correlation
# Kaynak: chapters/en/08-korelasyon.md, satır 231
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
z = rng.normal(0, 1, 200)
x = 0.8 * z + rng.normal(0, 0.6, 200)
y = 0.7 * z + rng.normal(0, 0.6, 200)
d = pd.DataFrame({"x": x, "y": y, "z": z})

rxy = d.x.corr(d.y)
rxz = d.x.corr(d.z)
ryz = d.y.corr(d.z)
partial = (rxy - rxz * ryz) / np.sqrt((1 - rxz**2) * (1 - ryz**2))

print("x-y correlation      :", round(rxy, 3))
print("partial (z held)     :", round(partial, 3))
