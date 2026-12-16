# Veri Dedektifi — Bölüm 3: Ortalama Yalanı
# Ortalamayı geçen kaç kişi?
# Kaynak: chapters/tr/03-ortalama-yalani.md, satır 178
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

print("ortalamayı geçen kişi sayısı:", int((s > s.mean()).sum()))
print("en yüksek / medyan:", round(s.max() / s.median(), 1))
