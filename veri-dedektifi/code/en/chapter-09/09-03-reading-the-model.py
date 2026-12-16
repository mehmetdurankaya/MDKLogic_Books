# Veri Dedektifi — Chapter 9: Regression: The Claim of Explanation
# Reading the model
# Kaynak: chapters/en/09-regresyon.md, satır 182
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

m2 = sm.OLS(df.price, sm.add_constant(
    df[["sqm", "central", "age"]])).fit()
print("R²:", round(m2.rsquared, 3))
print(m2.params.round(0).to_string())
print("residual std:", round(np.std(m2.resid), 0))
