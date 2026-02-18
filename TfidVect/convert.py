
#I work at a bakery so I thought testing what reviews are at a bakery would be fun 

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

reviews = ["loved tasty", "stale hard", "fresh good", "bad awful"]
labels = [1, 0, 1, 0]  # 1=good, 0=bad

# convert words to numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(reviews)

# train
classifier = MultinomialNB() #empty space 
classifier.fit(X, labels) #fill in the data 

# test with new review 

test_reviews = ["loved scone", "stale", "tasty pumpkin crumble"]

for review in test_reviews:
    numbers = vectorizer.transform([review])
    prediction = classifier.predict(numbers)[0]
    
    if prediction == 1:
        print(f"'{review}' -> good")
    else:
        print(f"'{review}' -> bad")