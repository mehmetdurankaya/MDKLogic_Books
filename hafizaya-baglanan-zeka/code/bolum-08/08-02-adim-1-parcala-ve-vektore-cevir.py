# Hafızaya Bağlanan Zekâ — Bölüm 8: İlk Çalışan Sistem: Otuz Satırda Hafıza
# Adım 1: parçala ve vektöre çevir
# Kaynak: chapters/tr/08-ilk-rag.md, satır 123
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def embed(texts):
    # Sağlayıcıya göre değişir; toplu (batch) çağrı yapın
    return np.array([client.embed(t) for t in texts], dtype="float32")
