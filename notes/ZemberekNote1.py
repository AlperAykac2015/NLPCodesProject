import csv
from zemberek import TurkishSentenceExtractor

text = """Bugün pazar gittim. Pazardan 12.5 kilo elma aldım. Sonra Prof. Dr. Ali Serçe'ya uğradım.
    Bugün 04.04.2026 Cumartesi! Okula gittin mi?.. Ben Ne5?? hamlesini oynadım. Hocam Ahmet'in durumu nasıl?????
    Ahmet çok başarılı (!) bir öğrenci! Anladım. Öğr. üyesi Ali'yi, de gördün mü? Diyorsun ki vs. vs. 
    Hayır, o okulu bırakmış Aselsan A.Ş.'ye girmiş. Sn. Bakan da oarada mıydı? O Yard. Doçent miydi?"""


se = TurkishSentenceExtractor()

with open('../02-Tokenization/turkish-abbreviations.csv') as f:
    for reader in csv.reader(f):
        se.abbr_set.add(reader[0])

# se.abbr_set.update(['Yard'])
sentences = se.from_paragraph(text)

for i, sentence in enumerate(sentences, 1):
    print(f"{i}. {sentence}")

