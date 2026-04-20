"""
Turkish NLP Tokenizer — @dataclass ve type annotation'sız versiyon
==================================================================
Cümle tokenizasyonu ve kesme işareti yönetimi kaldırılmış,
yalnızca kelime düzeyinde tokenizasyon yapan Türkçe tokenizer.
"""

import re
from enum import Enum, auto


# ─── Token Türleri ────────────────────────────────────────────────────────────

class TokenType(Enum):
    WORD         = auto()
    PUNCTUATION  = auto()
    NUMBER       = auto()
    URL          = auto()
    EMAIL        = auto()
    HASHTAG      = auto()
    MENTION      = auto()
    DATE         = auto()
    TIME         = auto()
    ABBREVIATION = auto()
    EMOTICON     = auto()
    UNKNOWN      = auto()


# ─── Token Veri Yapısı ────────────────────────────────────────────────────────

class Token:

    def __init__(self, text, token_type, start, end):
        self.text       = text
        self.token_type = token_type
        self.start      = start
        self.end        = end

    def __repr__(self):
        return f'Token({self.text!r}, {self.token_type.name}, ({self.start},{self.end}))'

    def __len__(self):
        return len(self.text)

    def __eq__(self, other):
        if not isinstance(other, Token):
            return False
        return (self.text == other.text and
                self.token_type == other.token_type and
                self.start == other.start and
                self.end == other.end)


# ─── Türkçe Kısaltmalar ───────────────────────────────────────────────────────

TURKISH_ABBREVIATIONS = {
    'Dr', 'Prof', 'Doç', 'Yrd', 'Öğr', 'Arş', 'Gör', 'Uz',
    'Av', 'Mh', 'Müh', 'Tek',
    'T.C', 'T.B.M.M', 'T.D.K', 'TDK', 'TÜBİTAK', 'TÜİK', 'MEB',
    'TBMM', 'ÖSYM', 'YÖK', 'SGK', 'SSK',
    'cm', 'mm', 'km', 'kg', 'gr', 'mg', 'lt', 'ml', 'kHz', 'MHz', 'GHz',
    'KB', 'MB', 'GB', 'TB', 'ms', 'µs',
    'vb', 'vd', 'vs', 'bkz', 'örn', 'yy', 'yüz', 'sf', 's',
    'no', 'No', 'sok', 'Sok', 'cad', 'Cad', 'bul', 'Bul',
    'İst', 'Ank', 'İzm',
    'sn', 'dk', 'sa', 'dak',
}


# ─── Ana Tokenizer Sınıfı ─────────────────────────────────────────────────────

class TurkishTokenizer:
    """
    Türkçe metinler için kural tabanlı tokenizer.
    Cümle bölme yapılmaz; metin tek blok olarak tokenize edilir.

    Kullanım:
        tokenizer = TurkishTokenizer()
        tokenizer = TurkishTokenizer(lowercase=True, keep_punctuation=False)
    """

    _PATTERN_URL = re.compile(
        r'(?:https?://|www\.)\S+|(?:[a-zA-Z0-9-]+\.(?:com|net|org|gov|edu|io|co|tr)(?:/\S*)?)',
        re.IGNORECASE
    )
    _PATTERN_EMAIL    = re.compile(r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}')
    _PATTERN_HASHTAG  = re.compile(r'#[\w\u00C0-\u024F]+')
    _PATTERN_MENTION  = re.compile(r'@[\w\u00C0-\u024F]+')
    _PATTERN_DATE     = re.compile(r'\b(?:\d{1,2}[./\-]\d{1,2}[./\-]\d{2,4}|\d{4}[./\-]\d{1,2}[./\-]\d{1,2})\b')
    _PATTERN_TIME     = re.compile(r'\b\d{1,2}[:.]\d{2}(?:[:.]\d{2})?(?:\s*(?:AM|PM|am|pm))?\b')
    _PATTERN_NUMBER   = re.compile(r'\b\d{1,3}(?:[.,]\d{3})*(?:[.,]\d+)?(?:\s*%|\s*°[CcFfKk])?\b|\b\d+(?:[.,]\d+)?\b')
    _PATTERN_EMOTICON = re.compile(
        r'(?:[:;=8][\-o\*\']?[\)\]\(\[dDpP/\:\}\{@\|\\])'
        r'|(?:[\)\]\(\[dDpP/\:\}\{@\|\\][\-o\*\']?[:;=8])'
        r"|(?:<3|</3|:\*|:\'[\(\)]|;\))"
    )
    _PATTERN_PUNCTUATION = re.compile(r'[.,!?;:\(\)\[\]{}\"\'\-–—/\\«»…°]')
    _PATTERN_WORD        = re.compile(
        r'[a-zA-ZğüşıöçĞÜŞİÖÇ]+(?:[a-zA-ZğüşıöçĞÜŞİÖÇ\-]*[a-zA-ZğüşıöçĞÜŞİÖÇ]+)?',
        re.UNICODE
    )

    def __init__(self, lowercase=False, keep_punctuation=True, recognize_special_tokens=True):
        self.lowercase                = lowercase
        self.keep_punctuation         = keep_punctuation
        self.recognize_special_tokens = recognize_special_tokens
        self._abbreviation_set        = TURKISH_ABBREVIATIONS.copy()

    # ── Public API ────────────────────────────────────────────────────────────

    def tokenize(self, text):
        '''Metni token listesine çevirir.'''
        if not text or not text.strip():
            return []
        return self._tokenize_text(text)

    def tokenize_to_strings(self, text):
        '''Yalnızca token metinlerini döndürür.'''
        return [t.text for t in self.tokenize(text)]

    def iter_tokens(self, text):
        '''Bellek dostu token üreteci.'''
        yield from self.tokenize(text)

    def add_abbreviation(self, abbreviation):
        '''Kısaltma sözlüğüne yeni giriş ekler.'''
        self._abbreviation_set.add(abbreviation)

    def token_statistics(self, text):
        '''Tokenizasyon istatistiklerini döndürür.'''
        tokens = self.tokenize(text)
        type_counts = {}
        for token in tokens:
            type_name = token.token_type.name
            type_counts[type_name] = type_counts.get(type_name, 0) + 1
        return {
            'total_tokens': len(tokens),
            'unique_tokens': len({t.text for t in tokens}),
            'token_type_distribution': type_counts,
            'average_token_length': (
                sum(len(t) for t in tokens) / len(tokens) if tokens else 0.0
            ),
        }

    # ── İç Metodlar ──────────────────────────────────────────────────────────

    def _tokenize_text(self, text):
        '''
        Tüm metni tek seferde tokenize eder.
        Cümle bölme yapılmaz; offset doğrudan orijinal metne göredir.
        '''
        tokens = []
        consumed = [False] * len(text)

        if self.recognize_special_tokens:
            pattern_map = [
                (self._PATTERN_URL,      TokenType.URL),
                (self._PATTERN_EMAIL,    TokenType.EMAIL),
                (self._PATTERN_HASHTAG,  TokenType.HASHTAG),
                (self._PATTERN_MENTION,  TokenType.MENTION),
                (self._PATTERN_DATE,     TokenType.DATE),
                (self._PATTERN_TIME,     TokenType.TIME),
                (self._PATTERN_EMOTICON, TokenType.EMOTICON),
                (self._PATTERN_NUMBER,   TokenType.NUMBER),
            ]
            for pattern, token_type in pattern_map:
                for match in pattern.finditer(text):
                    if not any(consumed[match.start():match.end()]):
                        token_text = match.group()
                        if self.lowercase:
                            token_text = self._turkish_lowercase(token_text)
                        tokens.append(Token(token_text, token_type, match.start(), match.end()))
                        for k in range(match.start(), match.end()):
                            consumed[k] = True

        residual_tokens = self._tokenize_residual(text, consumed)
        tokens.extend(residual_tokens)

        tokens.sort(key=lambda t: t.start)
        return tokens

    def _tokenize_residual(self, text, consumed):
        '''Tüketilmemiş metin parçalarını kelime ve noktalama olarak tokenize eder.'''
        tokens = []
        seg_start = None

        for i in range(len(text) + 1):
            at_end = (i == len(text))
            is_boundary = at_end or consumed[i] or text[i] == ' '

            if not is_boundary:
                if seg_start is None:
                    seg_start = i
            else:
                if seg_start is not None:
                    segment = text[seg_start:i]
                    if segment.strip():
                        tokens.extend(self._tokenize_segment(segment, seg_start))
                    seg_start = None

        return tokens

    def _tokenize_segment(self, segment, offset):
        '''Bir metin segmentini kelime ve noktalama tokenlarına böler.'''
        tokens = []

        pos = 0
        while pos < len(segment):
            char = segment[pos]

            if char.isspace():
                pos += 1
                continue

            if self._is_letter(char):
                word_match = self._PATTERN_WORD.match(segment, pos)
                if word_match:
                    word_text = word_match.group()
                    token_type = self._classify_word(word_text)
                    normalized = self._turkish_lowercase(word_text) if self.lowercase else word_text
                    tokens.append(Token(normalized, token_type,
                                        offset + word_match.start(),
                                        offset + word_match.end()))
                    pos = word_match.end()
                else:
                    pos += 1

            elif self.keep_punctuation and self._PATTERN_PUNCTUATION.match(char):
                tokens.append(Token(char, TokenType.PUNCTUATION,
                                    offset + pos, offset + pos + 1))
                pos += 1
            else:
                pos += 1

        return tokens

    # ── Yardımcılar ───────────────────────────────────────────────────────────

    def _classify_word(self, word):
        if word in self._abbreviation_set:
            return TokenType.ABBREVIATION
        return TokenType.WORD

    @staticmethod
    def _is_letter(char):
        return char.isalpha() or char in 'ğüşıöçĞÜŞİÖÇ'

    @staticmethod
    def _turkish_lowercase(text):
        return text.replace('İ', 'i').replace('I', 'ı').lower()


# ─── Test ─────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    text = 'bugün hava çok güzel! Hep kırlara gittik. Doç. Dr. Ali de geldi'

    tok = TurkishTokenizer()
    for token in tok.tokenize(text):
        print(token)
