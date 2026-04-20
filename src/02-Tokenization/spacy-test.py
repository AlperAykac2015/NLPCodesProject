import spacy
import normalization

text = """
    Bugün hava çok güzel!!!     Herkes kıralara gitti...... Ama ben Ağrı Dağına çıktım."
    """
    
tpl = normalization.build_spacy_turkish_normalizer()
text = tpl(text)

print(f'Normalized text: {text}')
print('-' * 30)

nlp = spacy.load('tr_core_news_md')
doc = nlp(text)

print("=======================")
type(doc)
print("=======================")

for i in range(len(doc)):
    print(doc[i])

print("=======================")
for token in doc:
    print(f'{token.text} ---> {token.idx}')
print("=======================")

token = doc[2]    
result = text[token.idx:token.idx + len(token.text)]
print(result) 

