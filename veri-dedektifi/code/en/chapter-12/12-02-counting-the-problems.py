# Veri Dedektifi — Chapter 12: Dirty Data, Missing Evidence
# Counting the problems
# Kaynak: chapters/en/12-kirli-veri.md, satır 165
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

print("rows:", len(df))
print(df.isna().sum().to_string())
print("duplicates:", df.duplicated(subset=["person_id"]).sum())
print("age 999:", int((df.age == 999).sum()))
