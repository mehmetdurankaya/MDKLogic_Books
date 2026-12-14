# Veri Dedektifi — Bölüm 15: Veri Etiği ve Dedektifin Sorumluluğu
# Gruplayarak gizlemek
# Kaynak: chapters/tr/15-veri-etigi.md, satır 163
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı önceki bloklarda tanımlanan
#   değişkenlere (df, s, rng, model ...) başvurur, tek başına çalışmayabilir.

kayit["yas_grubu"] = pd.cut(kayit.yas, bins=[0, 40, 100], labels=["18-40", "41+"])
kayit["posta_grubu"] = kayit.posta_kodu.str[:2] + "***"
print(kayit.groupby(["posta_grubu", "yas_grubu"]).size().to_string())
