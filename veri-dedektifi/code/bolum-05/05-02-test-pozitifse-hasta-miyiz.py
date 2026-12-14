# Veri Dedektifi — Bölüm 5: Olasılık: Belirsizliğin Dili
# Test pozitifse hasta mıyız?
# Kaynak: chapters/tr/05-olasilik.md, satır 190
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

n = 100_000
hasta = int(n * 0.01)
gercek_pozitif = int(hasta * 0.95)
saglikli = n - hasta
yanlis_pozitif = int(saglikli * 0.10)
toplam_pozitif = gercek_pozitif + yanlis_pozitif

print("hasta:", hasta, "| doğru pozitif:", gercek_pozitif)
print("sağlıklı:", saglikli, "| yanlış pozitif:", yanlis_pozitif)
print("toplam pozitif:", toplam_pozitif)
print("pozitiflerin gerçekten hasta oranı: %",
      round(gercek_pozitif / toplam_pozitif * 100, 1))
