# Veri Dedektifi — Chapter 13: A/B Testing and Experimental Design
# How many looks make you wrong?
# Kaynak: chapters/en/13-ab-testi.md, satır 205
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

rng = np.random.default_rng(2)
p_list = []
for i in range(10, 401, 10):
    x = rng.random(i) < 0.10
    y = rng.random(i) < 0.22
    t = np.array([[x.sum(), i - x.sum()], [y.sum(), i - y.sum()]])
    p_list.append(stats.chi2_contingency(t, correction=False)[1])

print("number of checkpoints:", len(p_list))
print("checkpoints with p<0.05:", sum(1 for v in p_list if v < 0.05))
print("smallest p:", round(min(p_list), 3))
print("largest p:", round(max(p_list), 3))
