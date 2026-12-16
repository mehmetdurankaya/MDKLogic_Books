# Veri Dedektifi — Chapter 15: Data Ethics and the Detective's Responsibility
# Identifiable without a name?
# Kaynak: chapters/en/15-veri-etigi.md, satır 141
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

records = pd.DataFrame({
    "zip": ["34010", "34010", "34010", "34010", "06100", "06100"],
    "age": [34, 34, 51, 62, 34, 45],
    "sex": ["F", "F", "M", "M", "F", "M"],
    "usage": [12.4, 12.8, 9.1, 7.3, 15.0, 8.2],
})

groups = records.groupby(["zip", "age", "sex"]).size()
print(groups[groups == 1])
