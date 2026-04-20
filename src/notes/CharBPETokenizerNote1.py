from tokenizers import CharBPETokenizer
from tokenizers import BPETokenizer

# Sample corpus as a list of sentences
corpus = [
    "Al ver git.",
    "Almak vermek gitmek.",
    "Alır verir gider.",
    "Alınan verildi.",
    "Verilen alındı.",
    "Gitmeden al.",
    "Almadan git.",
    "Vermeden git.",
    "Gitmeli almalı vermeli.",
    "Alınan verilen gidilen.",
    "Alındı verildi gidildi.",
    "Git al ver.",
    "Almak almadan gitmek.",
    "Vermek vermeden gitmek.",
    "Gider alır verir.",
    "Gitmek gitmeden almak.",
    "Gitmek gitmeden vermek.",
    "Almalı vermeden gitmeli.",
    "Vermeli almadan gitmeli.",
    "Verildi alındı gidildi.",
    "Al alma git.",
    "Ver al git.",
    "Gidilen alınan verilen.",
    "Alır almadan gider.",
    "Verir vermeden gider.",
    "Al gitmeden ver.",
    "Ver gitmeden al.",
    "Alınan gidilen verilen.",
    "Gidildi alındı.",
    "Gidildi verildi.",
    "Almak gitmeli.",
    "Vermek gitmeli.",
    "Almalı gitmek.",
    "Vermeli gitmek.",
    "Almadan vermeden gitmeli.",
    "Gitmeden almadan vermeli.",
    "Gitmeden vermeden almalı.",
    "Alır gider.",
    "Verir gider.",
    "Almadan vermek vermeden almak."
]

# Write corpus to a temporary text file for training
with open("corpus.txt", "w") as f:
    for line in corpus:
        f.write(f"{line}\n")

# Initialize the BPE tokenizer
tokenizer = CharBPETokenizer()
# tokenizer = BPETokenizer(300)

# Train the tokenizer on the corpus
tokenizer.train(files=["corpus.txt"], vocab_size=100, min_frequency=1)
print("=="*20)
print("Vocab size:", tokenizer.get_vocab_size())
print("Tokens:", tokenizer.get_vocab())
print("=="*20)
# Save the tokenizer
tokenizer.save_model(".", "bpe_tokenizer")

# Test the tokenizer
encoded = tokenizer.encode("almadan")
print("Encoded:", encoded.tokens)

# Decode tokens back to text
decoded = tokenizer.decode(encoded.ids)
print("Decoded:", decoded)