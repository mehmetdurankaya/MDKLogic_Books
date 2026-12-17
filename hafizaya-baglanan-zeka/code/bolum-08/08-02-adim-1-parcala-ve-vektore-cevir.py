# Hafızaya Bağlanan Zekâ — Bölüm 8: İlk Çalışan Sistem: Otuz Satırda Hafıza
# Adım 1: parçala ve vektöre çevir
# Kaynak: chapters/tr/08-ilk-rag.md, satır 123
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

def embed(texts):
    # Sağlayıcıya göre değişir; toplu (batch) çağrı yapın
    return np.array([client.embed(t) for t in texts], dtype="float32")
