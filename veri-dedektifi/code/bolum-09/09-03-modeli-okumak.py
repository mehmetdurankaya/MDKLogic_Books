# Veri Dedektifi — Bölüm 9: Regresyon: Açıklama İddiası
# Modeli okumak
# Kaynak: chapters/tr/09-regresyon.md, satır 176
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

m2 = sm.OLS(df.fiyat, sm.add_constant(
    df[["metrekare", "merkez", "bina_yasi"]])).fit()
print("R²:", round(m2.rsquared, 3))
print(m2.params.round(0).to_string())
print("kalıntı std:", round(np.std(m2.resid), 0))
