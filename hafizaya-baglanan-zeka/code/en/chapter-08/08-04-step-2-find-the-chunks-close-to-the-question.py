# Intelligence That Remembers — Chapter 8: The First Working System: Memory in Thirty Lines
# Step 2: find the chunks close to the question
# Kaynak: chapters/en/08-ilk-rag.md, satır 152
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

def retrieve(question, k=4):
    q = embed([question])[0]
    q /= np.linalg.norm(q)
    scores = vecs @ q                      # all chunks, one operation
    idx = np.argsort(-scores)[:k]
    return [(float(scores[i]), meta[i]) for i in idx]
