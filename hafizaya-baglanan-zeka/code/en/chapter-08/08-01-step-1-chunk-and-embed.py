# Intelligence That Remembers — Bölüm 8: The First Working System: Memory in Thirty Lines
# Step 1: chunk and embed
# Kaynak: chapters/en/08-ilk-rag.md, satır 102
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

import os, json, glob
import numpy as np

CHUNK_WORDS = 180      # ~250 tokens
OVERLAP_WORDS = 30

def chunk(text):
    words = text.split()
    out, i = [], 0
    while i < len(words):
        out.append(" ".join(words[i:i + CHUNK_WORDS]))
        i += CHUNK_WORDS - OVERLAP_WORDS
    return out
