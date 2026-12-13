# Intelligence That Remembers — Bölüm 11: Two Searches at Once: Hybrid Retrieval and Re-ranking
# Using the cross-encoder in practice
# Kaynak: chapters/en/11-reranking-hibrit.md, satır 285
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

from sentence_transformers import CrossEncoder

reranker = CrossEncoder("BAAI/bge-reranker-v2-m3")

pairs = [(question, p["text"]) for p in candidates]
scores = reranker.predict(pairs)

ordered = [p for _, p in sorted(zip(scores, candidates), key=lambda x: -x[0])]
best = ordered[:5]
