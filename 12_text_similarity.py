
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
sentence1 = "Natural Language Processing is a branch of Artificial Intelligence"
sentence2 = "Artificial Intelligence includes Natural Language Processing"
words1 = word_tokenize(sentence1.lower())
words2 = word_tokenize(sentence2.lower())
stop_words = set(stopwords.words('english'))

words1 = set(word for word in words1 if word.isalpha() and word not in stop_words)
words2 = set(word for word in words2 if word.isalpha() and word not in stop_words)
intersection = words1.intersection(words2)
union = words1.union(words2)

similarity = len(intersection) / len(union)

print("Sentence 1:", sentence1)
print("Sentence 2:", sentence2)
print("\nCommon Words:", intersection)
print("Jaccard Similarity:", similarity)
print("Similarity Percentage:", similarity * 100, "%")
