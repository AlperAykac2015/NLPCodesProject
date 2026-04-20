import re

def bpe_word_tokenize(text):
    special_patterns = [
        (r'\d{1,2}[./-]\d{1,2}[./-]\d{2,4}',                          'DATE'),
        (r'\d{1,3}(?:\.\d{3})+(?:,\d+)?',                             'REAL_NUMBER'),
        (r'\d+[.,]\d+',                                                'REAL_NUMBER'),
        (r'\d{1,2}:\d{2}(?::\d{2})?',                                 'TIME'),
        (r'\d+(?:[.,]\d+)?\s*(?:TL|USD|EUR|₺|\$|€)',                  'CURRENCY'),
        (r'(?:TL|USD|EUR|₺|\$|€)\s*\d+(?:[.,]\d+)?',                  'CURRENCY'),
        (r'%\d+(?:[.,]\d+)?',                                         'PERCENT'),
        (r'(?:0|\(\d{3}\)|\+\d{2})\s*\d{3}[\s-]?\d{3}[\s-]?\d{2,4}',  'TEL'),
        (r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',           'EMAIL'),
        (r'https?://[^\s<>"]+',                                       'URL'),
        (r'www\.[^\s<>"]+',                                           'URL'),
        (r'\d+/\d+',                                                  'RATIONAL'),
        (r'\d+(?:[.,]\d+)?\s*(?:kg|g|mg|km|m|cm|mm|lt|ml|m²|m³)',     'MEASURE'),
        (r'\d+',                                                      'INTEGER'),
    ]

    turkish_suffix = r"(?:'[a-zA-ZçÇğĞıİöÖşŞüÜ]+)?"
    labels = [label for _, label in special_patterns] + ['ABBR', 'WORD', 'PUNCTUATOR']

    combined = '|'.join(f'({p}{turkish_suffix})' for p, _ in special_patterns)

    abbr_pat  = r'([A-ZÇĞİÖŞÜ][a-zA-ZçÇğĞıİöÖşŞüÜ]+\.)'

    # turkish_suffix geri eklendi, apostrop ile gelen ekler sözcükle birlikte kalıyor
    word_pat  = r'([a-zA-ZçÇğĞıİöÖşŞüÜ]+' + turkish_suffix + r')'

    # Tek tırnak/apostrop ÇIKARILDI
    punct_pat = r'([.,!?;:()\"\-])'

    final_pattern = f'{combined}|{abbr_pat}|{word_pat}|{punct_pat}'

    tokens = []
    for m in re.finditer(final_pattern, text):
        token = m.group()
        if token.strip():
            tokens.append((token, labels[m.lastindex - 1]))
    return tokens

# Test 

text = "Prof. Dr. Ali Serçe'yi bugün 06ankara plaka gördüm. Türkiye'nin başkenti Ankara'dır. 3.14 nedir? aslank@csystem.org siyah-beyaz %50'si senin. $10"
tokens = bpe_word_tokenize(text)
for token, label in tokens:
    print(f'{token!r:30} → {label}')