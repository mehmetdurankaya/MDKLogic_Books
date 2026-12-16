# Veri Dedektifi — Bölüm 10: Nedensellik Yanılsaması
# Simpson paradoksu verisi
# Kaynak: chapters/tr/10-nedensellik-tuzagi.md, satır 158
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

import pandas as pd

veri = pd.DataFrame([
    ("hafif", "A", 81, 19),
    ("hafif", "B", 234, 66),
    ("ağır",  "A", 192, 108),
    ("ağır",  "B", 55, 45),
], columns=["grup", "tedavi", "iyileşen", "iyileşmeyen"])

veri["toplam"] = veri.iyileşen + veri.iyileşmeyen
veri["oran"] = (veri.iyileşen / veri.toplam * 100).round(1)
print(veri[["grup", "tedavi", "iyileşen", "toplam", "oran"]].to_string(index=False))
