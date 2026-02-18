
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer

corpus = [
    "The thanksgiving was great, I love it!",
    "The thanksgiving was okay, but not great.",
    "I hated thanksgiving, it was terrible.",
]

print("bag of words")
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(corpus)
X_dense = X.toarray()
vocab = vectorizer.get_feature_names_out()
print("Vocabulary:", vocab)
print("Document-Term Matrix:\n", X_dense)

print("tf idf")
tfidf_vectorizer = TfidfVectorizer()
X_tfidf = tfidf_vectorizer.fit_transform(corpus)
X_tfidf_dense = X_tfidf.toarray()
vocab_tfidf = tfidf_vectorizer.get_feature_names_out()
print("Vocabulary:", vocab_tfidf)
print("TF-IDF Matrix:\n", X_tfidf_dense)
