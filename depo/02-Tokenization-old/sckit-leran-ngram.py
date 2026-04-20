from sklearn.feature_extraction.text import CountVectorizer

text = ['Bugün hava çok güzeldi. Parka gittik. 123 tane kuş gördük']

cv = CountVectorizer(ngram_range=(2, 2), lowercase=False)
cv.fit(text)

print(cv.vocabulary_)
print('-' * 50)

print(list(cv.vocabulary_))





