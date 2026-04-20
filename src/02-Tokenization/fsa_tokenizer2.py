from enum import Enum
import string
import turkish_normalization

class State(Enum):
    START = 0,
    WORD = 1,
    SPACE = 2,
    NUMBER = 3,
    PUNCT = 4,
    
def tokenize_fsa(text):
    def setstate(ch):
        nonlocal state
        if ch.isspace():
            state = State.SPACE
        elif ch.isdigit():
            state = State.DIGIT
        elif ch.isalpha():
            state = State.WORD
        elif ch in string.punctuation:
            state = State.PUNCT
            
    tokens = []
    current_token = ''
    
    state = State.START
    for next_ch in text:
        if next_ch.isspace():
            if state not in [State.START, State.SPACE]:
                tokens.append((current_token, state.name))
                setstate(next_ch)
                current_token = ''           
        elif next_ch.isalpha():
            if state in [State.SPACE, State.START]:
                current_token = next_ch
                setstate(next_ch)
            elif state == State.PUNCT:
                tokens.append((current_token, state.name))
                current_token = next_ch
                setstate(next_ch)
            elif state == State.NUMBER:
                state = State.WORD
            else:
                current_token += next_ch  
        elif next_ch in string.punctuation:
            if next_ch != "'":
                tokens.append((current_token, state.name))
                current_token = next_ch
                setstate(next_ch)
            else:
                current_token += next_ch
        elif next_ch.isdigit():
            if state == State.SPACE:
                state = State.NUMBER
            current_token += next_ch
            
    if state != State.SPACE:
        tokens.append((current_token, state.name))
                
    return tokens


text = "bugün 06ankara plaka gördüm. Türkiye'nin başkenti Ankara'dır"

turkish_normalizer = turkish_normalization.build_turkish_normalizer()
normalized_text = turkish_normalizer(text)
tokens = tokenize_fsa(text)
print(tokens)



























