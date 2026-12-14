# Veri Dedektifi — Bölüm 9: Regresyon: Açıklama İddiası
# Konum ve bina yaşı eklemek
# Kaynak: chapters/tr/09-regresyon.md, satır 160
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

m1 = sm.OLS(df.fiyat, sm.add_constant(df[["metrekare"]])).fit()
print("R²:", round(m1.rsquared, 3))
print("metrekare katsayısı:", round(m1.params["metrekare"], 0))
