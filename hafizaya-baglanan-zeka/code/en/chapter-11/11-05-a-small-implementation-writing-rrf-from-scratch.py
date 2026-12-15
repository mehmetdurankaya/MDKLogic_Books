# Intelligence That Remembers — Chapter 11: Two Searches at Once: Hybrid Retrieval and Re-ranking
# A small implementation: writing RRF from scratch
# Kaynak: chapters/en/11-reranking-hibrit.md, satır 649
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def rrf(lists, k=60, weights=None):
    weights = weights or [1.0] * len(lists)
    score = {}
    for w, lst in zip(weights, lists):
        for rank, pid in enumerate(lst, start=1):
            score[pid] = score.get(pid, 0.0) + w / (k + rank)
    return sorted(score.items(), key=lambda x: -x[1])
