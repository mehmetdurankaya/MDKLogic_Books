# Veri Dedektifi — Chapter 9: Regression: The Claim of Explanation
# Adding location and building age
# Kaynak: chapters/en/09-regresyon.md, satır 165
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

m1 = sm.OLS(df.price, sm.add_constant(df[["sqm"]])).fit()
print("R²:", round(m1.rsquared, 3))
print("sqm coefficient:", round(m1.params["sqm"], 0))
