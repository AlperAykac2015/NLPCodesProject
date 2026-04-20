import normalizer
import spacy

def spacy_word_tokenizer(corpus):  
    tn = normalizer.build_spacy_turkish_normalizer()
    normalized_corpus = [tn(text) for text in corpus]
    print(normalized_corpus)
    
    nlp = spacy.load('tr_core_news_md')
    for text in normalized_corpus:
        doc = nlp(text)
        for token in doc:
            yield token
            
from collections import defaultdict
import re

class BPETokenizer:
    def __init__(self, vocab_size, end_of_word_symbol='</w>'):
        self.vocab_size = vocab_size
        self.end_of_word_symbol = end_of_word_symbol
        self.word_freqs = {}  
        self.vocab = {}           
        self.splits = {}   
        self.merge_rules = []     
        
    def _build_word_freqs(self, tokens):
        self.word_freqs = defaultdict(int)
        for word in tokens:
            self.word_freqs[word] += 1
    
    def _word_to_splits(self, word):
        chars = list(word)
        chars[-1] += self.end_of_word_symbol       
        return chars
    
    def _init_splits(self):
        self.splits = {}
        for word in self.word_freqs:
            self.splits[word] = self._word_to_splits(word)
            
    def _get_pair_freqs(self):
        freqs_dict = defaultdict(int)
        for word, subwords in self.splits.items():
            if len(subwords) < 2:
                continue
            for i in range(len(subwords) - 1):
                pair = subwords[i], subwords[i + 1]
                freqs_dict[pair] += self.word_freqs[word]   
        return freqs_dict
    
    def _get_best_pair(self, freqs_dict):
        if not freqs_dict:
            return None
        max_pair = max(freqs_dict, key=lambda pair: (freqs_dict[pair], pair))
        return max_pair                       
            
    def train(self, tokens):
        self._build_word_freqs(tokens)
        self._init_splits()
        
        initial_vocab = set()
        for token in tokens:      
            initial_vocab.update(token)
        current_vocab_size = len(initial_vocab)
        
        while current_vocab_size < self.vocab_size:
            freq_dict = self._get_pair_freqs()
            best_pair = self._get_best_pair(freq_dict)
            
        
        
        
        
# test 

corpus = [
        "Bugün hava çok güzel. Parka gidelim mi?",
        "Bugün lastiğin havası sönmüş, ben onu parkta şişirdim.",
        "Alsancak'ta al bir bayrak gördüm. Prof. Dr. Ali Serçe de gelecek.",
        ]


all_tokens = (token.text for token in spacy_word_tokenizer(corpus))
bpe_tokenizer = BPETokenizer(300)
bpe_tokenizer.train(all_tokens)




