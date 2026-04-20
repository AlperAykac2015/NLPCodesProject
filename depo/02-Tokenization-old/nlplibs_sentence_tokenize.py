import nltk

text = """Bugün pazar gittim. Pazardan 12.5 kilo elma aldım. Sonra Prof. Dr. Ali Serçe'ya uğradım.
    Bugün 04.04.2026 Cumartesi! Okula gittin mi?.. Ben Ne5?? hamlesini oynadım. Hocam Ahmet'in durumu nasıl?????
    Ahmet çok başarılı (!) bir öğrenci! Anladım. Öğr. üyesi Ali'yi, de gördün mü? Diyorsun ki vs. vs. 
    Hayır, o okulu bırakmış Aselsan A.Ş.'ye girmiş. Sn. Bakan da oarada mıydı? O Yard. Doçent miydi?"""

sentences = nltk.sent_tokenize(text.strip(), language='turkish')

for i, sentence in enumerate(sentences, start=1):
    print(f"{i}. {sentence}")

print('-' * 50)
    
import spacy

nlp = spacy.load('tr_core_news_lg')

abbreviations = [
    "Öğr", "Üyesi", "Dr", "Prof", "Doç", "Arş", "Gör",
    "Yrd", "Mts", "Sn", "vb", "vs", "vd", "bkz", "s",
    "No", "Vol", "Ed", "Çev"
]

for abbr in abbreviations:
    nlp.tokenizer.rules.pop(abbr + ".", None)  # varsa eski kuralı sil
 
doc = nlp(text)
    
for i, sent in enumerate(doc.sents):
    print(f"{i}. \"{sent}\"")
    
print('-' * 50)

import stanza

nlp = stanza.Pipeline(lang='tr', processors='tokenize')
doc = nlp(text)

for i, sentence in enumerate(doc.sentences):   
    print(f"{i}. \"{sentence.text}\"")

print('-' * 50)

from zemberek import TurkishTokenizer

tt = TurkishTokenizer.DEFAULT;
tokens = tt.tokenize(text)
for token in tokens:
    print(f'text: {token.content}, type: {token.type_}, start: {token.start}, end: {token.end}')

from zemberek import TurkishSentenceExtractor

se = TurkishSentenceExtractor()

se.abbr_set.update(['Yard'])
sentences = se.from_paragraph(text)

for i, sentence in enumerate(sentences, 1):
    print(f"{i}. {sentence}")

import csv

with open('turkish-abbreviations.csv') as f:
    for reader in csv.reader(f):
        se.abbr_set.add(reader[0])
        
