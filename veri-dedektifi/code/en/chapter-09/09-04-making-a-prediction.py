# Veri Dedektifi — Chapter 9: Regression: The Claim of Explanation
# Making a prediction
# Kaynak: chapters/en/09-regresyon.md, satır 210
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

new = pd.DataFrame({"const": [1.0], "sqm": [100],
                    "central": [0], "age": [10]})
print("prediction:", round(float(m2.predict(new)[0]), 0))
