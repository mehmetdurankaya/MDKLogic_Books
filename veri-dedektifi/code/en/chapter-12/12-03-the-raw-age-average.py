# Veri Dedektifi — Chapter 12: Dirty Data, Missing Evidence
# The raw age average
# Kaynak: chapters/en/12-kirli-veri.md, satır 186
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

print("raw mean age:", round(df.age.mean(), 1))
print("raw median:", round(df.age.median(), 1))
