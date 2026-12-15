# Intelligence That Remembers — Chapter 7: The Memory's Cupboard: Vector Databases
# The thirty-line alternative
# Kaynak: chapters/en/07-vektor-veritabani.md, satır 726
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

import numpy as np

# Records: vector, text, metadata
vecs = np.load("vectors.npy")        # (N, 1536) float32
meta = json.load(open("meta.json"))  # [{"text":..., "doc":..., "date":...}, ...]

# Query vector must be normalised to unit length
q = embed(question)

# Cosine similarity: with normalisation a single multiplication suffices
scores = vecs @ q

# If there is a filter: apply it before the search
allowed = np.array([i for i, m in enumerate(meta)
                    if m["date"] >= "2025-01-01"])
scores = scores[allowed]
idx = allowed[np.argsort(-scores)[:5]]

# Results
for i in idx:
    print(meta[i]["text"][:200])
