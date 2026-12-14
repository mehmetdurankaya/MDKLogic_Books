# Veri Dedektifi — Bölüm 14: Rapor Yazmak ve Tekrarlanabilirlik
# sha256 ile tekrarlanabilirlik
# Kaynak: chapters/tr/14-raporlama.md, satır 171
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

ham = df.to_csv(index=False).encode()
print("sha256:", hashlib.sha256(ham).hexdigest()[:12])
print("satır:", len(df), "| sütun:", len(df.columns))
