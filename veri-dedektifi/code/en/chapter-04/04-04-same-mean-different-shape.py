# Veri Dedektifi — Chapter 4: Distributions: The Shape of Data
# Same mean, different shape
# Kaynak: chapters/en/04-dagilimlar.md, satır 236
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np

a = np.array([10, 10, 11, 11, 12])
b = np.array([0, 5, 11, 17, 22])

for name, x in [("A", a), ("B", b)]:
    print(name, "mean:", x.mean(), "| std:", round(x.std(ddof=1), 2),
          "| range:", x.max() - x.min())
