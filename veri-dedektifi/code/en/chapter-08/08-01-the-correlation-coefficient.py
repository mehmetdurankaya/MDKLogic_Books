# Veri Dedektifi — Chapter 8: Correlation: Those Who Walk Together
# The correlation coefficient
# Kaynak: chapters/en/08-korelasyon.md, satır 130
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
import pandas as pd

rng = np.random.default_rng(5)
temp = np.arange(10, 40, 2)
ice_cream = 20 + 4.5 * temp + rng.normal(0, 12, len(temp))
drowning = 2 + 0.35 * temp + rng.normal(0, 3, len(temp))

df = pd.DataFrame({"temp": temp, "ice_cream": ice_cream,
                   "drowning": drowning})
print(df.corr().round(2))
