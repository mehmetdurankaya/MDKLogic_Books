# Hafızaya Bağlanan Zekâ — Bölüm 14: Gizlilik, Güvenlik ve Telif
# Erişim kontrolü: herkes her parçayı görmemeli
# Kaynak: chapters/tr/14-gizlilik-guvenlik.md, satır 160
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def ara(sorgu, kullanici):
    return indeks.ara(sorgu, filtre={"erisim": {"$in": kullanici.roller}})
