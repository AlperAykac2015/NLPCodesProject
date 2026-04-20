import stanza
import normalization

text = """
    Bugün hava çok güzel!!!     Herkes kıralara gitti...... Ama ben Ağrı Dağına çıktım. 1923 yilinda
    """
dir(normalization)
tpl = normalization.build_turkish_keep_normalizer()
text = tpl(text)

print("======================")
print("text after normalization: " + text )
print("======================")


nlp = stanza.Pipeline(lang='tr', processors='tokenize')
doc = nlp(text)

for sentence in doc.sentences:
    # print(f'sentence: {sentence}')
    for token in sentence.tokens:
       print(f'token: {token.text}, start: {token.start_char}, end: {token.end_char}')
