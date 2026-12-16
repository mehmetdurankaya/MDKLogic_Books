# Veri Dedektifi — Chapter 8: Correlation: Those Who Walk Together
# A curved relationship
# Kaynak: chapters/en/08-korelasyon.md, satır 185
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

from scipy import stats
rng = np.random.default_rng(5)
t = np.linspace(-3, 3, 100)
u = t ** 2 + rng.normal(0, 0.3, 100)
print("pearson:", round(stats.pearsonr(t, u)[0], 3))
print("spearman:", round(stats.spearmanr(t, u)[0], 3))
