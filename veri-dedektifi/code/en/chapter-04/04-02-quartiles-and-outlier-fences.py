# Veri Dedektifi — Chapter 4: Distributions: The Shape of Data
# Quartiles and outlier fences
# Kaynak: chapters/en/04-dagilimlar.md, satır 172
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

q = height.quantile([0.25, 0.5, 0.75])
print("quartiles:", [round(x, 1) for x in q])
print("IQR:", round(q[0.75] - q[0.25], 1))

low = q[0.25] - 1.5 * (q[0.75] - q[0.25])
high = q[0.75] + 1.5 * (q[0.75] - q[0.25])
print("lower bound:", round(low, 1), "| upper bound:", round(high, 1))
