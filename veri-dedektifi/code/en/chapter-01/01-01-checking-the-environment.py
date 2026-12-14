# Veri Dedektifi — Chapter 1: Who Is a Data Detective?
# Checking the environment
# Kaynak: chapters/en/01-dedektif-kimdir.md, satır 192
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import sys
import pandas as pd

print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)
