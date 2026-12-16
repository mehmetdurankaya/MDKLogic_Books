# Veri Dedektifi — Chapter 10: The Illusion of Causation
# Stratified analysis
# Kaynak: chapters/en/10-nedensellik-tuzagi.md, satır 186
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

t = data.groupby("treatment")[["recovered", "total"]].sum()
t["rate"] = (t.recovered / t.total * 100).round(1)
print(t.to_string())
