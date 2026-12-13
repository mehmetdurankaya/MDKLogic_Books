# Hafızaya Bağlanan Zekâ — Bölüm 14: Gizlilik, Güvenlik ve Telif
# Takma ad haritası: geri koymak
# Kaynak: chapters/tr/14-gizlilik-guvenlik.md, satır 126
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

def geri_koy(cevap, harita):
    for takma, gercek in harita.items():
        cevap = cevap.replace(takma, gercek)
    return cevap
