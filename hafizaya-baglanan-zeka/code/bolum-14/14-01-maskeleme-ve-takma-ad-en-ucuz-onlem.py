# Hafızaya Bağlanan Zekâ — Bölüm 14: Gizlilik, Güvenlik ve Telif
# Maskeleme ve takma ad: en ucuz önlem
# Kaynak: chapters/tr/14-gizlilik-guvenlik.md, satır 95
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

import re

DESENLER = {
    "TCKN":  r"\b[1-9]\d{10}\b",
    "TELEFON": r"\b0?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}\b",
    "EPOSTA": r"\b[\w.+-]+@[\w-]+\.[\w.]+\b",
    "IBAN":  r"\bTR\d{24}\b",
}

def maskele(metin):
    for ad, desen in DESENLER.items():
        metin = re.sub(desen, f"[{ad}]", metin)
    return metin
