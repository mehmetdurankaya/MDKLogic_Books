# Intelligence That Remembers — Bölüm 11: Two Searches at Once: Hybrid Retrieval and Re-ranking
# Query routing: the same pipeline for every question?
# Kaynak: chapters/en/11-reranking-hibrit.md, satır 409
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

def route(question: str, latency_target: float):
    has_id = bool(re.search(r"[A-Z]{2,}-?\d{2,}|\d{5,}", question))
    if has_id:
        return "bm25-weighted"      # exact string critical
    if latency_target < 0.15:
        return "vector"             # fast path
    return "hybrid"                 # default
