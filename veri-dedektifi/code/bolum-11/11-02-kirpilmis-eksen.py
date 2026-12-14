# Veri Dedektifi — Bölüm 11: Grafikler Nasıl Yalan Söyler?
# Kırpılmış eksen
# Kaynak: chapters/tr/11-grafik-yalanlari.md, satır 166
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

print("gerçek değişim: %", round((satis[-1] - satis[0]) / satis[0] * 100, 1))
print("kırpılmış eksende görünen:",
      round((satis[-1] - satis[0]) / (107 - 100) * 100, 0))
