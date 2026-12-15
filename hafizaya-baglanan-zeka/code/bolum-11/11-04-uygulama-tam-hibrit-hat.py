# Hafızaya Bağlanan Zekâ — Bölüm 11: İki Arama Birden: Hibrit Getirme ve Yeniden Sıralama
# Uygulama: tam hibrit hat
# Kaynak: chapters/tr/11-reranking-hibrit.md, satır 561
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def hibrit_getir(soru, k_ilk=50, k_son=5):
    # 1) iki arama, geniş havuz
    v = vektor_ara(soru, k=k_ilk)          # [(id, skor), ...]
    b = bm25_ara(soru, k=k_ilk)

    # 2) RRF ile birleştir
    puan = {}
    for liste in (v, b):
        for sira, (pid, _) in enumerate(liste, start=1):
            puan[pid] = puan.get(pid, 0) + 1 / (60 + sira)
    adaylar = sorted(puan, key=puan.get, reverse=True)[:k_ilk]

    # 3) cross-encoder ile yeniden sirala
    ciftler = [(soru, parca_metni[pid]) for pid in adaylar]
    skorlar = reranker.predict(ciftler)
    sirali = [pid for _, pid in sorted(zip(skorlar, adaylar), reverse=True)]

    return sirali[:k_son]
