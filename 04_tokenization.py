import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
TEXT1 = """Artificial Intelligence is powerful.
Natural Language Processing helps computers understand language.
NLTK is a Python library used for NLP."""
print("WORD TOKENIZATION:")
words = nltk.word_tokenize(TEXT1)
print(words)
print("\nSENTENCE TOKENIZATION:")
sentences = nltk.sent_tokenize(TEXT1)
print(sentences)
print("\nTotal Words:")
print(len(words))
print("\nTotal Sentences:")
print(len(sentences))
