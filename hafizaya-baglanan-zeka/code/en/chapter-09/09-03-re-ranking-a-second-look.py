# Intelligence That Remembers — Chapter 9: Finding the Right Chunk: Retrieval Quality
# Re-ranking: a second look
# Kaynak: chapters/en/09-getirme-kalitesi.md, satır 383
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def rerank(question, hits, top=3):
    pairs = [(question, h[1]["text"]) for h in hits]
    scores = reranker.score(pairs)          # cross-encoder
    order = sorted(range(len(hits)), key=lambda i: -scores[i])
    return [hits[i] for i in order[:top]]
