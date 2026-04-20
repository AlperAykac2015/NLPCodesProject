"""
Turkish NLP — Finite State Machine Tokenizer
=============================================
@dataclass dekoratörü ve type annotation kullanmadan,
karakter karakter ilerleyen durum makinesi tabanlı Türkçe tokenizer.

Durum geçiş mantığı:
    δ(mevcut_durum, karakter) → yeni_durum

Her döngüde önce mevcut durum, sonra gelen karakter kontrol edilir.
"""

from enum import Enum, auto
import turkish_normalization

# ─── Token Türleri ────────────────────────────────────────────────────────────

class TokenType(Enum):
    WORD         = auto()
    NUMBER       = auto()
    PUNCTUATION  = auto()
    URL          = auto()
    EMAIL        = auto()
    HASHTAG      = auto()
    MENTION      = auto()
    DATE         = auto()
    ABBREVIATION = auto()
    UNKNOWN      = auto()


# ─── Durum Makinesi Durumları ─────────────────────────────────────────────────

class State(Enum):
    IDLE              = auto()
    WORD              = auto()
    APOSTROPHE_SUFFIX = auto()
    NUMBER            = auto()
    NUMBER_DOT        = auto()
    FLOAT             = auto()
    DATE_PART         = auto()
    URL_BODY          = auto()
    EMAIL_LOCAL       = auto()
    EMAIL_DOMAIN      = auto()
    HASHTAG           = auto()
    MENTION           = auto()
    PUNCTUATION       = auto()


# ─── Token Sınıfı (@dataclass kullanmadan) ────────────────────────────────────

class Token:
    """
    Tek bir tokenin metin, tür ve konum bilgisini taşır.

    Nitelikler:
        text        : Token'ın normalize edilmiş metni.
        token_type  : TokenType enum üyesi.
        start       : Orijinal metindeki başlangıç karakter indeksi.
        end         : Orijinal metindeki bitiş karakter indeksi (dahil değil).
        sentence_id : Hangi cümleye ait olduğu (varsayılan 0).
        metadata    : Ek bilgiler için serbest sözlük.
    """

    def __init__(self, text, token_type, start, end, sentence_id=0, metadata=None):
        self.text        = text
        self.token_type  = token_type
        self.start       = start
        self.end         = end
        self.sentence_id = sentence_id
        self.metadata    = metadata if metadata is not None else {}

    def __repr__(self):
        return f'Token({self.text!r}, {self.token_type.name}, ({self.start},{self.end}))'

    def __len__(self):
        return len(self.text)

    def __eq__(self, other):
        if not isinstance(other, Token):
            return NotImplemented
        return (
            self.text       == other.text
            and self.token_type == other.token_type
            and self.start      == other.start
            and self.end        == other.end
        )


# ─── Sabitler ─────────────────────────────────────────────────────────────────

TURKISH_ABBREVIATIONS = {
    'Dr', 'Prof', 'Doç', 'Yrd', 'Öğr', 'Arş', 'Gör',
    'Av', 'Müh', 'T.C', 'TDK', 'TÜBİTAK', 'TBMM',
    'vb', 'vd', 'vs', 'bkz', 'örn', 'yy', 'sf',
    'cm', 'mm', 'km', 'kg', 'gr', 'mg', 'lt', 'ml',
    'KB', 'MB', 'GB', 'TB', 'ms',
    'İst', 'Ank', 'İzm', 'no', 'No', 'sok', 'cad',
}

PUNCTUATION_CHARS = frozenset('.,!?;:()[]{}"\'-–—/\\«»…°')


# ─── FSA Tokenizer ────────────────────────────────────────────────────────────

class TurkishFSATokenizer:
    """
    Durum makinesi (FSA) tabanlı Türkçe tokenizer.

    Çalışma prensibi:
        Her karakter için:
            1. Mevcut duruma bak
            2. Karakteri değerlendir
            3. Durumu geçir veya token üret

    Regex yoktur; tüm kararlar karakter sınıfı fonksiyonları
    ve durum geçiş mantığıyla verilir.

    Kullanım:
        tok = TurkishFSATokenizer()
        tokens = tok.tokenize("Türkiye'de hava 37,5 derece.")
    """

    def __init__(self, lowercase=False, keep_punctuation=True, split_apostrophe=True):
        """
        lowercase         : Token metinleri küçük harfe çevrilsin mi.
        keep_punctuation  : Noktalama işaretleri token olarak üretilsin mi.
        split_apostrophe  : Türkçe kesme işareti ekleri ayrılsın mı.
                            Örn: "Türkiye'de" → ["Türkiye", "'de"]
        """
        self.lowercase        = lowercase
        self.keep_punctuation = keep_punctuation
        self.split_apostrophe = split_apostrophe
        self._abbreviations   = TURKISH_ABBREVIATIONS.copy()


    # ── Public API ────────────────────────────────────────────────────────────

    def tokenize(self, text):
        """Metni Token listesine çevirir."""
        if not text or not text.strip():
            return []
        return list(self._run_FSA(text))

    def tokenize_to_strings(self, text):
        """Yalnızca token metinlerini liste olarak döndürür."""
        return [t.text for t in self.tokenize(text)]

    def iter_tokens(self, text):
        """Büyük metinler için bellek dostu generator."""
        text = self._normalize(text)
        yield from self._run_FSA(text)

    def add_abbreviation(self, abbr):
        """Çalışma zamanında yeni kısaltma ekler."""
        self._abbreviations.add(abbr)


    # ── FSA Ana Döngüsü ───────────────────────────────────────────────────────

    def _run_FSA(self, text):
        """
        Metnin üzerinde tek geçişli FSA döngüsü.

        Değişkenler:
            state     : Makinenin şu anki durumu.
            buf       : Mevcut token için karakter tamponu (list).
            buf_start : Tampondaki ilk karakterin metin indeksi.
            i         : Mevcut karakter indeksi.
            n         : Metnin uzunluğu.
        """
        state     = State.IDLE
        buf       = []
        buf_start = 0

        i = 0
        n = len(text)

        while i < n:
            char = text[i]

            # ── DURUM: IDLE ───────────────────────────────────────────────────
            # Boşluk bekleniyor ya da yeni token başlayacak.
            if state == State.IDLE:

                if self._is_space(char):
                    i += 1

                elif char == '#':
                    buf, buf_start = [char], i
                    state = State.HASHTAG
                    i += 1

                elif char == '@':
                    buf, buf_start = [char], i
                    state = State.MENTION
                    i += 1

                elif self._is_letter(char):
                    # URL mu başlıyor? → "http://" veya "https://" veya "www."
                    url_end = self._lookahead_url(text, i)
                    if url_end > i:
                        yield Token(text[i:url_end], TokenType.URL, i, url_end)
                        i = url_end
                    else:
                        buf, buf_start = [char], i
                        state = State.WORD
                        i += 1

                elif self._is_digit(char):
                    buf, buf_start = [char], i
                    state = State.NUMBER
                    i += 1

                elif char in PUNCTUATION_CHARS:
                    if self.keep_punctuation:
                        yield Token(char, TokenType.PUNCTUATION, i, i + 1)
                    i += 1

                else:
                    i += 1  # Bilinmeyen karakter, atla

            # ── DURUM: WORD ───────────────────────────────────────────────────
            # Harf dizisi okunuyor.
            elif state == State.WORD:

                if self._is_letter(char) or char == '-':
                    buf.append(char)
                    i += 1

                elif char in ("'", '\u2019') and self.split_apostrophe:
                    # Kesme işareti → kelimeyi üret, eke geç
                    word_text = self._finalize_text(''.join(buf))
                    yield Token(
                        word_text,
                        self._classify_word(word_text),
                        buf_start, i
                    )
                    buf, buf_start = ["'"], i
                    state = State.APOSTROPHE_SUFFIX
                    i += 1

                elif char == '@':
                    # kelime@domain → e-posta
                    buf.append(char)
                    state = State.EMAIL_LOCAL
                    i += 1

                else:
                    # Kelime bitti → üret, durumu sıfırla
                    word_text = self._finalize_text(''.join(buf))
                    yield Token(
                        word_text,
                        self._classify_word(word_text),
                        buf_start, i
                    )
                    buf   = []
                    state = State.IDLE
                    # i artırılmıyor — bu karakteri IDLE'da işleyeceğiz

            # ── DURUM: APOSTROPHE_SUFFIX ──────────────────────────────────────
            # Kesme işaretinden sonra Türkçe ek okunuyor: "'de", "'nin"
            elif state == State.APOSTROPHE_SUFFIX:

                if self._is_letter(char):
                    buf.append(char)
                    i += 1

                else:
                    suffix_text = ''.join(buf)
                    yield Token(suffix_text, TokenType.WORD, buf_start, i)
                    buf   = []
                    state = State.IDLE

            # ── DURUM: NUMBER ─────────────────────────────────────────────────
            # Rakam dizisi okunuyor.
            elif state == State.NUMBER:

                if self._is_digit(char):
                    buf.append(char)
                    i += 1

                elif char in ('.', '/') and self._is_digit_at(text, i + 1):
                    # Nokta veya eğik çizgi + rakam → tarih başlangıcı olabilir
                    buf.append(char)
                    state = State.NUMBER_DOT
                    i += 1

                elif char == ',' and self._is_digit_at(text, i + 1):
                    # Virgül + rakam → ondalıklı sayı
                    buf.append(char)
                    state = State.FLOAT
                    i += 1

                elif char in ('%', '°'):
                    # Birim sembolü → sayıya ekle ve bitir
                    buf.append(char)
                    num_text = ''.join(buf)
                    yield Token(num_text, TokenType.NUMBER, buf_start, i + 1)
                    buf   = []
                    state = State.IDLE
                    i += 1

                else:
                    num_text = ''.join(buf)
                    yield Token(num_text, TokenType.NUMBER, buf_start, i)
                    buf   = []
                    state = State.IDLE

            # ── DURUM: NUMBER_DOT ─────────────────────────────────────────────
            # Sayı + nokta/slash görüldü: "12." ya da "12/"
            # Tarih mi (12.03.2024) yoksa float mu (12.5) belirsiz.
            elif state == State.NUMBER_DOT:

                if self._is_digit(char):
                    buf.append(char)
                    # İkinci nokta/slash gelirse → tarih
                    if self._is_date_separator_ahead(text, i):
                        state = State.DATE_PART
                    else:
                        state = State.FLOAT
                    i += 1

                else:
                    # Ne float ne tarih çıktı → sayı + noktalama olarak ayır
                    raw          = ''.join(buf)
                    number_part  = raw.rstrip('./\\')
                    sep_part     = raw[len(number_part):]

                    yield Token(number_part, TokenType.NUMBER, buf_start,
                                buf_start + len(number_part))
                    if self.keep_punctuation and sep_part:
                        sep_start = buf_start + len(number_part)
                        yield Token(sep_part, TokenType.PUNCTUATION,
                                    sep_start, sep_start + len(sep_part))
                    buf   = []
                    state = State.IDLE

            # ── DURUM: FLOAT ──────────────────────────────────────────────────
            # Ondalıklı sayı: "37,5" veya "37.5"
            elif state == State.FLOAT:

                if self._is_digit(char):
                    buf.append(char)
                    i += 1

                else:
                    float_text = ''.join(buf)
                    yield Token(float_text, TokenType.NUMBER, buf_start, i)
                    buf   = []
                    state = State.IDLE

            # ── DURUM: DATE_PART ──────────────────────────────────────────────
            # Tarih parçaları okunuyor: "12.03.2024"
            elif state == State.DATE_PART:

                if self._is_digit(char) or char in ('.', '/'):
                    buf.append(char)
                    i += 1

                else:
                    date_text = ''.join(buf).rstrip('./')
                    yield Token(date_text, TokenType.DATE, buf_start,
                                buf_start + len(date_text))
                    buf   = []
                    state = State.IDLE

            # ── DURUM: EMAIL_LOCAL ────────────────────────────────────────────
            # "kullanici@" kısmı okundu, domain bekleniyor.
            elif state == State.EMAIL_LOCAL:

                if self._is_letter(char) or self._is_digit(char) \
                        or char in ('.', '-', '_'):
                    buf.append(char)
                    state = State.EMAIL_DOMAIN
                    i += 1

                else:
                    # @ sonrası geçersiz → WORD olarak emit et
                    word_text = self._finalize_text(''.join(buf))
                    yield Token(word_text, TokenType.WORD, buf_start, i)
                    buf   = []
                    state = State.IDLE

            # ── DURUM: EMAIL_DOMAIN ───────────────────────────────────────────
            # E-posta domain kısmı okunuyor: "@ornek.com"
            elif state == State.EMAIL_DOMAIN:

                if self._is_letter(char) or self._is_digit(char) \
                        or char in ('.', '-'):
                    buf.append(char)
                    i += 1

                else:
                    email_text = ''.join(buf).rstrip('.')
                    yield Token(email_text, TokenType.EMAIL, buf_start,
                                buf_start + len(email_text))
                    buf   = []
                    state = State.IDLE

            # ── DURUM: HASHTAG ────────────────────────────────────────────────
            # "#yapay_zeka" okunuyor.
            elif state == State.HASHTAG:

                if self._is_letter(char) or self._is_digit(char) or char == '_':
                    buf.append(char)
                    i += 1

                else:
                    tag_text = ''.join(buf)
                    if len(tag_text) > 1:   # Tek "#" değilse token üret
                        yield Token(tag_text, TokenType.HASHTAG, buf_start, i)
                    buf   = []
                    state = State.IDLE

            # ── DURUM: MENTION ────────────────────────────────────────────────
            # "@kullanici" okunuyor.
            elif state == State.MENTION:

                if self._is_letter(char) or self._is_digit(char) or char == '_':
                    buf.append(char)
                    i += 1

                else:
                    mention_text = ''.join(buf)
                    if len(mention_text) > 1:
                        yield Token(mention_text, TokenType.MENTION, buf_start, i)
                    buf   = []
                    state = State.IDLE

        # ── Döngü Bitti: Tamponda Kalan Token ────────────────────────────────
        # Metin sona erdi ama tampon doluysa son token'ı üret.
        if buf:
            remaining = ''.join(buf)
            yield from self._flush_buffer(remaining, buf_start, state)


    # ── Tampon Boşaltma ───────────────────────────────────────────────────────

    def _flush_buffer(self, text, start, state):
        """
        Metin bitişinde tamponda kalan içeriği uygun türde token olarak üretir.
        Her durum için farklı token türü seçilir.
        """
        if not text:
            return

        end = start + len(text)

        if state == State.WORD:
            word_text = self._finalize_text(text)
            yield Token(word_text, self._classify_word(word_text), start, end)

        elif state == State.APOSTROPHE_SUFFIX:
            yield Token(text, TokenType.WORD, start, end)

        elif state in (State.NUMBER, State.FLOAT):
            yield Token(text, TokenType.NUMBER, start, end)

        elif state == State.DATE_PART:
            clean = text.rstrip('./')
            yield Token(clean, TokenType.DATE, start, start + len(clean))

        elif state == State.EMAIL_DOMAIN:
            clean = text.rstrip('.')
            yield Token(clean, TokenType.EMAIL, start, start + len(clean))

        elif state == State.HASHTAG:
            if len(text) > 1:
                yield Token(text, TokenType.HASHTAG, start, end)

        elif state == State.MENTION:
            if len(text) > 1:
                yield Token(text, TokenType.MENTION, start, end)

        elif state == State.NUMBER_DOT:
            # Belirsiz bitti → sayıyı ve ayracı ayır
            clean = text.rstrip('./')
            sep   = text[len(clean):]
            yield Token(clean, TokenType.NUMBER, start, start + len(clean))
            if self.keep_punctuation and sep:
                s = start + len(clean)
                yield Token(sep, TokenType.PUNCTUATION, s, s + len(sep))

        else:
            yield Token(text, TokenType.UNKNOWN, start, end)


    # ── Lookahead Yardımcıları ────────────────────────────────────────────────

    def _lookahead_url(self, text, pos):
        """
        pos konumundan itibaren URL başlıyor mu kontrol eder.
        Başlıyorsa URL'nin bitiş indeksini, başlamıyorsa pos'u döner.
        """
        prefixes = ('http://', 'https://', 'www.')
        for prefix in prefixes:
            end = pos + len(prefix)
            if text[pos:end].lower() == prefix:
                j = end
                while j < len(text) and not self._is_space(text[j]):
                    j += 1
                return j
        return pos

    def _is_date_separator_ahead(self, text, pos):
        """
        pos'tan sonra tekrar rakam + ayraç geliyorsa tarih formatı
        devam ediyor demektir.
        """
        i = pos
        n = len(text)
        while i < n and self._is_digit(text[i]):
            i += 1
        return i < n and text[i] in ('.', '/')


    # ── Karakter Sınıfı Fonksiyonları ─────────────────────────────────────────

    @staticmethod
    def _is_letter(char):
        """Türkçe veya ASCII harf kontrolü."""
        return char.isalpha()

    @staticmethod
    def _is_digit(char):
        """Rakam kontrolü."""
        return char.isdigit()

    @staticmethod
    def _is_digit_at(text, pos):
        """text[pos] bir rakam mı? Güvenli indeks kontrolü dahil."""
        return pos < len(text) and text[pos].isdigit()

    @staticmethod
    def _is_space(char):
        """Yaygın boşluk karakterleri kontrolü."""
        return char in (' ', '\t', '\n', '\r')


    # ── Normalizasyon ve Finalizasyon ─────────────────────────────────────────

    def _finalize_text(self, text):
        """lowercase açıksa Türkçe duyarlı dönüşüm uygular."""
        if self.lowercase:
            return self._turkish_lower(text)
        return text

    @staticmethod
    def _turkish_lower(text):
        """
        Türkçe büyük/küçük harf dönüşümü.
        Python'un varsayılan lower() metodu İ→i ve I→ı dönüşümünü
        doğru yapmaz; bu metot bunu düzeltir.
        """
        return text.replace('İ', 'i').replace('I', 'ı').lower()

    def _classify_word(self, word):
        """Kelimeyi kısaltma mı normal kelime mi diye sınıflandırır."""
        if word in self._abbreviations:
            return TokenType.ABBREVIATION
        return TokenType.WORD


# ─── Basit Test ───────────────────────────────────────────────────────────────


if __name__ == '__main__':
    
    tests = [
        "Türkiye'de hava sıcaklığı 37,5 derece oldu.",
        'Prof. Dr. Kaya, TÜBİTAK\'ın raporunu inceledi.',
        'Ziyaret: https://tubitak.gov.tr veya bilgi@tubitak.gov.tr',
        'Fiyat %12,5 arttı! Tarih: 12.03.2024 #ekonomi @hazine',
        'Ali\'nin Ayşe\'ye yazdığı mektup 2024\'te bulundu.',
        '<Ali>'
    ]
    
    tok = TurkishFSATokenizer(split_apostrophe=True)

    for text in tests:
        turkish_normalizer = turkish_normalization.build_turkish_keep_normalizer()
        normalized_text = turkish_normalizer(text)
        print(f'\n── {normalized_text}')
        for token in tok.tokenize(normalized_text):
            print(f'   {token.text:<25} [{token.token_type.name}]')
