# Veri Dedektifi — Chapter 12: Dirty Data, Missing Evidence
# Asserting the result
# Kaynak: chapters/en/12-kirli-veri.md, satır 306
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

df = pd.read_csv("data.csv")
assert df.person_id.is_unique, "person_id repeats"
assert df.age.between(0, 120).all(), "age out of range"
assert set(df.sex.dropna()) <= {"F", "M", "unknown"}, "undefined category"
