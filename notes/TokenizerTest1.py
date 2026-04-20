import turkish_normalization
import fsa_tokenizer2

# print(turkish_normalization.__file__)

text = "bugün 06ankara plaka gördüm. Türkiye'nin başkenti Ankara'dır"
turkish_normalizer = turkish_normalization.build_turkish_normalizer()
normalized_text = turkish_normalizer(text)
tokens = fsa_tokenizer2.tokenize_fsa(text)
print(tokens)