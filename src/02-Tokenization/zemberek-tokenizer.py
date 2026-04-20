import normalization
from zemberek import TurkishTokenizer

text = """
    Ağrı dağı çok yüksek, ama Uludağ da yüksek! Prof. Dr. Ahmet Enünlü oradaki bir hastanede çalışıyordu
"""

tpl = normalization.build_zemberek_turkish_normalizer()
text = tpl(text)

tt = TurkishTokenizer.DEFAULT;
tokens = tt.tokenize(text)
for token in tokens:
    print(f'text: {token.content}, type: {token.type_}, start: {token.start}, end: {token.end}')


