# Veri Dedektifi — Chapter 5: Probability: The Language of Uncertainty
# If the test is positive, are we sick?
# Kaynak: chapters/en/05-olasilik.md, satır 194
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

n = 100_000
sick = int(n * 0.01)
true_positive = int(sick * 0.95)
healthy = n - sick
false_positive = int(healthy * 0.10)
total_positive = true_positive + false_positive

print("sick:", sick, "| true positives:", true_positive)
print("healthy:", healthy, "| false positives:", false_positive)
print("total positives:", total_positive)
print("share of positives who are truly sick:",
      round(true_positive / total_positive * 100, 1), "%")
