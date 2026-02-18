import spacy
nlp = spacy.load("en_core_web_sm")

corpus = "Alice was beginning to get very tired of sitting by her sister on the bank, and of having nothing to do: once or twice she had peeped into the book her sister was reading, but it had no pictures or conversations in it, and what is the use of a book,thought Alice, without pictures or conversations?"

print(" ")
print("tokenization")
print(" ")

doc = nlp(corpus)
words = []
for token in doc:
    words.append(token.text)

print(f"Tokens: {words}")

print(" ")
print("part of speech tagging")
print(" ")

for token in doc:
    pos_tag = token.pos_
    meaning = spacy.explain(pos_tag)
    print(f"{token.text} = {pos_tag} ({meaning})")

print(" ")
print("named entities")
print(" ")

for entity in doc.ents:
    entity_type = spacy.explain(entity.label_)
    print(f"{entity.text} = {entity.label_} ({entity_type})")