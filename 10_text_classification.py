
import nltk
from nltk.classify import NaiveBayesClassifier
training_data = [
    ("I love this movie", "positive"),
    ("This movie is excellent", "positive"),
    ("Amazing and wonderful experience", "positive"),
    ("I enjoyed this film", "positive"),
    ("The movie was fantastic", "positive"),

    ("I hate this movie", "negative"),
    ("This movie is terrible", "negative"),
    ("Very boring and disappointing", "negative"),
    ("I disliked this film", "negative"),
    ("The movie was horrible", "negative")
]
def extract_features(sentence):
    words = sentence.lower().split()
    return {word: True for word in words}
training_features = [
    (extract_features(sentence), category)
    for sentence, category in training_data
]
classifier = NaiveBayesClassifier.train(training_features)
test_sentence = "This movie is wonderful"
features = extract_features(test_sentence)
result = classifier.classify(features)
print("Test Sentence:", test_sentence)
print("Predicted Category:", result)
classifier.show_most_informative_features()
