# Veri Dedektifi — Bölüm 13: A/B Testi ve Deney Tasarımı
# Güç analizi
# Kaynak: chapters/tr/13-ab-testi.md, satır 232
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

rng = np.random.default_rng(1)
R, anlamli = 1000, 0
for _ in range(R):
    x = rng.random(400) < 0.10      # iki grupta da gerçek oran %10: FARK YOK
    y = rng.random(400) < 0.10
    for i in range(10, 401, 10):    # veri biriktikçe her 10 kişide bir bakılıyor
        a, b = x[:i].sum(), y[:i].sum()
        if a + b == 0:
            continue
        t = np.array([[a, i - a], [b, i - b]])
        if stats.chi2_contingency(t, correction=False)[1] < 0.05:
            anlamli += 1
            break
print("fark yokken en az bir kez p<0.05 görülen deney oranı: %", round(anlamli / R * 100, 1))
