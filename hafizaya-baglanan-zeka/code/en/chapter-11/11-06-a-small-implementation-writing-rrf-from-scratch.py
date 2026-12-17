# Intelligence That Remembers — Chapter 11: Two Searches at Once: Hybrid Retrieval and Re-ranking
# A small implementation: writing RRF from scratch
# Kaynak: chapters/en/11-reranking-hibrit.md, satır 661
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

result = rrf([vector_id_list, bm25_id_list], weights=[1.0, 0.6])
