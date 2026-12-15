# Intelligence That Remembers — Chapter 12: "It Works Fine" Is Not Enough: Evaluation
# Wiring it into CI: an automatic gate
# Kaynak: chapters/en/12-degerlendirme.md, satır 258
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

import json

LIMITS = {"recall5": 0.85, "faithfulness": 0.90, "accuracy": 0.80, "invention": 0.10}

result = evaluate(test_set)             # {"recall5":..., ...}

failing = [k for k, v in LIMITS.items()
           if (result[k] > v if k == "invention" else result[k] < v)]

if failing:
    print("GATE FAILED:", failing, result)
    raise SystemExit(1)
