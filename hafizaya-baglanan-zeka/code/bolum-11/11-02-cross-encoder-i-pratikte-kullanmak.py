# Hafızaya Bağlanan Zekâ — Bölüm 11: İki Arama Birden: Hibrit Getirme ve Yeniden Sıralama
# Cross-encoder'ı pratikte kullanmak
# Kaynak: chapters/tr/11-reranking-hibrit.md, satır 292
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

from sentence_transformers import CrossEncoder

reranker = CrossEncoder("BAAI/bge-reranker-v2-m3")

ciftler = [(soru, p["text"]) for p in adaylar]
skorlar = reranker.predict(ciftler)

sirali = [p for _, p in sorted(zip(skorlar, adaylar), key=lambda x: -x[0])]
en_iyi = sirali[:5]
