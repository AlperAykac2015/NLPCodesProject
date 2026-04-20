import re

STOPWORDS = {"the", "a", "is", "in", "it", "of", "and", "to", "was"}

def preprocess(text: str) -> list[str]:
    tokens = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    return [t for t in tokens if t not in STOPWORDS and len(t) > 2]

corpus = [
    "The quick brown fox jumps over the lazy dog.",
    "Python is a versatile and powerful language.",
    "It was the best of times, it was the worst of times.",
]

myTokens = [rw for row in corpus for rw in re.findall(r"\b[a-zA-Z]+\b", row.lower()) if rw not in STOPWORDS and len(rw) > 2]
print("\n:myTokens: ")
for i, doc in enumerate(myTokens):
    print(f'{i} - {doc}')


processed_corpus = [preprocess(doc) for doc in corpus]
print("\nProcessed corpus:")
for doc in processed_corpus:
    print(" ", doc)

