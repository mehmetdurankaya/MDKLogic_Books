# Veri Dedektifi — Bölüm 4: Dağılımlar: Verinin Şekli
# Aynı ortalama, farklı dağılım
# Kaynak: chapters/tr/04-dagilimlar.md, satır 236
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np

a = np.array([10, 10, 11, 11, 12])
b = np.array([0, 5, 11, 17, 22])

for ad, x in [("A", a), ("B", b)]:
    print(ad, "ort:", x.mean(), "| std:", round(x.std(ddof=1), 2),
          "| aralık:", x.max() - x.min())
