# Intelligence That Remembers — Chapter 8: The First Working System: Memory in Thirty Lines
# Step 3: what do we hand the model?
# Kaynak: chapters/en/08-ilk-rag.md, satır 181
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

PROMPT = """Answer the question based on the sources below.

Rules:
- Use only the information in the sources.
- If it is not in the sources, say "this information is not in the sources".
- After each sentence write the source number in brackets: [1]

SOURCES:
{sources}

QUESTION: {question}

ANSWER:"""

def build(question, hits):
    src = "\n\n".join(
        f"[{i+1}] ({h[1]['path']})\n{h[1]['text']}"
        for i, h in enumerate(hits)
    )
    return PROMPT.format(sources=src, question=question)
