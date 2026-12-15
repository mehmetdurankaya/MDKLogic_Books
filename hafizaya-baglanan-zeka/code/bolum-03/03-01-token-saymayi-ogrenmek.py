# Hafızaya Bağlanan Zekâ — Bölüm 3: Bağlam Penceresi: Zekânın Masası Ne Kadar Büyük?
# Token saymayı öğrenmek
# Kaynak: chapters/tr/03-baglam-penceresi.md, satır 362
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

# Token sayımı (kavramsal; gerçek kodda modelin tokenizer'ı kullanılır)
def token_sayisi(metin: str) -> int:
    return len(tokenizer.encode(metin))

def pencereye_sigar(parcalar: list[str], sinir: int) -> bool:
    return sum(token_sayisi(p) for p in parcalar) < sinir
