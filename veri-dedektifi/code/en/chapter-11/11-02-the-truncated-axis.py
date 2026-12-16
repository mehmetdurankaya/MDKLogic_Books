# Veri Dedektifi — Chapter 11: How Do Charts Lie?
# The truncated axis
# Kaynak: chapters/en/11-grafik-yalanlari.md, satır 163
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

print("actual change: %", round((sales[-1] - sales[0]) / sales[0] * 100, 1))
print("apparent on the truncated axis:",
      round((sales[-1] - sales[0]) / (107 - 100) * 100, 0))
