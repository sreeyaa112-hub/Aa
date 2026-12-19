# Machine Learning Practical – Slip 03 – Q2
# Run in VS Code terminal: python Q2.py

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

df = pd.read_csv('crash.csv')                       # columns: Age, Speed, Status (1 = survived, 0 = not)
print(df.head()); print(df.isnull().sum())

X = df[['Age', 'Speed']]
y = df['Status']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)

model = LogisticRegression().fit(X_train, y_train)
pred = model.predict(X_test)

print('Accuracy:', accuracy_score(y_test, pred))
print('Confusion matrix:\n', confusion_matrix(y_test, pred))
print(classification_report(y_test, pred))

# can age and speed predict survival? predict for a new passenger
new = pd.DataFrame({'Age': [30], 'Speed': [60]})
print('Survives?', 'Yes' if model.predict(new)[0] == 1 else 'No',
      '| probability =', model.predict_proba(new)[0][1].round(3))
