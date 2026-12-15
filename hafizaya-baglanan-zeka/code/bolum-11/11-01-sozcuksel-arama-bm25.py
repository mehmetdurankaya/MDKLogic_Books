# Hafızaya Bağlanan Zekâ — Bölüm 11: İki Arama Birden: Hibrit Getirme ve Yeniden Sıralama
# Sözcüksel arama: BM25
# Kaynak: chapters/tr/11-reranking-hibrit.md, satır 105
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

from rank_bm25 import BM25Okapi

docs = [p["text"] for p in parcalar]
bm25 = BM25Okapi([d.lower().split() for d in docs])

skorlar = bm25.get_scores(soru.lower().split())
en_iyi = skorlar.argsort()[::-1][:10]
