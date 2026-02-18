import spacy
nlp = spacy.load("en_core_web_sm")

#sentences
sentence1 = "Asheville is my most favorite place to live in."
sentence2 = "There are 31 days in the month of January."
sentence3 = "What are your plans for the summer?"
sentence4 = "I plan to go to Hawaii for a short trip."

sentences = [sentence1, sentence2, sentence3, sentence4]

print("                    ")
print("TOKENIZATION")
print("                    ")

# Tokenize each sentence

counter = 1
for sentence in sentences:
    print(f"\nSentence {counter}: '{sentence}'")
    
    # process the sentence with spaCy
    doc = nlp(sentence)
    
    # geting all the words
    words = []
    for token in doc:
        words.append(token.text)
    
    print(f"Tokens: {words}")
    counter += 1

print("                    ")
print("PART OF SPEECH TAGGING")
print("                    ")

# POS Tagging
counter = 1
for sentence in sentences:
    print(f"\nSentence {counter}: '{sentence}'")
    
    doc = nlp(sentence)
    
    print("Word".ljust(15) + "POS Tag".ljust(15) + "Meaning")
    print("____________________________________")
    
    for token in doc:
        pos_tag = token.pos_
        meaning = spacy.explain(pos_tag)
        print(f"{token.text.ljust(15)}{pos_tag.ljust(15)}{meaning}")
    
    counter += 1

print("                    ")
print("NAMED ENTITY RECOGNITION")
print("                    ")

# Entities Named
counter = 1
for sentence in sentences:
    print(f"\nSentence {counter}: '{sentence}'")
    
    doc = nlp(sentence)
    
    # checking if there are any named entities
    if len(doc.ents) > 0:
        print("Found named entities ")
        for entity in doc.ents:
            entity_type = spacy.explain(entity.label_)
            print(f"  - {entity.text} -> {entity.label_} ({entity_type})")
    else:
        print("No named entities found in this sentence.")
    
    counter += 1

print("                    ")
print("LEMMATIZATION - Finding root words")
print("                    ")

# Lemmatization
counter = 1
for sentence in sentences:
    print(f"\nSentence {counter}: '{sentence}'")
    
    doc = nlp(sentence)
    
    print("Original -> Root word")
    print("____________________________________")
    
    for token in doc:
        # skip punctuation and spaces
        if token.text not in [".", "?", "!"] and not token.is_space:
            print(f"{token.text.ljust(12)} -> {token.lemma_}")
    
    counter += 1

print("                    ")
print("SIMILARITY BETWEEN SENTENCES")
print("                    ")

# Similarity between first and last sentence
print("Comparing Sentence 1 and Sentence 4:")
print(f"Sentence 1: '{sentence1}'")
print(f"Sentence 4: '{sentence4}'")

doc1 = nlp(sentence1)
doc4 = nlp(sentence4)

similarity_score = doc1.similarity(doc4)
print(f"\nSimilarity score: {similarity_score:.2f} (0 = completely different, 1 = very similar)")

print("                    ")
print("TEXT PREPROCESSOR")
print("                    ")

# Custom Preprocessor
def clean_text(text):
    """
    This function cleans text by:
    1. Making everything lowercase
    2. Finding root words
    3. Removing punctuation
    4. Removing common words (stop words)
    """
    doc = nlp(text)
    clean_words = []
    
    for token in doc:
        # Only keep words that are not punctuation, not stop words, and not spaces
        if not token.is_punct and not token.is_stop and not token.is_space:
            # Use the root word (lemma) and make it lowercase
            clean_words.append(token.lemma_.lower())
    
    # Join the clean words back into a sentence
    return " ".join(clean_words)

# Test the cleaner
test_sentence = "The quick brown fox jumps over the lazy dog!"
print("Testing text cleaner:")
print(f"Original:  {test_sentence}")
print(f"Cleaned:   {clean_text(test_sentence)}")

print("\nCleaning all our sentences:")
counter = 1
for sentence in sentences:
    cleaned = clean_text(sentence)
    print(f"Sentence {counter}: {cleaned}")
    counter += 1

print("All done :)")