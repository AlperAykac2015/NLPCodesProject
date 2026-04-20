import re


ABBREVIATIONS = {
    # Unvanlar
    'Dr', 'Doç', 'Prof', 'Yrd', 'Öğr', 'Arş', 'Gör', 'Op', 'Uzm',
    'Gen', 'Kur', 'Tüm', 'Alb', 'Yzb', 'Ütğm', 'Bnb', 'Asteğ', 'Tğm',
    # Genel kısaltmalar
    'vb', 'vs', 'vd', 'bk', 'bkz', 'krş', 'çev', 'der', 'ed', 'haz',
    'yay', 'yön', 'nşr', 'müt',
    # Yer / idari
    'Sok', 'Cad', 'Bul', 'Mah', 'Apt', 'Kat', 'No', 'Blk', 'İl', 'İlç',
    # Şirket / hukuk
    'Ltd', 'Şti', 'AŞ', 'BV',
    # Ölçü ve para
    'kg', 'gr', 'mg', 'km', 'cm', 'mm', 'lt', 'ml', 'TL', 'USD', 'EUR',
    # Zaman
    'Ocak', 'Şub', 'Mar', 'Nis', 'May', 'Haz', 'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara',
    'Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt', 'Paz',
    # Diğer
    'tel', 'Tel', 'faks', 'Faks',
}


class TurkishSentenceTokenizer:
    # Genel placeholder (URL, kısaltma, sıra sayısı, sayı)
    _PH_PREFIX  = '\x00PH'
    _PH_SUFFIX  = '\x00'
    # Cümle-sonu karma noktalama için ayrı prefix — boundary regex sadece bunu tanır
    _EP_PREFIX  = '\x00EP'
    _EP_SUFFIX  = '\x00'


    def __init__(self):
        self._counter = 0
        self._placeholders = {}
        self._build_patterns()


    def _build_patterns(self):
        abbr_pattern = '|'.join(re.escape(a) for a in sorted(ABBREVIATIONS, key=len, reverse=True))


        # URL ve e-posta
        self._re_url = re.compile(
            r'(?:https?://|www\.)\S+|[\w.+-]+@[\w-]+\.[\w.]+',
            re.IGNORECASE
        )


        # Karma noktalama dizileri: "..", "?.", "?...", "?......", "…", "?…" vb.
        # Tek başına "?" veya "!" cümle sonu olarak boundary regex'e bırakılır;
        # yalnızca çoklu veya karma diziler EP placeholder'ına alınır.
        self._re_ellipsis = re.compile(r'[.!?]{2,}|…')


        # Kısaltmalar — PH placeholder kullanır (boundary regex tarafından tanınmaz)
        self._re_abbr = re.compile(rf'\b(?:{abbr_pattern})\.(?=\s|$)|(?:[A-ZÇĞİÖŞÜ]\.)+')


        # Sıra sayıları — PH placeholder
        self._re_ordinal = re.compile(r'\b\d+\.(?=\s+(?:[a-zçğışöüA-ZÇĞİÖŞÜ])|(?:\'[a-z])|\s*$)')


        # Ondalık ve binlik ayırıcı — PH placeholder
        self._re_number = re.compile(r'\d+[.,]\d+')


        # Boundary regex: noktalama VEYA EP placeholder, ardından boşluk + büyük harf/rakam.
        # EP prefix/suffix değerleri \x00EP…\x00 — PH prefix'ten farklı olduğu için
        # kısaltma/sıra/sayı placeholder'ları bu gruba girmez.
        _ep = r'\x00EP\d+\x00'
        self._re_sentence_boundary = re.compile(
            rf'([.!?]+|{_ep})'        # grup 1: tek/çoklu noktalama ya da EP placeholder
            r'(["\'\)\]\}»]*)'        # grup 2: isteğe bağlı kapatan tırnak/parantez
            r'(\s+)'                  # grup 3: zorunlu boşluk
            r'(?=[A-ZÇĞİÖŞÜ\d"\x00])'  # ileriye bakış: büyük harf, rakam veya herhangi placeholder
        )


    def _make_ph(self, text):
        self._counter += 1
        key = f'{self._PH_PREFIX}{self._counter}{self._PH_SUFFIX}'
        self._placeholders[key] = text
        return key


    def _make_ep(self, text):
        self._counter += 1
        key = f'{self._EP_PREFIX}{self._counter}{self._EP_SUFFIX}'
        self._placeholders[key] = text
        return key


    def _mask_urls(self, text):
        return self._re_url.sub(lambda m: self._make_ph(m.group()), text)


    def _mask_ellipsis(self, text):
        # Karma noktalama → EP placeholder (boundary regex tarafından cümle sonu olarak tanınır)
        return self._re_ellipsis.sub(lambda m: self._make_ep(m.group()), text)


    def _mask_abbreviations(self, text):
        return self._re_abbr.sub(lambda m: self._make_ph(m.group()), text)


    def _mask_ordinals(self, text):
        return self._re_ordinal.sub(lambda m: self._make_ph(m.group()), text)


    def _mask_numbers(self, text):
        return self._re_number.sub(lambda m: self._make_ph(m.group()), text)


    def _restore_placeholders(self, text):
        pattern = re.compile(r'\x00(?:PH|EP)\d+\x00')
        return pattern.sub(lambda m: self._placeholders.get(m.group(), m.group()), text)


    def _split_on_boundaries(self, text):
        # re.split() ile 3 capture group'lu pattern kullanıyoruz.
        # Sonuç: [metin, punct, closing, ws, metin, punct, closing, ws, ..., son_metin]
        # Her döngüde 4 eleman tüketiriz (metin + 3 grup), son kalan metin tekdir.
        parts = self._re_sentence_boundary.split(text)
        sentences = []
        i = 0
        while i < len(parts):
            # Bir sonraki 3 grup mevcut mu?
            if i + 3 < len(parts):
                chunk = parts[i]
                punct = parts[i + 1]
                closing = parts[i + 2]
                # parts[i + 3] boşluk grubu — cümleye dahil etmiyoruz
                sentence = (chunk + punct + closing).strip()
                if sentence:
                    sentences.append(sentence)
                i += 4          # ← Hata düzeltmesi: 3 grup + 1 boşluk = 4 adım
            else:
                # Son parça: boundary eşleşmesi olmayan kalan metin
                if parts[i].strip():
                    sentences.append(parts[i].strip())
                i += 1
        return sentences


    def tokenize(self, text):
        if not text or not text.strip():
            return []


        self._counter = 0
        self._placeholders = {}


        text = self._mask_urls(text)
        text = self._mask_ellipsis(text)       # ← ellipsis maskesi önce gelir
        text = self._mask_abbreviations(text)
        text = self._mask_ordinals(text)
        text = self._mask_numbers(text)


        sentences = self._split_on_boundaries(text)


        result = []
        for sentence in sentences:
            restored = self._restore_placeholders(sentence)
            cleaned = restored.strip()
            if len(cleaned) >= 2:
                result.append(cleaned)


        return result

text = """Bugün pazar gittim. Pazardan 12.5 kilo elma aldım. Sonra Prof. Dr. Ali Serçe'ya, ali@edu.tr uğradım. 
Bugün 04.04.2026 Cumartesi! Okula gittin mi?.. Ben Ne5?? hamlesini oynadım. Hocam Ahmet'in durumu nasıl?????
Ahmet çok başarılı (!) bir öğrenci! Anladım"""

text = """Bugün pazar gittim. Pazardan 12.5 kilo elma aldım. Sonra Prof. Dr. Ali Serçe'ya uğradım. 
Bugün 04.04.2026 Cumartesi! Okula gittin mi?.. Ben Ne5?? hamlesini oynadım. Hocam Ahmet'in durumu nasıl?????
Ahmet çok başarılı (!) bir öğrenci! Anladım. Öğr. üyesi Ali'yi, de gördün mü? Diyorsun ki vs. vs.. Hayır, o okulu bırakmış Aselsan A.Ş'ye girmiş. Sn. Bakan da oarada mıydı?"""


tst = TurkishSentenceTokenizer()
result = tst.tokenize(text)


for i, sentence in enumerate(result, 1):
    print(f"{i}. {sentence}")
