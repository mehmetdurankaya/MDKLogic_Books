# Veri Dedektifi — Chapter 12: Dirty Data, Missing Evidence
# Generating a dirty dataset
# Kaynak: chapters/en/12-kirli-veri.md, satır 145
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
import pandas as pd

rng = np.random.default_rng(3)
n = 300
df = pd.DataFrame({
    "person_id": range(1, n + 1),
    "age": rng.integers(18, 70, n).astype(float),
    "sex": rng.choice(["F", "M", None], n, p=[0.48, 0.48, 0.04]),
    "score": rng.normal(70, 15, n).round(1),
})
df.loc[3:5, "age"] = 999                            # bad entry
df = pd.concat([df, df.iloc[[10, 11]]], ignore_index=True)  # duplicates
