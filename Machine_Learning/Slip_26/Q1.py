# Machine Learning Practical – Slip 26 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv('diabetes.csv')                 # Pima Indians Diabetes, target = Outcome
X, y = df.drop('Outcome', axis=1), df['Outcome']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1, stratify=y)

sc = StandardScaler().fit(X_train)
X_train_s, X_test_s = sc.transform(X_train), sc.transform(X_test)

# find the optimal K
scores = []
for k in range(1, 26):
    knn = KNeighborsClassifier(n_neighbors=k).fit(X_train_s, y_train)
    scores.append(accuracy_score(y_test, knn.predict(X_test_s)))
best_k = scores.index(max(scores)) + 1
print('Optimal K =', best_k, '| accuracy =', max(scores))

plt.plot(range(1, 26), scores, marker='o'); plt.xlabel('K'); plt.ylabel('Accuracy'); plt.show()

# predict for a new patient (Pregnancies, Glucose, BP, SkinThickness, Insulin, BMI, DPF, Age)
knn = KNeighborsClassifier(n_neighbors=best_k).fit(X_train_s, y_train)
new = pd.DataFrame([[2, 140, 80, 30, 120, 33.0, 0.5, 40]], columns=X.columns)
print('Diabetic (1) or not (0):', knn.predict(sc.transform(new))[0])
