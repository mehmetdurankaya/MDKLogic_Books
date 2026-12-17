# Intelligence That Remembers — Chapter 14: Privacy, Security and Copyright
# Access control: not everyone should see every chunk
# Kaynak: chapters/en/14-gizlilik-guvenlik.md, satır 159
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

def search(query, user):
    return index.search(query, filter={"access": {"$in": user.roles}})
