import nltk
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from nltk.util import ngrams
from collections import Counter

nltk.download('punkt_tab')
nltk.download('wordnet')

# 1. Morphological Analysis
lemmatizer = WordNetLemmatizer()

words = ["playing", "played", "running", "walked"]

print("Morphological Analysis:")

for word in words:
    print(word, "->", lemmatizer.lemmatize(word, pos='v'))

# 2. N-Gram Generation
text = "I love NLP and I love Python"

tokens = word_tokenize(text.lower())

unigrams = list(ngrams(tokens, 1))
bigrams = list(ngrams(tokens, 2))
trigrams = list(ngrams(tokens, 3))

print("\nUnigrams:", unigrams)
print("Bigrams:", bigrams)
print("Trigrams:", trigrams)

# 3. N-Gram Smoothing (Laplace Smoothing)
unigram_count = Counter(tokens)
bigram_count = Counter(bigrams)

V = len(set(tokens))

w1 = "love"
w2 = "nlp"

probability = (bigram_count[(w1, w2)] + 1) / (unigram_count[w1] + V)

print("\nSmoothed Probability:", probability)