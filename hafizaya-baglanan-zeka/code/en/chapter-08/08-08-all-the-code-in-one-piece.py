# Intelligence That Remembers — Chapter 8: The First Working System: Memory in Thirty Lines
# All the code, in one piece
# Kaynak: chapters/en/08-ilk-rag.md, satır 724
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

import glob, json, numpy as np

CH, OV = 180, 30

def chunk(t):
    w = t.split(); out = []; i = 0
    while i < len(w):
        out.append(" ".join(w[i:i+CH])); i += CH - OV
    return out

def build_index(pattern="notes/**/*.md"):
    chunks, meta = [], []
    for p in glob.glob(pattern, recursive=True):
        for c in chunk(open(p, encoding="utf-8").read()):
            chunks.append(c); meta.append({"path": p, "text": c})
    v = np.array([client.embed(c) for c in chunks], dtype="float32")
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    np.save("vecs.npy", v)
    json.dump(meta, open("meta.json", "w"), ensure_ascii=False)

def ask(q, k=4, min_score=0.0):
    v = np.load("vecs.npy"); meta = json.load(open("meta.json", encoding="utf-8"))
    qv = np.array(client.embed(q), dtype="float32"); qv /= np.linalg.norm(qv)
    sc = v @ qv
    idx = np.argsort(-sc)[:k]
    hits = [(float(sc[i]), meta[i]) for i in idx if sc[i] >= min_score]
    if not hits:
        return "This information is not in the sources.", []
    src = "\n\n".join(f"[{n+1}] {h[1]['text']}" for n, h in enumerate(hits))
    msg = f"Answer from the sources; if absent say 'not found'. Write source numbers.\n\n{src}\n\nQuestion: {q}"
    return client.chat(msg), hits
