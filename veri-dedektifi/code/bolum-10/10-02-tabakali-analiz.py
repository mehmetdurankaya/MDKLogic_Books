# Veri Dedektifi — Bölüm 10: Nedensellik Yanılsaması
# Tabakalı analiz
# Kaynak: chapters/tr/10-nedensellik-tuzagi.md, satır 188
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

t = veri.groupby("tedavi")[["iyileşen", "toplam"]].sum()
t["oran"] = (t.iyileşen / t.toplam * 100).round(1)
print(t.to_string())
