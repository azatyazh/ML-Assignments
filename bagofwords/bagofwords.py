from sklearn.feature_extraction.text import CountVectorizer

#make up a sentences 
corpus = [
    "The thanksgiving was great, I love it!",
    "The thanksgiving was okay, but not great.",
    "I hated thanksgiving, it was terrible.",
]

# initialize the CountVectorizer
vectorizer = CountVectorizer()

# fit and transform the corpus to a document-term matrix
X = vectorizer.fit_transform(corpus)

# convert the document-term matrix into a dense format 
X_dense = X.toarray()

# get the vocabulary (mapping of words to index positions)
vocab = vectorizer.get_feature_names_out()

# print the vocabulary and document-term matrix
print("Vocabulary:", vocab)
print("Document-Term Matrix:\n", X_dense)