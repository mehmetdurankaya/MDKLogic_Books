# Hafızaya Bağlanan Zekâ — Bölüm 9: Doğru Parçayı Bulmak: Getirme Kalitesi
# Yeniden sıralama: ikinci bir bakış
# Kaynak: chapters/tr/09-getirme-kalitesi.md, satır 374
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

def rerank(question, hits, top=3):
    pairs = [(question, h[1]["text"]) for h in hits]
    scores = reranker.score(pairs)          # çapraz kodlayıcı (cross-encoder)
    order = sorted(range(len(hits)), key=lambda i: -scores[i])
    return [hits[i] for i in order[:top]]
