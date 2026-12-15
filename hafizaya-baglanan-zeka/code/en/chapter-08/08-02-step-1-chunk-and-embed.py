# Intelligence That Remembers — Chapter 8: The First Working System: Memory in Thirty Lines
# Step 1: chunk and embed
# Kaynak: chapters/en/08-ilk-rag.md, satır 122
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def embed(texts):
    # Varies by provider; make batch calls
    return np.array([client.embed(t) for t in texts], dtype="float32")
