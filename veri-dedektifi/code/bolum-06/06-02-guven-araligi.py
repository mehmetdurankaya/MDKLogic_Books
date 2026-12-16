# Veri Dedektifi — Bölüm 6: Örneklemden Evrene
# Güven aralığı
# Kaynak: chapters/tr/06-orneklemden-evrene.md, satır 194
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

ornek = rng.choice(evren, 400)
ort = ornek.mean()
standart_hata = stats.sem(ornek)
alt, ust = stats.t.interval(0.95, len(ornek) - 1, loc=ort, scale=standart_hata)

print("örnek ortalama:", round(ort, 2))
print("hata payı: ±", round(ort - alt, 2))
print("güven aralığı:", round(alt, 2), "-", round(ust, 2))
print("gerçek evren ortalaması içinde mi:", alt <= evren.mean() <= ust)
