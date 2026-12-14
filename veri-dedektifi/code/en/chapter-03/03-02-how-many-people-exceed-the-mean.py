# Veri Dedektifi — Chapter 3: The Average Lie
# How many people exceed the mean?
# Kaynak: chapters/en/03-ortalama-yalani.md, satır 181
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

print("people above the mean:", int((s > s.mean()).sum()))
print("max / median:", round(s.max() / s.median(), 1))
