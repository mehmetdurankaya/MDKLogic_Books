# Veri Dedektifi — Chapter 13: A/B Testing and Experimental Design
# How many people do we need?
# Kaynak: chapters/en/13-ab-testi.md, satır 176
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

for N in (90, 400, 2000):
    hits = 0
    for _ in range(500):
        x = rng.random(N) < 0.10
        y = rng.random(N) < 0.22
        t = np.array([[x.sum(), N - x.sum()], [y.sum(), N - y.sum()]])
        if stats.chi2_contingency(t, correction=False)[1] < 0.05:
            hits += 1
    print(f"n={N:5d} -> significant in: %{hits/500*100:.1f}")
