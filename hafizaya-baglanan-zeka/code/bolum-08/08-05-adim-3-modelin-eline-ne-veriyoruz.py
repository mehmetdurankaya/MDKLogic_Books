# Hafızaya Bağlanan Zekâ — Bölüm 8: İlk Çalışan Sistem: Otuz Satırda Hafıza
# Adım 3: modelin eline ne veriyoruz?
# Kaynak: chapters/tr/08-ilk-rag.md, satır 183
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

PROMPT = """Aşağıdaki kaynaklara dayanarak soruyu cevapla.

Kurallar:
- Yalnızca kaynaklardaki bilgiyi kullan.
- Kaynaklarda yoksa "bu bilgi kaynaklarda yok" de.
- Her cümleden sonra kaynak numarasını köşeli parantezle yaz: [1]

KAYNAKLAR:
{sources}

SORU: {question}

CEVAP:"""

def build(question, hits):
    src = "\n\n".join(
        f"[{i+1}] ({h[1]['path']})\n{h[1]['text']}"
        for i, h in enumerate(hits)
    )
    return PROMPT.format(sources=src, question=question)
