# Veri Dedektifi — Bölüm 11: Grafikler Nasıl Yalan Söyler?
# Aynı veri, iki grafik
# Kaynak: chapters/tr/11-grafik-yalanlari.md, satır 140
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

aylar = ["Oca", "Şub", "Mar", "Nis", "May", "Haz"]
satis = [102, 104, 103, 105, 104, 106]

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4))
a1.plot(aylar, satis)
a1.set_ylim(0, 110)
a1.set_title("Dürüst: 0'dan başlar")

a2.plot(aylar, satis)
a2.set_ylim(100, 107)
a2.set_title("Yanıltıcı: eksen kırpılmış")

plt.savefig("build/lab/ch11_ornek.png", dpi=80)
