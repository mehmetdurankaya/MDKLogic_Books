# Intelligence That Remembers — Bölüm 14: Privacy, Security and Copyright
# Access control: not everyone should see every chunk
# Kaynak: chapters/en/14-gizlilik-guvenlik.md, satır 158
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır; bir kısmı kitapta
#   tanımlanan nesnelere (client, vecs, meta) başvurur.

def search(query, user):
    return index.search(query, filter={"access": {"$in": user.roles}})
