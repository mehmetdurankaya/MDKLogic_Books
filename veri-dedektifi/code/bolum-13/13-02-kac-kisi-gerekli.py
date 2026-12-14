# Veri Dedektifi — Bölüm 13: A/B Testi ve Deney Tasarımı
# Kaç kişi gerekli?
# Kaynak: chapters/tr/13-ab-testi.md, satır 174
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

for N in (90, 400, 2000):
    anlamli = 0
    for _ in range(500):
        x = rng.random(N) < 0.10
        y = rng.random(N) < 0.22
        t = np.array([[x.sum(), N - x.sum()], [y.sum(), N - y.sum()]])
        if stats.chi2_contingency(t, correction=False)[1] < 0.05:
            anlamli += 1
    print(f"n={N:5d} -> anlamlı çıkan: %{anlamli/500*100:.1f}")
