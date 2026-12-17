# Intelligence That Remembers — Chapter 15: The Map of Relations: Graph RAG
# How does graph RAG work? Five steps
# Kaynak: chapters/en/15-grafik-rag.md, satır 135
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

def triples(text):
    prompt = f"""Extract the entities and relations in the text.
Return only a JSON list: [{{"subject":..,"relation":..,"object":..}}]
Text: {text}"""
    return json.loads(model.call(prompt))
