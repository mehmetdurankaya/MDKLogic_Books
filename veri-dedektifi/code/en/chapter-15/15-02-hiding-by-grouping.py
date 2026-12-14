# Veri Dedektifi — Chapter 15: Data Ethics and the Detective's Responsibility
# Hiding by grouping
# Kaynak: chapters/en/15-veri-etigi.md, satır 161
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

records["age_band"] = pd.cut(records.age, bins=[0, 40, 100], labels=["18-40", "41+"])
records["zip_group"] = records.zip.str[:2] + "***"
print(records.groupby(["zip_group", "age_band"]).size().to_string())
