# Hafızaya Bağlanan Zekâ — Bölüm 8: İlk Çalışan Sistem: Otuz Satırda Hafıza
# Adım 1: parçala ve vektöre çevir
# Kaynak: chapters/tr/08-ilk-rag.md, satır 104
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

import os, json, glob
import numpy as np

CHUNK_WORDS = 180      # ~250 token
OVERLAP_WORDS = 30

def chunk(text):
    words = text.split()
    out, i = [], 0
    while i < len(words):
        out.append(" ".join(words[i:i + CHUNK_WORDS]))
        i += CHUNK_WORDS - OVERLAP_WORDS
    return out
