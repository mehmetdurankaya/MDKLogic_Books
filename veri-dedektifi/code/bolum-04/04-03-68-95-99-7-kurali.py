# Veri Dedektifi — Bölüm 4: Dağılımlar: Verinin Şekli
# 68-95-99,7 kuralı
# Kaynak: chapters/tr/04-dagilimlar.md, satır 193
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

for k in (1, 2):
    oran = ((boy > boy.mean() - k * boy.std()) &
            (boy < boy.mean() + k * boy.std())).mean()
    print(f"ortalama ±{k} std: %{oran*100:.1f}")
