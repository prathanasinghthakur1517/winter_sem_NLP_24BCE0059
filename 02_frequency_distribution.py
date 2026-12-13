
from nltk import FreqDist
TEXT1 = """Artificial Intelligence is transforming the modern world.
It enables computers to learn from data, recognize patterns,
understand human language, and solve complex problems.
Artificial Intelligence is useful in many applications."""
words = TEXT1.split()
fd = FreqDist(words)
print("Frequency Distribution:")
print(fd)
print("\nMost Common Words:")
print(fd.most_common(5))
print("\nFrequency of Artificial:")
print(fd["Artificial"])
