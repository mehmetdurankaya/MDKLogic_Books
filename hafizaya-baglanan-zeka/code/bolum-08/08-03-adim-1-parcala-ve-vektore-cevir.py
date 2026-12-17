# Hafızaya Bağlanan Zekâ — Bölüm 8: İlk Çalışan Sistem: Otuz Satırda Hafıza
# Adım 1: parçala ve vektöre çevir
# Kaynak: chapters/tr/08-ilk-rag.md, satır 135
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

chunks, meta = [], []
for path in glob.glob("notes/**/*.md", recursive=True):
    for c in chunk(open(path, encoding="utf-8").read()):
        chunks.append(c)
        meta.append({"path": path, "text": c})

vecs = embed(chunks)
vecs /= np.linalg.norm(vecs, axis=1, keepdims=True)
np.save("vecs.npy", vecs)
json.dump(meta, open("meta.json", "w"), ensure_ascii=False)
