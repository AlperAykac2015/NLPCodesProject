import spacy

nlp = spacy.load('tr_core_news_trf')


print(type(nlp))                # <class 'spacy.lang.tr.Turkish'>
print(type(nlp).__bases__)      # (<class 'spacy.language.Language'>,)

nlp = spacy.load('en_core_web_sm')


print(type(nlp))                #  <class 'spacy.lang.en.English'>
print(type(nlp).__bases__)      # (<class 'spacy.language.Language'>,)
