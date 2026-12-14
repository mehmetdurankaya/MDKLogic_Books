# Veri Dedektifi — Chapter 6: From Sample to Population
# Confidence interval
# Kaynak: chapters/en/06-orneklemden-evrene.md, satır 184
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

sample = rng.choice(universe, 400)
mean = sample.mean()
standard_error = stats.sem(sample)
low, high = stats.t.interval(0.95, len(sample) - 1, loc=mean, scale=standard_error)

print("sample mean:", round(mean, 2))
print("margin of error: ±", round(mean - low, 2))
print("confidence interval:", round(low, 2), "-", round(high, 2))
print("true population mean inside:", low <= universe.mean() <= high)
