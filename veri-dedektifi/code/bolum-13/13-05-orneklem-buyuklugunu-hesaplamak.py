# Veri Dedektifi — Bölüm 13: A/B Testi ve Deney Tasarımı
# Örneklem büyüklüğünü hesaplamak
# Kaynak: chapters/tr/13-ab-testi.md, satır 279
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

analiz = NormalIndPower()
for kontrol, tedavi in [(0.10, 0.11), (0.10, 0.12), (0.10, 0.22)]:
    etki = proportion_effectsize(tedavi, kontrol)
    n = analiz.solve_power(effect_size=etki, alpha=0.05, power=0.8)
    print(f"%{kontrol*100:.0f} -> %{tedavi*100:.0f}: grup başına {n:,.0f} kişi")
