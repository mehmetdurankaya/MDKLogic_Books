# Intelligence That Remembers — Bölüm 9: Finding the Right Chunk: Retrieval Quality
# Solution 2: splitting the multi-intent question
# Kaynak: chapters/en/09-getirme-kalitesi.md, satır 217
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

def multi_query(question, llm):
    parts = llm(f"Split this question into independent sub-questions, one per line:\n{question}")
    questions = [q.strip() for q in parts.split("\n") if q.strip()]
    seen, hits = set(), []
    for q in questions:
        for score, m in retrieve(q, k=4):
            if m["text"] not in seen:
                seen.add(m["text"])
                hits.append((score, m, q))
    return sorted(hits, key=lambda h: -h[0])[:6]
