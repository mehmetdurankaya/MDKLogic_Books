# Hafızaya Bağlanan Zekâ — Bölüm 12: "İyi Çalışıyor" Demek Yetmez: Değerlendirme
# Metrikleri hesaplamak: kısa bir betik
# Kaynak: chapters/tr/12-degerlendirme.md, satır 705
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

def degerlendir(sistem, test_seti):
    sonuc = {"dogru": 0, "sadakat": 0, "uydurma": 0, "recall5": 0}
    for s in test_seti:
        cevap = sistem.cevapla(s["soru"])
        parcalar = sistem.son_parcalar()

        if s["tip"] == "cevapsiz":
            if "yer almıyor" in cevap:
                sonuc["dogru"] += 1
            if s["kaynak"] is None:
                sonuc["recall5"] += 1        # cevapsız soruda getiri yok
            continue

        sonuc["dogru"] += cevap_dogru_mu(cevap, s["altin"])
        sonuc["sadakat"] += kaynak_destekliyor_mu(cevap, parcalar)
        sonuc["recall5"] += parca_var_mi(parcalar[:5], s["kaynak"])

    n = len(test_seti)
    return {k: v / n for k, v in sonuc.items()}
