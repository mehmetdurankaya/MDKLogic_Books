# Veri Dedektifi — Bölüm 14: Rapor Yazmak ve Tekrarlanabilirlik
# Özet tablo ve veri parmak izi
# Kaynak: chapters/tr/14-raporlama.md, satır 145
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
    "kullanici": range(1, n + 1),
    "deney": rng.choice(["A", "B"], n),
    "donusum": rng.random(n) < 0.12,
})

ozet = df.groupby("deney").donusum.agg(["count", "sum", "mean"]).round(3)
print(ozet.to_string())
