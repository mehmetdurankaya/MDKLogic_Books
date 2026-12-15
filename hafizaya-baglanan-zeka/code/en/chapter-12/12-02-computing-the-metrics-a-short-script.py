# Intelligence That Remembers — Chapter 12: "It Works Fine" Is Not Enough: Evaluation
# Computing the metrics: a short script
# Kaynak: chapters/en/12-degerlendirme.md, satır 700
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def evaluate(system, test_set):
    result = {"correct": 0, "faithful": 0, "invented": 0, "recall5": 0}
    for q in test_set:
        answer = system.answer(q["question"])
        chunks = system.last_chunks()

        if q["type"] == "unanswerable":
            if "does not appear" in answer:
                result["correct"] += 1
            if q["source"] is None:
                result["recall5"] += 1        # no retrieval expected
            continue

        result["correct"] += is_correct(answer, q["gold"])
        result["faithful"] += source_supports(answer, chunks)
        result["recall5"] += chunk_present(chunks[:5], q["source"])

    n = len(test_set)
    return {k: v / n for k, v in result.items()}
