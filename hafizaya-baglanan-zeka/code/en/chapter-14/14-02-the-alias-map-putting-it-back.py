# Intelligence That Remembers — Bölüm 14: Privacy, Security and Copyright
# The alias map: putting it back
# Kaynak: chapters/en/14-gizlilik-guvenlik.md, satır 125
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

def unmask(answer, mapping):
    for alias, real in mapping.items():
        answer = answer.replace(alias, real)
    return answer
