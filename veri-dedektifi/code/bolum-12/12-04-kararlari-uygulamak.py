# Veri Dedektifi — Bölüm 12: Kirli Veri, Eksik Kanıt
# Kararları uygulamak
# Kaynak: chapters/tr/12-kirli-veri.md, satır 197
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

temiz = df[df.yas != 999]                      # karar 1: hatalı yaşı sil
temiz = temiz.drop_duplicates(subset=["kisi_id"])  # karar 2: yinelenenleri sil
print("temiz satır:", len(temiz))
print("temiz yaş ortalaması:", round(temiz.yas.mean(), 1))
