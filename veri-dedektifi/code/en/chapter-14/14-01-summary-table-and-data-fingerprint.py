# Veri Dedektifi — Chapter 14: Writing the Report and Reproducibility
# Summary table and data fingerprint
# Kaynak: chapters/en/14-raporlama.md, satır 145
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
import pandas as pd
import hashlib

rng = np.random.default_rng(2025)
n = 500
df = pd.DataFrame({
    "user": range(1, n + 1),
    "experiment": rng.choice(["A", "B"], n),
    "converted": rng.random(n) < 0.12,
})

summary = df.groupby("experiment").converted.agg(["count", "sum", "mean"]).round(3)
print(summary.to_string())
