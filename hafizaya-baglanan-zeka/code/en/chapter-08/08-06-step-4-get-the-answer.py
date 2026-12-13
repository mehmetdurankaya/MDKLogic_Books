# Intelligence That Remembers — Bölüm 8: The First Working System: Memory in Thirty Lines
# Step 4: get the answer
# Kaynak: chapters/en/08-ilk-rag.md, satır 215
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

def answer(question):
    hits = retrieve(question, k=4)
    resp = client.chat(model="small-model",
                       messages=[{"role": "user",
                                  "content": build(question, hits)}])
    return resp.text, hits
