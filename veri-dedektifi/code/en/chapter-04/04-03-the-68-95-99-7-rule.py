# Veri Dedektifi — Chapter 4: Distributions: The Shape of Data
# The 68-95-99.7 rule
# Kaynak: chapters/en/04-dagilimlar.md, satır 192
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

for k in (1, 2):
    share = ((height > height.mean() - k * height.std()) &
             (height < height.mean() + k * height.std())).mean()
    print(f"mean ±{k} std: {share*100:.1f}%")
