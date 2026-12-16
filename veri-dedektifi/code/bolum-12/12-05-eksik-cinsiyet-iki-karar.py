# Veri Dedektifi — Bölüm 12: Kirli Veri, Eksik Kanıt
# Eksik cinsiyet: iki karar
# Kaynak: chapters/tr/12-kirli-veri.md, satır 216
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

dolu = temiz.fillna({"cinsiyet": "bilinmiyor"})
print("doldurulmuş dağılım:", dolu.cinsiyet.value_counts().to_dict())

silinen = temiz.dropna(subset=["cinsiyet"])
print("satır silinirse ortalama puan:", round(silinen.puan.mean(), 2))
print("tüm temiz veride ortalama puan:", round(temiz.puan.mean(), 2))
