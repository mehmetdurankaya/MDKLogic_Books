# Veri Dedektifi — Chapter 1: Who Is a Data Detective?
# Building a small table
# Kaynak: chapters/en/01-dedektif-kimdir.md, satır 210
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

from io import StringIO
import pandas as pd

text = """date,city,temp_c
2024-06-01,Istanbul,24.1
2024-06-01,Izmir,29.4
2024-06-01,Ankara,22.8"""

df = pd.read_csv(StringIO(text))
print(df)
print("\nRows and columns:", df.shape)
print("Columns:", list(df.columns))
