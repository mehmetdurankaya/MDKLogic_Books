# Veri Dedektifi — Bölüm 4: Dağılımlar: Verinin Şekli
# Çeyrekler ve aykırı değer sınırı
# Kaynak: chapters/tr/04-dagilimlar.md, satır 171
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

q = boy.quantile([0.25, 0.5, 0.75])
print("çeyrekler:", [round(x, 1) for x in q])
print("IQR:", round(q[0.75] - q[0.25], 1))

alt = q[0.25] - 1.5 * (q[0.75] - q[0.25])
ust = q[0.75] + 1.5 * (q[0.75] - q[0.25])
print("alt sınır:", round(alt, 1), "| üst sınır:", round(ust, 1))
