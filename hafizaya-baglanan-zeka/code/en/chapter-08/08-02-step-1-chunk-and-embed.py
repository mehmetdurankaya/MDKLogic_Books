# Intelligence That Remembers — Bölüm 8: The First Working System: Memory in Thirty Lines
# Step 1: chunk and embed
# Kaynak: chapters/en/08-ilk-rag.md, satır 121
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

def embed(texts):
    # Varies by provider; make batch calls
    return np.array([client.embed(t) for t in texts], dtype="float32")
