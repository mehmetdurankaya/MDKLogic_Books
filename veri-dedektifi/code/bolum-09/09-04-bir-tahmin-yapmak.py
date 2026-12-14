# Veri Dedektifi — Bölüm 9: Regresyon: Açıklama İddiası
# Bir tahmin yapmak
# Kaynak: chapters/tr/09-regresyon.md, satır 207
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

yeni = pd.DataFrame({"const": [1.0], "metrekare": [100],
                     "merkez": [0], "bina_yasi": [10]})
print("tahmin:", round(float(m2.predict(yeni)[0]), 0))
