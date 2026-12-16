# Veri Dedektifi — Chapter 12: Dirty Data, Missing Evidence
# Missing gender: two decisions
# Kaynak: chapters/en/12-kirli-veri.md, satır 217
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

filled = clean.fillna({"sex": "unknown"})
print("filled distribution:", filled.sex.value_counts().to_dict())

dropped = clean.dropna(subset=["sex"])
print("mean score if rows dropped:", round(dropped.score.mean(), 2))
print("mean score in all clean data:", round(clean.score.mean(), 2))
