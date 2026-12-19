# Machine Learning Practical – Slip 09 – Q2
# Run in VS Code terminal: python Q2.py

import pandas as pd
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

df = pd.read_csv('UniversalBank.csv')
df = df.drop(columns=['ID', 'ZIP Code'], errors='ignore')            # not useful as features
df = df.dropna()

X = df.drop('Personal Loan', axis=1)
y = df['Personal Loan']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

sc = StandardScaler().fit(X_train)
X_train, X_test = sc.transform(X_train), sc.transform(X_test)

svm = SVC(kernel='linear', C=1.0)
svm.fit(X_train, y_train)
pred = svm.predict(X_test)

print('Accuracy:', accuracy_score(y_test, pred))
print('Confusion matrix:\n', confusion_matrix(y_test, pred))
print(classification_report(y_test, pred))
