# Hafızaya Bağlanan Zekâ — Bölüm 8: İlk Çalışan Sistem: Otuz Satırda Hafıza
# Diskten okumak: ikinci çalıştırma
# Kaynak: chapters/tr/08-ilk-rag.md, satır 390
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def load():
    vecs = np.load("vecs.npy")
    meta = json.load(open("meta.json", encoding="utf-8"))
    return vecs, meta
