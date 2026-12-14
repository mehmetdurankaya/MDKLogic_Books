# Veri Dedektifi — Bölüm 2: Veriyi Tanımak
# Geniş tablo, tek eksen
# Kaynak: chapters/tr/02-veriyi-tanimak.md, satır 356
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

genis = pd.DataFrame({
    "sehir": ["Istanbul", "Izmir"],
    "ocak": [8.1, 12.4],
    "subat": [9.0, 13.1],
})

uzun = genis.melt(id_vars="sehir", var_name="ay", value_name="sicaklik")
print(uzun.to_string(index=False))
print("\nay bazında ortalama:")
print(uzun.groupby("ay").sicaklik.mean().round(2).to_string())
