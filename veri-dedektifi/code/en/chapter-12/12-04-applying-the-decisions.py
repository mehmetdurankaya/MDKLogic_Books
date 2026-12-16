# Veri Dedektifi — Chapter 12: Dirty Data, Missing Evidence
# Applying the decisions
# Kaynak: chapters/en/12-kirli-veri.md, satır 201
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

clean = df[df.age != 999]                        # decision 1: drop the bad ages
clean = clean.drop_duplicates(subset=["person_id"])  # decision 2: drop duplicates
print("clean rows:", len(clean))
print("clean mean age:", round(clean.age.mean(), 1))
