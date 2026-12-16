# Veri Dedektifi — Bölüm 8: Korelasyon: Birlikte Yürüyenler
# Bir aykırı değer ne yapar?
# Kaynak: chapters/tr/08-korelasyon.md, satır 162
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

x = pd.Series([1, 2, 3, 4, 5, 6, 7, 8])
y = pd.Series([2, 3, 5, 4, 6, 7, 9, 8])
print("temiz korelasyon:", round(x.corr(y), 3))

x2 = pd.concat([x, pd.Series([9])], ignore_index=True)
y2 = pd.concat([y, pd.Series([40])], ignore_index=True)
print("tek aykırı değer sonrası:", round(x2.corr(y2), 3))
