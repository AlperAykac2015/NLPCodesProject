import re

def advanced_turkish_tokenizer(text):
    special_patterns = [
        (r'\d{1,2}[./-]\d{1,2}[./-]\d{2,4}',                          'DATE'),
        (r'\d{1,3}(?:\.\d{3})+(?:,\d+)?',                             'REAL_NUMBER'),
        (r'\d+,\d+',                                                  'REAL_NUMBER'),
        (r'\d{1,2}:\d{2}(?::\d{2})?',                                 'TIME'),
        (r'\d+(?:[.,]\d+)?\s*(?:TL|USD|EUR|₺|\$|€)',                  'CURRENCY'),
        (r'(?:TL|USD|EUR|₺|\$|€)\s*\d+(?:[.,]\d+)?',                  'CURRENCY'),
        (r'\d+(?:[.,]\d+)?%',                                         'PERCENT'),
        (r'(?:0|\(\d{3}\)|\+\d{2})\s*\d{3}[\s-]?\d{3}[\s-]?\d{2,4}',  'TEL'),
        (r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',           'EMAIL'),
        (r'https?://[^\s<>"]+',                                       'URL'),
        (r'www\.[^\s<>"]+',                                           'URL'),
        (r'\d+/\d+',                                                  'RATIONAL'),
        (r'\d+(?:[.,]\d+)?\s*(?:kg|g|mg|km|m|cm|mm|lt|ml|m²|m³)',     'MEASURE'),
        (r'\d+',                                                      'INTEGER'),
    ]

    turkish_suffix = r"(?:'[a-zA-ZçÇğĞıİöÖşŞüÜ]+)?"

    labels = [label for _, label in special_patterns] + ['WORD', 'PUNCTUATOR']

    combined = '|'.join(f'({p}{turkish_suffix})' for p, _ in special_patterns)
    word_pat  = r'([a-zA-ZçÇğĞıİöÖşŞüÜ]+(?:[-\'][a-zA-ZçÇğĞıİöÖşŞüÜ]+)*)'
    punct_pat = r'([.,!?;:()\"\-])'

    final_pattern = f'{combined}|{word_pat}|{punct_pat}'

    tokens = []
    for m in re.finditer(final_pattern, text):
        token = m.group()
        if token.strip():
            tokens.append((token, labels[m.lastindex - 1]))

    return tokens


text = "bugün hava çok güzel. Ama 12/01/2026'da çok kötüydü. Hava güzel olursa aslank@csystem.org'ye bir e-posta gönderir misin?"
tokens = advanced_turkish_tokenizer(text)
for token, label in tokens:
    print(f"{token:30} → {label}")