import spacy

nlp = spacy.load('tr_core_news_md')

text = """Bugün pazar gittim. Pazardan 12.5 kilo elma aldım. Sonra Prof. Dr. Ali Serçe'ya uğradım.
... Bugün 04.04.2026 Cumartesi! Okula gittin mi?.. Ben Ne5?? hamlesini oynadım. Hocam Ahmet'in durumu nasıl?????
... Ahmet çok başarılı (!) bir öğrenci! Anladım. Öğr. üyesi Ali'yi, de gördün mü? Diyorsun ki vs. vs. Hayır, o okulu bırakmış Aselsan A.Ş'ye girmiş. Sn. Bakan da oarada mıydı?"""

text = """Bugün pazar gittim. Pazardan 12.5 kilo elma aldım. Sonra Prof. Dr. Ali Serçe'ya uğradım.
    Bugün 04.04.2026 Cumartesi! Okula gittin mi?.. Ben Ne5?? hamlesini oynadım. Hocam Ahmet'in durumu nasıl?????
    Ahmet çok başarılı (!) bir öğrenci! Anladım. Öğr. üyesi Ali'yi, de gördün mü? Diyorsun ki vs. vs. 
    Hayır, o okulu bırakmış Aselsan A.Ş.'ye girmiş. Sn. Bakan da oarada mıydı? O Yard. Doçent miydi?"""

from spacy.symbols import ORTH


# abbreviations = [
#     "Öğr", "Üyesi", "Dr", "Prof", "Doç", "Arş", "Gör",
#     "Yrd", "Mts", "Sn", "vb", "vs", "vd", "bkz", "s",
#     "No", "Vol", "Ed", "Çev"
# ]

import csv

#/Users/alperaykac/__LocalRepo/PycharmProjects/NLPCodesProject/02-Tokenization/turkish_abbreviations.csv
with open('../02-Tokenization/turkish_abbreviations.csv') as f:
    abbreviations = [reader[0] for reader in csv.reader(f)]

print(f'Abbreviations_size: {len(abbreviations)}')
print("==" * 20)
print("\n")


for abbr in abbreviations:
    nlp.tokenizer.rules.pop(abbr + ".", None)
    special_case = [{ORTH: abbr }]
    # print(f"Adding special case for: {abbr}")
    nlp.tokenizer.add_special_case(abbr, special_case)


# for abbr in abbreviations:
#         nlp.tokenizer.rules.pop(abbr + ".", None)  # varsa eski kuralı sil

doc = nlp(text)


for i, sent in enumerate(doc.sents):
    print(f"{i}. \"{sent}\"")
