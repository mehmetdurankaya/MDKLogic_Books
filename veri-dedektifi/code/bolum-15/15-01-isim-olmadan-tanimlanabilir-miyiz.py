# Veri Dedektifi — Bölüm 15: Veri Etiği ve Dedektifin Sorumluluğu
# İsim olmadan tanımlanabilir miyiz?
# Kaynak: chapters/tr/15-veri-etigi.md, satır 142
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

kayit = pd.DataFrame({
    "posta_kodu": ["34010", "34010", "34010", "34010", "06100", "06100"],
    "yas": [34, 34, 51, 62, 34, 45],
    "cinsiyet": ["K", "K", "E", "E", "K", "E"],
    "tuketim": [12.4, 12.8, 9.1, 7.3, 15.0, 8.2],
})

grup = kayit.groupby(["posta_kodu", "yas", "cinsiyet"]).size()
print(grup[grup == 1])
