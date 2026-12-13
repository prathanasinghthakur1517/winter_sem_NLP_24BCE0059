
import nltk
nltk.download('brown')
from nltk.corpus import brown
print("Brown Corpus Categories:")
print(brown.categories())
print("\nFirst 20 Words:")
print(brown.words()[:20])
print("\nTotal Words:")
print(len(brown.words()))
print("\nFirst 5 Sentences:")
print(brown.sents()[:5])
