#pip install g2p_eni
import nltk
from g2p_en import G2p

nltk.download('averaged_perceptron_tagger_eng')

g2p = G2p()

text = "Hello world"

phonemes = g2p(text)

print("Input Text:", text)
print("Phonemes:", phonemes)