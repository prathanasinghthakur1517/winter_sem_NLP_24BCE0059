
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
text = "The student is studying Artificial Intelligence."
words = nltk.word_tokenize(text)
pos_tags = nltk.pos_tag(words)
print("Original Sentence:")
print(text)

print("\nPOS Tagging Results:")

for word, tag in pos_tags:
    print(word, ":", tag)
