from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

# Word Analysis
words = ["playing", "played", "plays", "player"]

print("Word Analysis:")

for word in words:
    root = stemmer.stem(word)
    print(word, "->", root)

# Word Generation
root = "play"
suffixes = ["s", "ed", "ing", "er"]

print("\nWord Generation:")

for suffix in suffixes:
    print(root + suffix)