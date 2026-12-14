# Veri Dedektifi — Chapter 2: Getting to Know Data
# Three cities, three months
# Kaynak: chapters/en/02-veriyi-tanimak.md, satır 165
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd
from io import StringIO

text = """city,month,month_name,avg_temp,sunny_days,station
Istanbul,1,January,6.1,8,Kadikoy
Istanbul,2,February,6.6,9,Kadikoy
Istanbul,3,March,8.4,12,Kadikoy
Izmir,1,January,9.3,14,Konak
Izmir,2,February,10.1,15,Konak
Izmir,3,March,12.6,19,Konak
Ankara,1,January,1.6,9,Cankaya
Ankara,2,February,3.1,11,Cankaya
Ankara,3,March,7.5,15,Cankaya"""

df = pd.read_csv(StringIO(text))
print(df.head(3))
print("\nShape:", df.shape)
