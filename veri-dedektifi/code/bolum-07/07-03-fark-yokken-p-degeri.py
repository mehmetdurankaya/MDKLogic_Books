# Veri Dedektifi — Bölüm 7: Hipotez Testi: Şans mı, Gerçek mi?
# Fark yokken p<0,05
# Kaynak: chapters/tr/07-hipotez-testi.md, satır 209
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

rng = np.random.default_rng(123)
sayac = 0
for _ in range(500):
    x = rng.normal(0, 1, 20)
    y = rng.normal(0, 1, 20)
    if stats.ttest_ind(x, y).pvalue < 0.05:
        sayac += 1
print("fark yokken p<0.05 çıkan oran:", round(sayac / 500 * 100, 1), "%")
