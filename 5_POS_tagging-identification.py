import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

text = "The beautiful girl reads a book."

# Tokenization
words = word_tokenize(text)

# POS Tagging
tags = nltk.pos_tag(words)

print("POS Tags:")

for word, tag in tags:
    print(word, "->", tag)

# Identify POS of a specific word
target = "book"

for word, tag in tags:
    if word == target:
        print("\nPOS of", target, ":", tag)