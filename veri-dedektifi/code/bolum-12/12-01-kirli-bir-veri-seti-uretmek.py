# Veri Dedektifi — Bölüm 12: Kirli Veri, Eksik Kanıt
# Kirli bir veri seti üretmek
# Kaynak: chapters/tr/12-kirli-veri.md, satır 146
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
import pandas as pd

rng = np.random.default_rng(3)
n = 300
df = pd.DataFrame({
    "kisi_id": range(1, n + 1),
    "yas": rng.integers(18, 70, n).astype(float),
    "cinsiyet": rng.choice(["K", "E", None], n, p=[0.48, 0.48, 0.04]),
    "puan": rng.normal(70, 15, n).round(1),
})
df.loc[3:5, "yas"] = 999                       # hatalı giriş
df = pd.concat([df, df.iloc[[10, 11]]], ignore_index=True)  # yinelenen
