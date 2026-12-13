
import nltk

from nltk.stem import PorterStemmer
from nltk.stem import WordNetLemmatizer
nltk.download('wordnet')
nltk.download('omw-1.4')
words = ["playing", "played", "studies",
         "running", "connected", "cars"]
ps = PorterStemmer()

print("STEMMING RESULTS:")

for word in words:
    print(word, "->", ps.stem(word))
lemmatizer = WordNetLemmatizer()

print("\nLEMMATIZATION RESULTS:")

for word in words:
    print(word, "->", lemmatizer.lemmatize(word, pos='v'))
