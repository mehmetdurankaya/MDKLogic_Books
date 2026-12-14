# Veri Dedektifi — Bölüm 12: Kirli Veri, Eksik Kanıt
# assert ile doğrulamak
# Kaynak: chapters/tr/12-kirli-veri.md, satır 304
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

df = pd.read_csv("veri.csv")
assert df.kisi_id.is_unique, "kisi_id tekrar ediyor"
assert df.yas.between(0, 120).all(), "yaş aralığı dışı"
assert set(df.cinsiyet.dropna()) <= {"K", "E", "bilinmiyor"}, "tanımsız kategori"
