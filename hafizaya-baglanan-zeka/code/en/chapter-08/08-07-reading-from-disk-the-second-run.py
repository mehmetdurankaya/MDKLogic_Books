# Intelligence That Remembers — Chapter 8: The First Working System: Memory in Thirty Lines
# Reading from disk: the second run
# Kaynak: chapters/en/08-ilk-rag.md, satır 389
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def load():
    vecs = np.load("vecs.npy")
    meta = json.load(open("meta.json", encoding="utf-8"))
    return vecs, meta
