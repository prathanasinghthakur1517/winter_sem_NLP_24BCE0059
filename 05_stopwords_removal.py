
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')
TEXT1 = """Artificial Intelligence is changing the world.
It is helping computers understand human language.
The technology is useful in many applications."""
words = word_tokenize(TEXT1)
stop_words = set(stopwords.words('english'))
filtered_words = [
    word for word in words
    if word.lower() not in stop_words
]
print("Original Words:")
print(words)
print("\nStop Words:")
print([word for word in words if word.lower() in stop_words])
print("\nText After Stop Word Removal:")
print(filtered_words)
