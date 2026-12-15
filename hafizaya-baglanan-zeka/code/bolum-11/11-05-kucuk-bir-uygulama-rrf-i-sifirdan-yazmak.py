# Hafızaya Bağlanan Zekâ — Bölüm 11: İki Arama Birden: Hibrit Getirme ve Yeniden Sıralama
# Küçük bir uygulama: RRF'i sıfırdan yazmak
# Kaynak: chapters/tr/11-reranking-hibrit.md, satır 662
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def rrf(listeler, k=60, agirliklar=None):
    agirliklar = agirliklar or [1.0] * len(listeler)
    puan = {}
    for w, liste in zip(agirliklar, listeler):
        for sira, pid in enumerate(liste, start=1):
            puan[pid] = puan.get(pid, 0.0) + w / (k + sira)
    return sorted(puan.items(), key=lambda x: -x[1])
