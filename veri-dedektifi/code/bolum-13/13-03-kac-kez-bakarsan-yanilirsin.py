# Veri Dedektifi — Bölüm 13: A/B Testi ve Deney Tasarımı
# Kaç kez bakarsan yanılırsın?
# Kaynak: chapters/tr/13-ab-testi.md, satır 202
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

rng = np.random.default_rng(2)
p_liste = []
for i in range(10, 401, 10):
    x = rng.random(i) < 0.10
    y = rng.random(i) < 0.22
    t = np.array([[x.sum(), i - x.sum()], [y.sum(), i - y.sum()]])
    p_liste.append(stats.chi2_contingency(t, correction=False)[1])

print("kontrol noktası sayısı:", len(p_liste))
print("p<0.05 olan kontrol noktası:", sum(1 for v in p_liste if v < 0.05))
print("en küçük p:", round(min(p_liste), 3))
print("en büyük p:", round(max(p_liste), 3))
