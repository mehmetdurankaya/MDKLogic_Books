# Veri Dedektifi — Bölüm 7: Hipotez Testi: Şans mı, Gerçek mi?
# Etki büyüklüğü
# Kaynak: chapters/tr/07-hipotez-testi.md, satır 191
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

havuz = np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
d = (b.mean() - a.mean()) / havuz
print("etki büyüklüğü (Cohen d):", round(d, 3))
