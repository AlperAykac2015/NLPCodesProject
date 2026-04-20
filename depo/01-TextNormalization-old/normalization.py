import unicodedata
import re
from typing import Tuple, Callable, List, Optional, Annotated

import emoji
import trinformal
import csv
from text2num import text_to_number

def unicode_normalize(text):
    return unicodedata.normalize('NFKC', text)

def case_normalize(text):
    return text.replace('İ', 'i').replace('I', 'ı').lower()

def asciify_turkish_normalize(text):
    return text.translate(str.maketrans('çğıöşüÇĞİÖŞÜ', 'cgiosuCGIOSU'))
        
def diacritical_normalize(text):
    chars = []
    for c in text:
        if c in 'çğıöşüÇĞİÖŞÜ':
            chars.append(c)
        else:
            nfd = unicodedata.normalize('NFD', c)
            for d in nfd:
                if unicodedata.category(d) != 'Mn':
                    chars.append(d)
    return ''.join(chars)
        
def whitespace_normalize(text):
    return re.sub(r'\s+|[\u200B\u200C\u200D\u2060\uFEFF]+', ' ', text).strip()

def punctuation_normalize(text):
    text = re.sub(r'[\u00AD\u2010\u2011\u2012\u2013\u2014\u2015'
                  '\u2017\u2E3A\u2E3B\u2212\uFE58\uFE63\uFF0D]', '-', text)
    text = re.sub(r'\u2026', '...', text)
    text = re.sub(r'[\uFF01]', '!', text)           # fullwidth !
    text = re.sub(r'[\uFF1F]', '?', text)           # fullwidth ?
    text = re.sub(r'[\uFF0E]', '.', text)           # fullwidth .
    text = re.sub(r'[\uFF0C]', ',', text)           # fullwidth ,
    text = re.sub(r'[\uFF1B]', ';', text)           # fullwidth ;
    text = re.sub(r'[\uFF1A]', ':', text)           # fullwidth :
    text = re.sub(r'\.{3,}', '...', text)           # dört ve üzeri noktayı üç noktaya indir
    text = re.sub(r'!{2,}',  '!!',   text)          # tekrarlanan ünlemi iki tane yap
    text = re.sub(r'\?{2,}', '??',   text)          # tekrarlanan soru işaretini iki tane yap
    text = re.sub(r',{2,}',  ',,',   text)          # tekrarlanan virgülü iki tane yap
    text = re.sub(r';{2,}',  ';;',   text)          # tekrarlanan noktalı virgülü iki tane yap
    text = re.sub(r':{2,}',  '::',   text)          # tekrarlanan iki noktayıiki tane yap
    text = re.sub(r'-{2,}',  '--',   text)          # tekrarlanan tireyi iki tane yap
    text = re.sub(r'(\?!)+|(!\?)+',  '!?', text)    # tekrarlanan ?! için !? yerleştir
    
    # noktalama işaretlerinden önceki boşlukları kaldır
    text = re.sub(r'\s+([.,!?;:\)])', r'\1', text) 
    # noktalama işaretlerinden sonra bir boşluk yerleştir
    text = re.sub(r''''([.,!?;:])(?![.,!?;:])(?=\S)''', r'\1 ', text)
                  
    return text

def apostrophe_normalize(text):
    text = re.sub(r'[\u201C\u201D\u201E\u201F\u2033\u2036]', '"', text)     # çift tırnak varyantları
    text = re.sub(r'[\u2018\u2019\u201A\u201B\u2032\u2035]', "'", text)     # tek tırnak varyantları
    return text

def url_normalize(text, strategy='token'):
    pattern_url = r'(https?:\/\/)?(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)'
    
    if strategy == 'token':
        normalized_text = re.sub(pattern_url, '<URL>', text)    
    elif strategy == 'remove':
        normalized_text = re.sub(pattern_url, '', text)    
    elif strategy == 'domain':
        pattern_domain = r'(?:https?:\/\/)?(?:www\.)?([-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6})\b(?:[-a-zA-Z0-9()@:%_\+.~#?&//=]*)'
        normalized_text = re.sub(pattern_domain, r'\1', text)   
    elif strategy == 'keep':
        normalized_text = text
    else:
        raise ValueError('invalid startegy')
    return normalized_text
        
def url_normalize_simple(text, strategy='token'):
    pattern_url = r'https?://(www\.)?[^\s]+|www\.[^\s]+'
    
    if strategy == 'token':
        normalized_text = re.sub(pattern_url, '<URL>', text)    
    elif strategy == 'remove':
        normalized_text = re.sub(pattern_url, '', text)    
    elif strategy == 'domain':
        pattern_domain1 = r'https?://([^/]+)([^\s]+)'
        pattern_domain2 = 'www\\.([^/]+)([^\s]+)'
        
        normalized_text = re.sub(pattern_domain1, r'\1', text)   
        normalized_text = re.sub(pattern_domain2, r'\1', normalized_text)   
    elif strategy == 'keep':
        normalized_text = text
    else:
        raise ValueError('invalid startegy')  
    return normalized_text

def email_normalize(text, strategy='token'):
    pattern = r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    if strategy == 'token':
        normalized_text = re.sub(pattern, '<EMAIL>', text)
    elif strategy == 'remove':
        normalized_text = re.sub(pattern, '', text)
    elif strategy == 'keep':
        normalized_text  = text
    else:
        raise ValueError('Invalid strategy')
    return normalized_text
        
def turkish_number_normalize(text, strategy='token'):
    text = text_to_number(text)
    text = re.sub(r'(\d+)\.(\d{3})', r'\1\2', text)
    text = re.sub(r'(\d+),(\d+)', r'\1.\2', text)
    text = re.sub(r'%\s*(\d+)', r'%\1', text)
    
    match strategy:
        case 'token':
            text = re.sub(r'\d+([.,]\d+)*', '<NUM>', text)
        case 'remove':
            text = re.sub(r'\d+([.,]\d+)*', '', text)
        case 'keep':
            pass
        case _: 
            raise ValueError('invalid strategy')  
            
    return text

def emoji_normalize(text, strategy='token'):
    match strategy:
        case 'token':
            text = emoji.replace_emoji(text, '<EMOJI>')   
        case 'remove':
            text = emoji.replace_emoji(text, '')   
        case 'text':
            text = emoji.demojize(text)   
        case 'keep':
            pass
        case _: 
            raise ValueError('invalid strategy')  
            
    return text
    
def hashtag_mention_normalize(text, strategy='token'):
    match strategy:
        case 'token':
            text = re.sub(r'#\w+', '<HASHTAG>', text)   
            text = re.sub(r'@\w+', '<MENTION>', text)   
        case 'remove':
            text = re.sub(r'#\w+', '', text)   
            text = re.sub(r'@\w+', '', text)   
        case 'separate':
            text = re.sub(r'#(\w+)', r'\1', text)   
            text = re.sub(r'@(\w+)', '\1', text)   
        case 'keep':
            pass
        case _: 
            raise ValueError('invalid strategy')  
            
    return text

def informal_normalize(text):
    def informal_convert(m):
        value = trinformal.TURKISH_INFORMAL.get(m[0])
        return value or m[0]
            
    return re.sub(r"\b[\w']+\b", informal_convert, text)

def dmy_normalize(num: int):
    if num < 10:
        return f'0{num}'
    else:
        return str(num)

def informal_large_normalize(text):
    with open('../Data/expanded_turkish_misspellings.csv', encoding='utf-8') as f:
        next(f)
        d = {key: value  for key, value in csv.reader(f)}
        
        def informal_convert(m):
            value = d.get(m[0])
            return value or m[0]
                
        return re.sub(r"\b[\w']+\b", informal_convert, text) 
    
def synonym_normalize(text):
    def syn_csv2dict(path):
        with open(path, encoding='utf-8') as f:
            next(f)
            canon_dict = {}
            for canon_word, syn_words in csv.reader(f):
                for syn_word in syn_words.split('|'):
                    canon_dict[syn_word] = canon_word        
        return canon_dict
    
    canon_dict = syn_csv2dict('../Data/tr-synonyms.csv')
    
    def replace(match):
        return canon_dict.get(match[0], match[0])

    pipe_pattern = '|'.join(re.escape(s) for s in sorted(canon_dict, key=len, reverse=True))
    pattern = '(?<![a-zA-ZçÇğĞıİöÖşŞüÜ])(' + pipe_pattern + ')(?![a-zA-ZçÇğĞıİöÖşŞüÜ])'
    return re.sub(pattern, replace, text)

def repeated_chars_normalize(text, max_repeat=2):
    pattern = r'(.)\1{' + str(max_repeat) + ',}'
    replacement = r'\1' * max_repeat
    
    text = re.sub(pattern, replacement, text)  
    return text

# type definition for Stepper
Stepper = List[Tuple[Annotated[str, "short name"], Annotated[Callable, "process function"]]]

class PreprocessingPipeline:
    def __init__(self, steps: Optional[Stepper] = None):
        self.steps: Stepper = steps or []
     
    def add_step(self, name, f):
        self.steps.append((name, f))
        
    def pop_step(self):
        return self.steps.pop()
    
    def insert_step(self, index, name, f):
        self.steps.insert(index, (name, f))
            
    def remove_step(self, name):
        for i in range(len(self.steps)):
            if self.steps[i][0] == name:
                return self.steps.pop(i)
           
    def __call__(self, text):
        for _, f in self.steps:
            text = f(text)
        return text
            
def build_turkish_normalizer():
    return PreprocessingPipeline([
        ('UN', unicode_normalize),
        # ('123', dmy_normalize), # type error
        ('CN', case_normalize), 
        ('DCN', diacritical_normalize), 
        ('WSN', whitespace_normalize), 
        ('PN', punctuation_normalize),
        ('AN', apostrophe_normalize),
        ('URLN', url_normalize),
        ('EMN', email_normalize),
        ('TNN', turkish_number_normalize),
        ('EMON', emoji_normalize),
        ('HMN', hashtag_mention_normalize),
        ('IFN', informal_normalize),
        ('SYN', synonym_normalize),
        ('RCN', repeated_chars_normalize),
        ])

def build_turkish_keep_normalizer():
    return PreprocessingPipeline([
        ('UN', unicode_normalize),
        # ('NM', turkish_number_normalize),
        ('CN', case_normalize), 
        ('DCN', diacritical_normalize), 
        ('WSN', whitespace_normalize), 
        ('PN', punctuation_normalize),
        ('AN', apostrophe_normalize),
        ('URLN', lambda text: url_normalize(text, strategy='keep')),
        ('EMN', lambda text: email_normalize(text, strategy='keep')),
        ('TNN', lambda text: turkish_number_normalize(text, strategy='keep')),
        ('EMON', lambda text: emoji_normalize(text, strategy='keep')),
        ('HMN', lambda text: hashtag_mention_normalize(text, strategy='keep')),
        ('IFN', informal_normalize),
        ('SYN', synonym_normalize),
        ('RCN', repeated_chars_normalize),
        ])

def build_ascii_normalizer():
    return PreprocessingPipeline([
        ('UN', unicode_normalize), 
        ('CN', case_normalize), 
        ('DCN', diacritical_normalize), 
        ('WSN', whitespace_normalize), 
        ('PN', punctuation_normalize),
        ('AN', apostrophe_normalize),
        ('IFN', informal_normalize),
        ('SYN', synonym_normalize),
        ('ASN', asciify_turkish_normalize),
        ('EMN', email_normalize),
        ('EMON', emoji_normalize),
        ('HMN', hashtag_mention_normalize),
        ('RCN', repeated_chars_normalize),
        ])
            
def build_spacy_turkish_normalizer():
    return PreprocessingPipeline([
        ('CN', case_normalize), 
        ('DCN', diacritical_normalize), 
        ('WSN', whitespace_normalize), 
        ('PN', punctuation_normalize),
        ('AN', apostrophe_normalize),
        ('TNN', lambda text: turkish_number_normalize(text, strategy='keep')),
        ('EMON', lambda text: emoji_normalize(text, strategy='keep')),
        ('IFN', informal_normalize),
        ('SYN', synonym_normalize),
        ('RCN', repeated_chars_normalize),
        ])

def build_zemberek_turkish_normalizer():
    return PreprocessingPipeline([
        ('UN', unicode_normalize), 
        ('DCN', diacritical_normalize), 
        ('WSN', whitespace_normalize), 
        ('PN', punctuation_normalize),
        ('AN', apostrophe_normalize),
        ('URLN', url_normalize),
        ('EMN', email_normalize),
        ('TNN', turkish_number_normalize),
        ('EMON', emoji_normalize),
        ('HMN', hashtag_mention_normalize),
        ('IFN', informal_normalize),
        ('SYN', synonym_normalize),
        ('RCN', repeated_chars_normalize),
        ])
    
