from enum import Enum, auto, field
import dataclass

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

@dataclass
class Token:
    text: str
    token_type: TokenType
    start: int
    end: int
    sentence_id: int = 0
    metadata: dict = field(default_factory=dict)

    def __repr__(self) -> str:
        return f"Token({self.text!r}, {self.token_type.name}, ({self.start},{self.end}))"

    def __len__(self) -> int:
        return len(self.text)

    