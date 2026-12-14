# Veri Dedektifi — Chapter 11: How Do Charts Lie?
# Same data, two charts
# Kaynak: chapters/en/11-grafik-yalanlari.md, satır 138
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [102, 104, 103, 105, 104, 106]

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4))
a1.plot(months, sales)
a1.set_ylim(0, 110)
a1.set_title("Honest: starts at zero")

a2.plot(months, sales)
a2.set_ylim(100, 107)
a2.set_title("Misleading: truncated axis")

plt.savefig("build/lab/ch11_example.png", dpi=80)
