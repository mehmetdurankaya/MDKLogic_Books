# Intelligence That Remembers — Bölüm 11: Two Searches at Once: Hybrid Retrieval and Re-ranking
# A small implementation: writing RRF from scratch
# Kaynak: chapters/en/11-reranking-hibrit.md, satır 660
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

result = rrf([vector_id_list, bm25_id_list], weights=[1.0, 0.6])
