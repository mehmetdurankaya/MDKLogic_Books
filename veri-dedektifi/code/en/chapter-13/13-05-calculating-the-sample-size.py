# Veri Dedektifi — Chapter 13: A/B Testing and Experimental Design
# Calculating the sample size
# Kaynak: chapters/en/13-ab-testi.md, satır 283
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

analysis = NormalIndPower()
for control, treatment in [(0.10, 0.11), (0.10, 0.12), (0.10, 0.22)]:
    effect = proportion_effectsize(treatment, control)
    n = analysis.solve_power(effect_size=effect, alpha=0.05, power=0.8)
    print(f"%{control*100:.0f} -> %{treatment*100:.0f}: {n:,.0f} people per group")
