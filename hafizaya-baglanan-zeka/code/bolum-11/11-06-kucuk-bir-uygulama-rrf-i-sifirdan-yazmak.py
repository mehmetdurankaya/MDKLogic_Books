# Hafızaya Bağlanan Zekâ — Bölüm 11: İki Arama Birden: Hibrit Getirme ve Yeniden Sıralama
# Küçük bir uygulama: RRF'i sıfırdan yazmak
# Kaynak: chapters/tr/11-reranking-hibrit.md, satır 673
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

sonuc = rrf([vektor_id_listesi, bm25_id_listesi], agirliklar=[1.0, 0.6])
