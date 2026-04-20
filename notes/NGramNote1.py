
s= "Bugün hava çok güzeldi. Parka gittik."
tokens = s.split()
n =2
for i in range(len(tokens) - (n-1)):
    t = tuple(tokens[i:i+n])
    print(t)

print("==" * 20)

import re


def word_ngrams(text, n, as_tuples=True):
    if n < 1:
        raise ValueError('n must be greater than 1')
    words = re.findall(r'[\w]+', text)
    if len(words) < n:
        return []


    ngram_list = []
    for i in range(len(words) - n + 1):
        gram = tuple(words[i : i + n])
        if as_tuples:
            ngram_list.append(gram)
        else:
            ngram_list.append(" ".join(gram))


    return ngram_list


text = 'bugün hava çok güzel. kırlara gittik, ama çok kalabalıktı.'


tokens = word_ngrams(text, 3)
for token in tokens:
    print(token)
