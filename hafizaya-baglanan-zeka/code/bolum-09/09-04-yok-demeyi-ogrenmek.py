# Hafızaya Bağlanan Zekâ — Bölüm 9: Doğru Parçayı Bulmak: Getirme Kalitesi
# "Yok" demeyi öğrenmek
# Kaynak: chapters/tr/09-getirme-kalitesi.md, satır 657
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

CHECK = """Soru ve parça verildi. Parça bu soruya cevap veriyor mu?
Yalnızca EVET veya HAYIR yaz.

Soru: {q}
Parça: {p}"""

def relevant(q, p):
    return "EVET" in client.chat(CHECK.format(q=q, p=p), temperature=0).upper()
