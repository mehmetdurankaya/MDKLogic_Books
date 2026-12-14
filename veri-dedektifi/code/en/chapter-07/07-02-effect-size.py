# Veri Dedektifi — Chapter 7: Hypothesis Testing: Chance or Real?
# Effect size
# Kaynak: chapters/en/07-hipotez-testi.md, satır 192
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

pooled = np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
d = (b.mean() - a.mean()) / pooled
print("effect size (Cohen d):", round(d, 3))
