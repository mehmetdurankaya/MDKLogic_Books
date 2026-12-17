# Hafızaya Bağlanan Zekâ — Bölüm 15: İlişkilerin Haritası: Grafik RAG
# Grafik RAG nasıl çalışır? Beş adım
# Kaynak: chapters/tr/15-grafik-rag.md, satır 135
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

def ucunculler(metin):
    istem = f"""Metindeki varlıkları ve ilişkileri çıkar.
Yalnızca JSON listesi döndür: [{{"ozne":..,"iliski":..,"nesne":..}}]
Metin: {metin}"""
    return json.loads(model.cagir(istem))
