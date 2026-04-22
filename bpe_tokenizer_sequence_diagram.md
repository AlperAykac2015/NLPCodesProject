# BPETokenizer Sequence Diagram

## Overview
This sequence diagram illustrates the flow of the BPETokenizer class from initialization through the training process.

```mermaid
sequenceDiagram
    participant Main as Main Code
    participant Tokenizer as BPETokenizer
    participant BuildFreqs as _build_word_freqs()
    participant InitSplits as _init_splits()
    participant WordSplits as _word_to_splits()
    participant GetPairFreqs as _get_pair_freqs()
    participant GetBestPair as _get_best_pair()

    Main->>Tokenizer: __init__(vocab_size=300, end_of_word_symbol)
    Note over Tokenizer: Initialize attributes:<br/>word_freqs = {}<br/>splits = {}<br/>merge_rules = []

    Main->>Tokenizer: train(tokens)
    
    Tokenizer->>BuildFreqs: _build_word_freqs(tokens)
    BuildFreqs->>BuildFreqs: Count frequency of each token
    BuildFreqs-->>Tokenizer: word_freqs populated

    Tokenizer->>InitSplits: _init_splits()
    InitSplits->>InitSplits: For each word in word_freqs
    InitSplits->>WordSplits: _word_to_splits(word)
    WordSplits->>WordSplits: Split word to chars<br/>Add end_of_word_symbol
    WordSplits-->>InitSplits: Return char list
    InitSplits-->>Tokenizer: splits dict built

    Tokenizer->>Tokenizer: Calculate initial_vocab_size<br/>current_vocab_size = len(unique_chars)

    loop While current_vocab_size < vocab_size (300)
        Tokenizer->>GetPairFreqs: _get_pair_freqs()
        GetPairFreqs->>GetPairFreqs: For each word, for each adjacent char pair<br/>Count pair frequency
        GetPairFreqs-->>Tokenizer: freq_dict (pair→frequency mapping)

        Tokenizer->>GetBestPair: _get_best_pair(freq_dict)
        GetBestPair->>GetBestPair: Find pair with max frequency<br/>(using frequency & lexicographic order)
        GetBestPair-->>Tokenizer: best_pair

        Note over Tokenizer: TODO: Merge best_pair in splits<br/>TODO: Update merge_rules<br/>TODO: Increment current_vocab_size
    end

    Note over Tokenizer: Training complete<br/>(Note: Implementation incomplete)
```

## Process Description

### 1. **Initialization Phase**
- BPETokenizer is instantiated with a target vocabulary size (300) and end-of-word symbol ("</w>")
- All internal data structures are initialized as empty

### 2. **Word Frequency Building**
- Input tokens are processed to count how many times each token/word appears
- Results stored in `word_freqs` dictionary

### 3. **Character Splitting Phase**
- Each word from word_freqs is split into individual characters
- The last character gets the end-of-word symbol appended
- Results stored in `splits` dictionary
- Example: "hello" → ['h', 'e', 'l', 'l', 'o</w>']

### 4. **Training Loop** (while current_vocab_size < target_vocab_size)
- **Get Pair Frequencies**: Find all adjacent character pairs and count their occurrences
- **Find Best Pair**: Identify the most frequent pair
- **Merge** (TODO): Merge the best pair into a single token
- **Update**: Record the merge rule and increment vocabulary size

## Key Data Structures

| Structure | Purpose |
|-----------|---------|
| `word_freqs` | Maps each word to its frequency count |
| `splits` | Maps each word to its current character-level split representation |
| `merge_rules` | Stores the sequence of merges performed |
| `vocab` | Final vocabulary (populated after training) |

## Notes
- The current implementation is incomplete - the training loop body needs to implement the actual merging logic
- The merge operation should update the `splits` dictionary and increment `current_vocab_size`
- BPE (Byte Pair Encoding) iteratively merges the most frequent adjacent token pairs

