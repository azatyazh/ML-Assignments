from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score


# loading data
iris = load_iris()
X, y = iris.data, iris.target

# split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# logistic Regression 
model1 = LogisticRegression(max_iter=200)
model1.fit(X_train, y_train)
y_pred1 = model1.predict(X_test)
accuracy1 = accuracy_score(y_test, y_pred1)
print(f"Logistic Regression Accuracy: {accuracy1}")

#SVM
#creating a svm model 
model2 = SVC()
model2.fit(X_train, y_train) #training the svm model 

#prediction
y_pred2 = model2.predict(X_test)
#accuracy 
accuracy2 = accuracy_score(y_test, y_pred2)

#display 
print(f"SVM Accuracy: {accuracy2}")