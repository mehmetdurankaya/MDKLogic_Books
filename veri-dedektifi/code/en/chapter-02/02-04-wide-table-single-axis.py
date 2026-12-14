# Veri Dedektifi — Chapter 2: Getting to Know Data
# Wide table, single axis
# Kaynak: chapters/en/02-veriyi-tanimak.md, satır 360
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

wide = pd.DataFrame({
    "city": ["Istanbul", "Izmir"],
    "january": [8.1, 12.4],
    "february": [9.0, 13.1],
})

long = wide.melt(id_vars="city", var_name="month", value_name="temp")
print(long.to_string(index=False))
print("\nmean by month:")
print(long.groupby("month").temp.mean().round(2).to_string())
