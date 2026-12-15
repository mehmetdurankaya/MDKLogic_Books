# Hafızaya Bağlanan Zekâ — Bölüm 12: "İyi Çalışıyor" Demek Yetmez: Değerlendirme
# CI'ya bağlamak: otomatik kapı
# Kaynak: chapters/tr/12-degerlendirme.md, satır 260
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

import json

ESIK = {"recall5": 0.85, "sadakat": 0.90, "dogruluk": 0.80, "uydurma": 0.10}

sonuc = degerlendir(test_seti)          # {"recall5":..., ...}

dusen = [k for k, v in ESIK.items()
         if (sonuc[k] > v if k == "uydurma" else sonuc[k] < v)]

if dusen:
    print("KAPI DUSTU:", dusen, sonuc)
    raise SystemExit(1)
