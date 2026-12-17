# Intelligence That Remembers — Chapter 9: Finding the Right Chunk: Retrieval Quality
# Learning to say "not found"
# Kaynak: chapters/en/09-getirme-kalitesi.md, satır 665
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

CHECK = """A question and a chunk were given. Does the chunk answer this question?
Write only YES or NO.

Question: {q}
Chunk: {p}"""

def relevant(q, p):
    return "YES" in client.chat(CHECK.format(q=q, p=p), temperature=0).upper()
