# Intelligence That Remembers — Chapter 14: Privacy, Security and Copyright
# The alias map: putting it back
# Kaynak: chapters/en/14-gizlilik-guvenlik.md, satır 126
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def unmask(answer, mapping):
    for alias, real in mapping.items():
        answer = answer.replace(alias, real)
    return answer
