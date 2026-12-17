# Hafızaya Bağlanan Zekâ — Bölüm 11: İki Arama Birden: Hibrit Getirme ve Yeniden Sıralama
# Sorgu yönlendirme: her soruya aynı hat?
# Kaynak: chapters/tr/11-reranking-hibrit.md, satır 419
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

def yol(soru: str, gecikme_hedefi: float):
    kimlik_var = bool(re.search(r"[A-Z]{2,}-?\d{2,}|\d{5,}", soru))
    if kimlik_var:
        return "bm25-agirlikli"      # tam dizgi kritik
    if gecikme_hedefi < 0.15:
        return "vektor"              # hızlı yol
    return "hibrit"                  # varsayılan
