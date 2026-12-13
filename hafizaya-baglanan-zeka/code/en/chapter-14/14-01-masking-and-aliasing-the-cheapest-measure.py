# Intelligence That Remembers — Bölüm 14: Privacy, Security and Copyright
# Masking and aliasing: the cheapest measure
# Kaynak: chapters/en/14-gizlilik-guvenlik.md, satır 93
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

import re

PATTERNS = {
    "ID":      r"\b[1-9]\d{10}\b",
    "PHONE":   r"\b0?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}\b",
    "EMAIL":   r"\b[\w.+-]+@[\w-]+\.[\w.]+\b",
    "IBAN":    r"\bTR\d{24}\b",
}

def mask(text):
    for name, pattern in PATTERNS.items():
        text = re.sub(pattern, f"[{name}]", text)
    return text
