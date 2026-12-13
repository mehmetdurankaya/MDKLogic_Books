# Intelligence That Remembers — Bölüm 3: The Context Window: How Big Is Intelligence's Desk?
# Learning to count tokens
# Kaynak: chapters/en/03-baglam-penceresi.md, satır 357
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

# Token counting (conceptual; real code uses the model's tokenizer)
def token_count(text: str) -> int:
    return len(tokenizer.encode(text))

def fits_window(chunks: list[str], limit: int) -> bool:
    return sum(count_tokens(c) for c in chunks) < limit
