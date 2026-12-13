# Intelligence That Remembers — Bölüm 15: The Map of Relations: Graph RAG
# How does graph RAG work? Five steps
# Kaynak: chapters/en/15-grafik-rag.md, satır 134
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

def triples(text):
    prompt = f"""Extract the entities and relations in the text.
Return only a JSON list: [{{"subject":..,"relation":..,"object":..}}]
Text: {text}"""
    return json.loads(model.call(prompt))
