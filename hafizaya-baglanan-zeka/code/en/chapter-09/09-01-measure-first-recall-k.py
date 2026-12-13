# Intelligence That Remembers — Bölüm 9: Finding the Right Chunk: Retrieval Quality
# Measure first: recall@k
# Kaynak: chapters/en/09-getirme-kalitesi.md, satır 110
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

def recall_at_k(gold, retrieved, k=4):
    """gold: question -> right chunk id ; retrieved: question -> ordered id list"""
    hit = sum(1 for q, g in gold.items() if g in retrieved[q][:k])
    return hit / len(gold)
