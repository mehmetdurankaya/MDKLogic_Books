# Veri Dedektifi — Bölüm 4: Dağılımlar: Verinin Şekli
# Normal dağılım üretmek
# Kaynak: chapters/tr/04-dagilimlar.md, satır 152
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
boy = pd.Series(rng.normal(170, 9, 1000))
print("ortalama:", round(boy.mean(), 1), "| std:", round(boy.std(), 1))
