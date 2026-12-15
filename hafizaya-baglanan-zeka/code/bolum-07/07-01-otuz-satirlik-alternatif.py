# Hafızaya Bağlanan Zekâ — Bölüm 7: Hafızanın Dolabı: Vektör Veritabanları
# Otuz satırlık alternatif
# Kaynak: chapters/tr/07-vektor-veritabani.md, satır 726
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

import numpy as np

# Kayıtlar: vektör, metin, meta veri
vecs = np.load("vectors.npy")        # (N, 1536) float32
meta = json.load(open("meta.json"))  # [{"text":..., "doc":..., "date":...}, ...]

# Sorgu vektörü, birim uzunluğa normalize edilmiş olmalı
q = embed(question)

# Kosinüs benzerliği: normalizasyon varsa tek çarpma yeter
scores = vecs @ q

# Filtre varsa: arama öncesi uygula
allowed = np.array([i for i, m in enumerate(meta)
                    if m["date"] >= "2025-01-01"])
scores = scores[allowed]
idx = allowed[np.argsort(-scores)[:5]]

# Sonuçlar
for i in idx:
    print(meta[i]["text"][:200])
