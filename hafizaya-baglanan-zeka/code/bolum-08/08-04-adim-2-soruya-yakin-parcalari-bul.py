# Hafızaya Bağlanan Zekâ — Bölüm 8: İlk Çalışan Sistem: Otuz Satırda Hafıza
# Adım 2: soruya yakın parçaları bul
# Kaynak: chapters/tr/08-ilk-rag.md, satır 155
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def retrieve(question, k=4):
    q = embed([question])[0]
    q /= np.linalg.norm(q)
    scores = vecs @ q                      # tüm parçalar, tek işlem
    idx = np.argsort(-scores)[:k]
    return [(float(scores[i]), meta[i]) for i in idx]
