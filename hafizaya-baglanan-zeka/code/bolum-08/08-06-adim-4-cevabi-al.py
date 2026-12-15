# Hafızaya Bağlanan Zekâ — Bölüm 8: İlk Çalışan Sistem: Otuz Satırda Hafıza
# Adım 4: cevabı al
# Kaynak: chapters/tr/08-ilk-rag.md, satır 218
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def answer(question):
    hits = retrieve(question, k=4)
    resp = client.chat(model="kucuk-model",
                       messages=[{"role": "user",
                                  "content": build(question, hits)}])
    return resp.text, hits
