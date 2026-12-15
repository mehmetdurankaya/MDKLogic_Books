# Hafızaya Bağlanan Zekâ — Bölüm 10: Modelin Eline Ne Veriyoruz: Prompt ve Dayanak
# Sadakat denetimi: cümle cümle
# Kaynak: chapters/tr/10-uretim-ve-prompt.md, satır 273
# © 2026 Mehmet Duran Kaya · MDKLogic — kendi projelerinizde kullanabilirsiniz,
#   izinsiz çoğaltıp satamazsınız.
# Not: Kod kitaptan birebir alınmıştır; bir kısmı kitapta tanımlanan
#   nesnelere (client, vecs, meta) başvurur, tek başına çalışmayabilir.

VERIFY = """Kaynak ve cevap cümlesi verildi. Cümle kaynakta destekleniyor mu?
Yalnızca DESTEKLİYOR / DESTEKLEMİYOR / KISMEN yaz.

Kaynak: {src}
Cümle: {sent}"""
