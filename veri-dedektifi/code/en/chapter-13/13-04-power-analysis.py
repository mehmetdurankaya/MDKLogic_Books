# Veri Dedektifi — Chapter 13: A/B Testing and Experimental Design
# Power analysis
# Kaynak: chapters/en/13-ab-testi.md, satır 236
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

rng = np.random.default_rng(1)
R, significant = 1000, 0
for _ in range(R):
    x = rng.random(400) < 0.10      # true rate is 10% in BOTH groups: NO DIFFERENCE
    y = rng.random(400) < 0.10
    for i in range(10, 401, 10):    # peek after every 10 people as data accumulates
        a, b = x[:i].sum(), y[:i].sum()
        if a + b == 0:
            continue
        t = np.array([[a, i - a], [b, i - b]])
        if stats.chi2_contingency(t, correction=False)[1] < 0.05:
            significant += 1
            break
print("share of experiments seeing p<0.05 at least once with no difference: %", round(significant / R * 100, 1))
