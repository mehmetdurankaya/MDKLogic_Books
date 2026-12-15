# Intelligence That Remembers — Chapter 11: Two Searches at Once: Hybrid Retrieval and Re-ranking
# Implementation: the full hybrid pipeline
# Kaynak: chapters/en/11-reranking-hibrit.md, satır 549
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def hybrid_retrieve(question, k_first=50, k_last=5):
    # 1) two searches, wide pool
    v = vector_search(question, k=k_first)      # [(id, score), ...]
    b = bm25_search(question, k=k_first)

    # 2) merge with RRF
    score = {}
    for lst in (v, b):
        for rank, (pid, _) in enumerate(lst, start=1):
            score[pid] = score.get(pid, 0) + 1 / (60 + rank)
    candidates = sorted(score, key=score.get, reverse=True)[:k_first]

    # 3) re-rank with a cross-encoder
    pairs = [(question, chunk_text[pid]) for pid in candidates]
    scores = reranker.predict(pairs)
    ordered = [pid for _, pid in sorted(zip(scores, candidates), reverse=True)]

    return ordered[:k_last]
