from collections import defaultdict
import re


class BPETokenizer:

    def __init__(self, vocab_size=300, end_of_word_symbol="</w>"):
        self.vocab_size = vocab_size
        self.end_of_word = end_of_word_symbol
        self.merge_rules = []
        self.vocab = {}
        self.word_freqs = {}
        self.splits = {}

    def _build_word_freqs(self, corpus):
        self.word_freqs = defaultdict(int)
        for sentence in corpus:
            for word in sentence.strip().split():
                self.word_freqs[word] += 1

    def _word_to_splits(self, word):
        """
        Bir kelimeyi karakter dizisine böler, son karaktere </w> ekler.
        "merhaba" -> ["m","e","r","h","a","b","a","</w>"]
        """
        chars = list(word)
        chars[-1] = chars[-1] + self.end_of_word  # son karakter + </w>
        return chars

    def _init_splits(self):
        self.splits = {}
        for word in self.word_freqs:
            self.splits[word] = self._word_to_splits(word)

    def _get_pair_freqs(self):
        pair_freqs = defaultdict(int)
        for word, freq in self.word_freqs.items():
            split = self.splits[word]
            if len(split) < 2:
                continue
            for i in range(len(split) - 1):
                pair = (split[i], split[i + 1])
                pair_freqs[pair] += freq
        return pair_freqs

    def _get_best_pair(self, pair_freqs):
        if not pair_freqs:
            return None
        best_pair = max(pair_freqs, key=lambda p: (pair_freqs[p], p))
        return best_pair

    def _merge_pair(self, pair):
        """
        Verilen çifti tüm splits içinde birleştirir.
        ("er", "h") -> "erh"  şeklinde her geçtiği yerde günceller.
        """
        token_a, token_b = pair
        merged = token_a + token_b

        for word in self.splits:
            split = self.splits[word]
            new_split = []
            i = 0
            while i < len(split):
                if i < len(split) - 1 and split[i] == token_a and split[i + 1] == token_b:
                    new_split.append(merged)
                    i += 2
                else:
                    new_split.append(split[i])
                    i += 1
            self.splits[word] = new_split

    def train(self, corpus, verbose=False):
        self._build_word_freqs(corpus)
        self._init_splits()

        initial_vocab = set()
        for split in self.splits.values():
            initial_vocab.update(split)
        current_vocab_size = len(initial_vocab)

        step = 0
        while current_vocab_size < self.vocab_size:
            # print(current_vocab_size)
            pair_freqs = self._get_pair_freqs()
            if not pair_freqs:
                break

            best_pair = self._get_best_pair(pair_freqs)
            best_freq = pair_freqs[best_pair]

            # Frekansı 1 olan birleştirmeler bilgi sağlamaz, durdur
            if best_freq < 2:
                break

            self.merge_rules.append(best_pair)
            self._merge_pair(best_pair)

            current_vocab_size += 1
            step += 1
        # Final vocab: tüm splits içindeki token kümesi
        self.vocab = defaultdict(int)
        for word, freq in self.word_freqs.items():
            for token in self.splits[word]:
                self.vocab[token] += freq

        if verbose:
            print(f"\nEğitim tamamlandı. Toplam birleştirme kuralı: {len(self.merge_rules)}")
            print(f"Final kelime dağarcığı boyutu: {len(self.vocab)}")

    # ------------------------------------------------------------------
    # 3. ENCODE (yeni metin tokenize etme)
    # ------------------------------------------------------------------

    def _apply_merge_rules(self, split):
        """
        Öğrenilmiş birleştirme kurallarını, verilen bir split listesine sırayla uygular.
        split: ["k","e","l","i","m","e","</w>"] gibi bir liste
        """
        for token_a, token_b in self.merge_rules:
            merged = token_a + token_b
            new_split = []
            i = 0
            while i < len(split):
                if i < len(split) - 1 and split[i] == token_a and split[i + 1] == token_b:
                    new_split.append(merged)
                    i += 2
                else:
                    new_split.append(split[i])
                    i += 1
            split = new_split
        return split

    def encode(self, text):
        """
        Metni token listesine dönüştürür.
        text: ham metin string'i
        Döndürür: token listesi
        """
        tokens = []
        for word in text.strip().split():
            split = self._word_to_splits(word)
            word_tokens = self._apply_merge_rules(split)
            tokens.extend(word_tokens)
        return tokens

    def encode_with_words(self, text):
        """
        Her kelimenin tokenize sonucunu ayrı ayrı gösterir.
        Eğitim/debug amacıyla kullanışlıdır.
        Döndürür: [(kelime, [token, ...]), ...]
        """
        result = []
        for word in text.strip().split():
            split = self._word_to_splits(word)
            word_tokens = self._apply_merge_rules(split)
            result.append((word, word_tokens))
        return result

    # ------------------------------------------------------------------
    # 4. DECODE
    # ------------------------------------------------------------------

    def decode(self, tokens):
        """
        Token listesini orijinal metne yakın bir string'e çevirir.
        </w> sembollerini boşluğa dönüştürerek kelimeleri birleştirir.
        """
        raw = "".join(tokens)
        text = raw.replace(self.end_of_word, " ").strip()
        return text

    # ------------------------------------------------------------------
    # 5. BİLGİ METODLARI
    # ------------------------------------------------------------------

    def get_vocab(self, top_n=None):
        """
        Kelime dağarcığını frekansa göre sıralı döndürür.
        top_n verilirse ilk N token döndürülür.
        """
        sorted_vocab = sorted(self.vocab.items(), key=lambda x: x[1], reverse=True)
        if top_n:
            return sorted_vocab[:top_n]
        return sorted_vocab

    def get_merge_rules(self, top_n=None):
        """
        Öğrenilen birleştirme kurallarını (sırasıyla) döndürür.
        """
        if top_n:
            return self.merge_rules[:top_n]
        return self.merge_rules

    def __repr__(self):
        return (
            f"BPETokenizer("
            f"vocab_size={self.vocab_size}, "
            f"learned_merges={len(self.merge_rules)}, "
            f"actual_vocab={len(self.vocab)})"
        )


corpus = [
    "düşük fiyatlı ürün, ",
    "yüksek fiyatlı ürün",
    "düşük kaliteli ürün",
    "yüksek kaliteli hizmet",
    "fiyat kalite dengesi",
    "ürün fiyatı düşük",
    "hizmet kalitesi yüksek",
    "fiyat kalitenin göstergesi değildir",
    "sülün ilginç bir hayvandır."
]

tokenizer = BPETokenizer(vocab_size=5000)
tokenizer.train(corpus, verbose=False)

text = "ürün yükselen fiyatlı"
result = tokenizer.encode(text)
print(result)
print(tokenizer.decode(result))
print(f'vocab: {tokenizer.vocab}')
print(f'merge_rules: {tokenizer.merge_rules}')
print(f'splits: {tokenizer.splits}')
print(f'word_freqs: {tokenizer.word_freqs}')


"""
print("\n--- İlk 10 Birleştirme Kuralı ---")
for i, rule in enumerate(tokenizer.get_merge_rules(top_n=10), 1):
    print(f"  {i:2d}. {rule[0]} + {rule[1]} -> {rule[0]+rule[1]}")


print("\n--- Encode Testi ---")
test_text = "düşük fiyatlı hizmet çok değişik"
tokens = tokenizer.encode(test_text)
print(f"Giriş : {test_text}")
print(f"Tokenlar: {tokens}")


print("\n--- Kelime Bazlı Encode ---")
for word, word_tokens in tokenizer.encode_with_words(test_text):
    print(f"  {word:20s} -> {word_tokens}")


print("\n--- Decode Testi ---")
print(f"Decode : {tokenizer.decode(tokens)}")


print(f"\n{tokenizer}")

"""
