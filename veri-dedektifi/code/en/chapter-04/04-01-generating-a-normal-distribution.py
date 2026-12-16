# Veri Dedektifi — Chapter 4: Distributions: The Shape of Data
# Generating a normal distribution
# Kaynak: chapters/en/04-dagilimlar.md, satır 153
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
height = pd.Series(rng.normal(170, 9, 1000))
print("mean:", round(height.mean(), 1), "| std:", round(height.std(), 1))
