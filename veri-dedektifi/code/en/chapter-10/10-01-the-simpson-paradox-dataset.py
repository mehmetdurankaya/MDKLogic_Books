# Veri Dedektifi — Chapter 10: The Illusion of Causation
# The Simpson's paradox dataset
# Kaynak: chapters/en/10-nedensellik-tuzagi.md, satır 156
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

data = pd.DataFrame([
    ("mild",   "A",  81,  19),
    ("mild",   "B", 234,  66),
    ("severe", "A", 192, 108),
    ("severe", "B",  55,  45),
], columns=["group", "treatment", "recovered", "not_recovered"])

data["total"] = data.recovered + data.not_recovered
data["rate"] = (data.recovered / data.total * 100).round(1)
print(data[["group", "treatment", "recovered", "total", "rate"]].to_string(index=False))
