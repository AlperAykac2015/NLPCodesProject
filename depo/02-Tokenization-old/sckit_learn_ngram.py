from sklearn.feature_extraction.text import CountVectorizer

text = ["bugün hava çok güzeldi",
        "dün de hava çok güzeldi",
        "yarın hava nasıl olacak",
        "bilmiyorum nasıl olacak"
       ]

cv = CountVectorizer(ngram_range=(1, 2))
cv.fit(text)

print(cv.vocabulary_)
print('-' * 50)

print(list(cv.vocabulary_))


text = ["bugün hava nasıldı, bugün hava güzel miydi?", "bugün hava çok güzel miyidi?"]

transformed_text = cv.transform(text)
print(transformed_text.toarray())



