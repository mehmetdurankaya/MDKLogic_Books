# Intelligence That Remembers — Chapter 14: Privacy, Security and Copyright
# The alias map: putting it back
# Kaynak: chapters/en/14-gizlilik-guvenlik.md, satır 126
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

def unmask(answer, mapping):
    for alias, real in mapping.items():
        answer = answer.replace(alias, real)
    return answer
