
vocab_dict = {
    '<UNK>': 0,
    '<PAD>': 1,
    'bugün': 2,
    'hava': 3,
    'çok': 4,
    'güzel': 5,
    '!': 6,
    'durumuna': 7,
    'baktım': 8,
    'sıcak': 9,
    'olması': 10,
    'değil': 11
}
vocab_dict_rev = {value: key for key, value in vocab_dict.items()}



corpus = ['bugün hava çok güzel!', 'hava durumuna baktım', 'çok sıcak olması güzel değil']
vocab = set()
for corpora in corpus:
    vocab.update(corpora)


vocab_dict = {}
vocab_dict['<UNK>'] = 0
vocab_dict['<PAD>'] = 1


for token_id, token in enumerate(vocab, 2):
    vocab_dict[token] = token_id

vocab_dict_rev = {token_id: token for token, token_id in vocab_dict.items()}

special_patterns = [
        r'\d{1,2}[./-]\d{1,2}[./-]\d{2,4}',                           # tarihi fadelerini yakalar
        r'\d{1,3}(?:\.\d{3})+(?:,\d+)?',                              # Noktalı sayıları yakalar
        r'\d+,\d+',                                                   # Ondalıklı sayıları yakalar
        r'\d{1,2}:\d{2}(?::\d{2})?',                                  # Saatleri yakalar
        r'\d+(?:[.,]\d+)?\s*(?:TL|USD|EUR|₺|\$|€)',                   # Para birimlerini yakalar
        r'(?:TL|USD|EUR|₺|\$|€)\s*\d+(?:[.,]\d+)?',                   # Sembollü para birimlerini yakalar
        r'\d+(?:[.,]\d+)?%',                                          # Yüzde ifadelerini yakalar
        r'(?:0|\(\d{3}\)|\+\d{2})\s*\d{3}[\s-]?\d{3}[\s-]?\d{2,4}',   # Telefon numaralarını yakalar
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',            # E-postaları yakalar
        r'https?://[^\s<>"]+',                                        # URL'leri yakalar
        r'www\.[^\s<>"]+',                                            # URL'leri yakalar
        r'\d+/\d+',                                                   # Kesirli sayıları yakalar
        r'\d+(?:[.,]\d+)?\s*(?:kg|g|mg|km|m|cm|mm|lt|ml|m²|m³)',      # Ölçü birimlerini yakalar
        r'\d+',                                                       # Tamsayılarıyakalar
    ]


turkish_suffix = r"(?:'[a-zA-ZçÇğĞıİöÖşŞüÜ]+)?"
combined_pattern = '|'.join(f'{p}{turkish_suffix}' for p in special_patterns)
word_pattern = r"[a-zA-ZçÇğĞıİöÖşŞüÜ]+(?:[-'][a-zA-ZçÇğĞıİöÖşŞüÜ]+)*"
punctuation_pattern = r'[.,!?;:()\"\-]'

final_pattern = f'{combined_pattern}|{word_pattern}|{punctuation_pattern}'