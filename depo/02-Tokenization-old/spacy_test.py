import spacy
import normalizer

text = """
    Bugün hava çok güzel!!!     Herkes kıralara gitti...... Ama ben Ağrı Dağına çıktım.
    Prof. Dr. Ali Serçe"
    """
    
tpl = normalizer.build_spacy_turkish_normalizer()
text = tpl(text)

print(f'Normalized text: {text}')
print('-' * 30)

nlp = spacy.load('tr_core_news_md')
doc = nlp(text)

for token in doc:
    print(f'{token.text} ---> {token.idx}')

token = doc[2]    
result = text[token.idx:token.idx + len(token.text)]
print(result) 





