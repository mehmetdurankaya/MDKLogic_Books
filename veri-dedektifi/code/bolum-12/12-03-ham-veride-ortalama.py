# Veri Dedektifi — Bölüm 12: Kirli Veri, Eksik Kanıt
# Ham veride ortalama
# Kaynak: chapters/tr/12-kirli-veri.md, satır 185
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

print("ham yaş ortalaması:", round(df.yas.mean(), 1))
print("ham medyan:", round(df.yas.median(), 1))
