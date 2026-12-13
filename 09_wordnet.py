
import nltk
from nltk.corpus import wordnet

nltk.download('wordnet')
nltk.download('omw-1.4')

word = "good"
synonyms = []

for syn in wordnet.synsets(word):
    for lemma in syn.lemmas():
        synonyms.append(lemma.name())

print("Synonyms of", word, ":")
print(set(synonyms))
antonyms = []

for syn in wordnet.synsets(word):
    for lemma in syn.lemmas():
        for antonym in lemma.antonyms():
            antonyms.append(antonym.name())

print("\nAntonyms of", word, ":")
print(set(antonyms))
