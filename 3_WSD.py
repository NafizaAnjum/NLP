import nltk
from nltk.wsd import lesk
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab')
nltk.download('wordnet')

sentence1 = "I deposited money in the bank."
sentence2 = "I sat on the bank of the river."

word = "bank"

# Word Sense Disambiguation
sense1 = lesk(word_tokenize(sentence1), word)
sense2 = lesk(word_tokenize(sentence2), word)

print("Sentence 1:", sentence1)
print("Meaning:", sense1.definition())

print("\nSentence 2:", sentence2)
print("Meaning:", sense2.definition())