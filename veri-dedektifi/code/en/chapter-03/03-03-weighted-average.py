# Veri Dedektifi — Chapter 3: The Average Lie
# Weighted average
# Kaynak: chapters/en/03-ortalama-yalani.md, satır 234
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np

# Weighted mean: two class averages, different class sizes
class_avg = [62, 88]
counts = [40, 10]
print("simple mean    :", round(np.mean(class_avg), 2))
print("weighted mean  :", round(np.average(class_avg, weights=counts), 2))

# Harmonic mean: out at 60 km/h, back at 120 km/h
speeds = [60, 120]
print("arithmetic speed:", round(np.mean(speeds), 1), "km/h")
print("harmonic speed  :", round(len(speeds) / sum(1 / v for v in speeds), 1), "km/h")
