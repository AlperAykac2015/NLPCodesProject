from nltk.tokenize import word_tokenize

text = "Bugün hava çok güzeldi. Doç. Dr. Nuri Yılmaz ile okula gittik. Okulda 1.5 saat kaldık."

tokens = word_tokenize(text, language='turkish')
print(tokens)

#------------------------------------------------------------------

from nltk.tokenize.treebank import TreebankWordTokenizer

tbwt = TreebankWordTokenizer()
tokens = tbwt.tokenize(text)
print(tokens)

#------------------------------------------------------------------

from nltk.tokenize.destructive import NLTKWordTokenizer

wt = NLTKWordTokenizer()
tokens = wt.tokenize(text)
print(tokens)
