# Intelligence That Remembers — Chapter 11: Two Searches at Once: Hybrid Retrieval and Re-ranking
# Lexical search: BM25
# Kaynak: chapters/en/11-reranking-hibrit.md, satır 103
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

from rank_bm25 import BM25Okapi

docs = [p["text"] for p in chunks]
bm25 = BM25Okapi([d.lower().split() for d in docs])

scores = bm25.get_scores(question.lower().split())
best = scores.argsort()[::-1][:10]
