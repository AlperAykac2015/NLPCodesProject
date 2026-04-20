# from nltk.tokenize import word_tokenize
#
 #text = "Bugün hava çok güzeldi. Doç. Dr. Nuri Yılmaz ile okula gittik. Okulda 1.5 saat kaldık."
# tokens = word_tokenize(text, language='turkish')
# print(tokens)
#
# def word_tokenize(text, language="english", preserve_line=False):
#     sentences = [text] if preserve_line else sent_tokenize(text, language)
#     return [
#         token for sent in sentences for token in _treebank_word_tokenizer.tokenize(sent)
#     ]

print("==============================")

from nltk.tokenize.treebank import TreebankWordTokenizer

text = "Bugün hava çok güzeldi. Doç. Dr. Nuri Yılmaz ile okula gittik. Okulda 1.5 saat kaldık."

tbwt = TreebankWordTokenizer()
tokens = tbwt.tokenize(text)
print(tokens)

