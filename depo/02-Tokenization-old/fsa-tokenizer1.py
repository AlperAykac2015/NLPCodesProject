from enum import Enum
import string
import normalization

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
            state = State.NUMBER
        elif ch.isalpha():
            state = State.WORD
        elif ch in string.punctuation:
            state = State.PUNCT
            
    tokens = []
    current_token = ''
    
    state = State.START
    for next_ch in text:
        match state:
            case State.START:
                if not next_ch.isspace():
                    current_token = next_ch
                    setstate(next_ch)
                else:
                    state = State.SPACE
            case State.SPACE:
                if not next_ch.isspace():
                   setstate(next_ch)
                   current_token = next_ch
            case State.WORD:
                if next_ch.isspace() or next_ch in string.punctuation and next_ch != "'":
                    tokens.append((current_token, state.name))
                    current_token = next_ch
                    setstate(next_ch)
                else:
                    current_token += next_ch
            case State.NUMBER:
                if next_ch.isspace():
                    tokens.append((current_token, state.name))
                    current_token = ''
                    state = State.SPACE
                elif next_ch == '.':
                      current_token += next_ch
                elif next_ch in string.punctuation:
                    tokens.append((current_token, state.name))
                    current_token = next_ch
                    state = State.PUNCT
                elif next_ch.isalpha():
                    state = State.WORD
                    current_token += next_ch
                else:
                    current_token += next_ch
            case State.PUNCT:
                    tokens.append((current_token,state.name))
                    current_token = next_ch
                    setstate(next_ch)    
    
    if state != State.SPACE:
        tokens.append((current_token, state.name))
            
    return tokens


text = "bugün 06ankara plaka gördüm. Türkiye'nin başkenti Ankara'dır."

turkish_normalizer = normalization.build_turkish_normalizer()
normalized_text = turkish_normalizer(text)
tokens = tokenize_fsa(text)
print(tokens)



























