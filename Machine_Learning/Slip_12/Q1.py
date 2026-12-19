# Machine Learning Practical – Slip 12 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

iris = load_iris()
X, y = iris.data, iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

sc = StandardScaler().fit(X_train)                 # feature scaling is important for KNN
X_train, X_test = sc.transform(X_train), sc.transform(X_test)

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
pred = knn.predict(X_test)

print('Accuracy:', accuracy_score(y_test, pred))
print('Confusion matrix:\n', confusion_matrix(y_test, pred))
print(classification_report(y_test, pred, target_names=iris.target_names))

new = sc.transform([[5.1, 3.5, 1.4, 0.2]])         # new flower
print('Predicted species:', iris.target_names[knn.predict(new)[0]])
