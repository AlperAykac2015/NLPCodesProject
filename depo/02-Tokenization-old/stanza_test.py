import stanza
import normalizer

text = """
    Bugün hava çok güzel!!!     Herkes kıralara gitti...... Ama ben Ağrı Dağına çıktım."
    """
tpl = normalizer.build_turkish_keep_normalizer()
text = tpl(text)

nlp = stanza.Pipeline(lang='tr', processors='tokenize')
doc = nlp(text)

for sentence in doc.sentences:
   for token in sentence.tokens:
       print(f'token: {token.text}, start: {token.start_char}, end: {token.end_char}')
   
        
    



