def generate_ngrams(text, n):
    tokens = text.lower().split()
    ngrams = []
    for i in range(len(tokens) - n + 1):
        gram = tuple(tokens[i : i + n])
        ngrams.append(gram)
    return ngrams


text = "doğal dil işleme çok eğlenceli bir alan"

print("Unigram:", generate_ngrams(text, 1))
print("Bigram :", generate_ngrams(text, 2))
print("Trigram:", generate_ngrams(text, 3))


from collections import Counter


def ngram_frequency(text, n):
    ngrams = generate_ngrams(text, n)
    freq = Counter(ngrams)
    return freq


corpus = """
derin öğrenme güçlü bir yöntemdir
makine öğrenmesi güçlü bir alandır
derin öğrenme makine öğrenmesinin bir alt alanıdır
"""

bigram_freq = ngram_frequency(corpus, 2)
print("En sık geçen 5 bigram:")
for gram, count in bigram_freq.most_common(5):
    print(f"  {' '.join(gram):<30} -> {count}")


