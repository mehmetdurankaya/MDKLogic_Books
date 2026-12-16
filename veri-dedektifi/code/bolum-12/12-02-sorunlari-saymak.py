# Veri Dedektifi — Bölüm 12: Kirli Veri, Eksik Kanıt
# Sorunları saymak
# Kaynak: chapters/tr/12-kirli-veri.md, satır 164
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

print("satır:", len(df))
print(df.isna().sum().to_string())
print("yinelenen:", df.duplicated(subset=["kisi_id"]).sum())
print("yaş 999:", int((df.yas == 999).sum()))
