
from nltk.probability import ConditionalFreqDist
TEXT1 = """Artificial Intelligence is transforming the modern world.
It enables computers to learn from data, recognize patterns,
understand human language, and solve complex problems.
Artificial Intelligence is useful in many applications."""
words = TEXT1.split()
cfd = ConditionalFreqDist(
    (len(word), word) for word in words
)
print("Conditional Frequency Distribution:")
print(cfd)
print("\nWords with 5 Characters:")
print(list(cfd[5].keys()))
print("\nFrequency of 5-letter words:")
print(cfd[5])
