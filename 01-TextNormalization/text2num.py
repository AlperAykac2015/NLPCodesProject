import re

ONES =  {
    'sıfır': 0, 'bir': 1, 'iki': 2, 'üç': 3, 'dört': 4,
    'beş': 5, 'altı': 6, 'yedi': 7, 'sekiz': 8, 'dokuz': 9
}


TENS = {
    'on': 10, 'yirmi': 20, 'otuz': 30, 'kırk': 40,
    'elli': 50, 'altmış': 60, 'yetmiş': 70, 'seksen': 80, 'doksan': 90

}

SCALES = {
    'yüz': 100, 'bin': 1000, 'milyon': 1_000_000, 'milyar': 1_000_000_000
}

ALL_NUMBERS = {**ONES, **TENS, **SCALES}

def turkish_text_to_number(text):
    
    words = text.split()
    
    current = 0
    total = 0
    for word in words:
        if word in ONES:
            current += ONES[word]
        elif word in TENS:
            current += TENS[word]
        elif word == 'yüz':
            current = 100 if current == 0 else current * 100
        elif word in SCALES:
            current = SCALES[word] if current == 0 else current * SCALES[word]
            total += current
            current = 0
    total += current
    return total
            
def text_to_number(text, threshold=2):  
    def convert_match(m):
        return str(turkish_text_to_number(m[0]))
    
    pattern = r'\b(?:' + '|'.join(ALL_NUMBERS.keys()) + r')(?:\s+(?:' + '|'.join(ALL_NUMBERS.keys()) + r'))' + \
            f'{{{threshold - 1},}}' + r'\b'
    text = re.sub(pattern, convert_match, text, flags=re.IGNORECASE)
    return text




