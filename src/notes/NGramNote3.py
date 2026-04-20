def char_ngrams(word, n):
    word = word.lower()
    char_grams = []
    for i in range(len(word) - n + 1):
        char_grams.append(word[i : i + n])
    return char_grams


words = ["işleme", "öğrenme", "sınıflandırma"]

for word in words:
    print(f"\nKelime: {word}")
    print(f"  2-gram: {char_ngrams(word, 2)}")
    print(f"  3-gram: {char_ngrams(word, 3)}")
