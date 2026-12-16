# Veri Dedektifi — Chapter 7: Hypothesis Testing: Chance or Real?
# p<0.05 when there is no difference
# Kaynak: chapters/en/07-hipotez-testi.md, satır 208
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

rng = np.random.default_rng(123)
counter = 0
for _ in range(500):
    x = rng.normal(0, 1, 20)
    y = rng.normal(0, 1, 20)
    if stats.ttest_ind(x, y).pvalue < 0.05:
        counter += 1
print("share with p<0.05 when there is no difference:", round(counter / 500 * 100, 1), "%")
