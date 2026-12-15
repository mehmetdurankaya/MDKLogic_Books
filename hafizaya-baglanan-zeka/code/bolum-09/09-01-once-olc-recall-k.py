# Hafızaya Bağlanan Zekâ — Bölüm 9: Doğru Parçayı Bulmak: Getirme Kalitesi
# Önce ölç: recall@k
# Kaynak: chapters/tr/09-getirme-kalitesi.md, satır 109
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def recall_at_k(gold, retrieved, k=4):
    """gold: soru -> doğru parça id'si ; retrieved: soru -> sıralı id listesi"""
    hit = sum(1 for q, g in gold.items() if g in retrieved[q][:k])
    return hit / len(gold)
