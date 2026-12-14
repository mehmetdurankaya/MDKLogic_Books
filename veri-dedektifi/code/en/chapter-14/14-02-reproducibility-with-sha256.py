# Veri Dedektifi — Chapter 14: Writing the Report and Reproducibility
# Reproducibility with sha256
# Kaynak: chapters/en/14-raporlama.md, satır 171
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

raw = df.to_csv(index=False).encode()
print("sha256:", hashlib.sha256(raw).hexdigest()[:12])
print("rows:", len(df), "| columns:", len(df.columns))
