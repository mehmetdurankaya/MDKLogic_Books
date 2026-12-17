# Intelligence That Remembers — Chapter 10: What We Hand the Model: Prompt and Grounding
# Faithfulness audit: sentence by sentence
# Kaynak: chapters/en/10-uretim-ve-prompt.md, satır 269
# © 2026 Mehmet Duran Kaya · MDKLogic
# Lisans: Kendi projelerinizde kullanabilirsiniz; izinsiz çoğaltıp satamazsınız.
# Not: Kitaptaki parçalar birebir alınmıştır.

VERIFY = """A source and an answer sentence were given. Is the sentence supported by the source?
Write only SUPPORTED / NOT SUPPORTED / PARTIALLY.

Source: {src}
Sentence: {sent}"""
