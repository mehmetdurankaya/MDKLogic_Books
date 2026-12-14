# Veri Dedektifi — Bölüm 3: Ortalama Yalanı
# Ağırlıklı ortalama
# Kaynak: chapters/tr/03-ortalama-yalani.md, satır 232
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np

# Ağırlıklı ortalama: iki sınıfın puanı, mevcutları farklı
sinif_ort = [62, 88]
kisi = [40, 10]
print("basit ortalama  :", round(np.mean(sinif_ort), 2))
print("ağırlıklı       :", round(np.average(sinif_ort, weights=kisi), 2))

# Harmonik ortalama: gidiş 60 km/s, dönüş 120 km/s
hiz = [60, 120]
print("aritmetik hız   :", round(np.mean(hiz), 1), "km/s")
print("harmonik hız    :", round(len(hiz) / sum(1 / h for h in hiz), 1), "km/s")
