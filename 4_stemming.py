from nltk.stem import PorterStemmer
from nltk.stem import SnowballStemmer
from nltk.stem import LancasterStemmer

# Create stemming objects
porter = PorterStemmer()
snowball = SnowballStemmer("english")
lancaster = LancasterStemmer()

words = ["playing", "played", "studies",
         "running", "connected", "beautiful"]

# Apply stemming
print("Word\t\tPorter\t\tSnowball\tLancaster")

for word in words:
    print(word, "\t", porter.stem(word), "\t\t",
          snowball.stem(word), "\t\t",
          lancaster.stem(word))