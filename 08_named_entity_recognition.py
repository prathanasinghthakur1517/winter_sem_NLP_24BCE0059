
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('maxent_ne_chunker_tab')
nltk.download('words')
text = """Narendra Modi visited Microsoft in New Delhi.
He discussed Artificial Intelligence with the company."""
words = nltk.word_tokenize(text)
pos_tags = nltk.pos_tag(words)
named_entities = nltk.ne_chunk(pos_tags)
print("Named Entity Recognition Results:")
print(named_entities)
named_entities.pretty_print()
