# Machine Learning Practical – Slip 24 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/00267/data_banknote_authentication.txt'
cols = ['variance', 'skewness', 'curtosis', 'entropy', 'class']
df = pd.read_csv(url, header=None, names=cols)      # or a downloaded copy of the .txt file
print(df.head()); print(df['class'].value_counts())

X, y = df.drop('class', axis=1), df['class']       # class: 0 = genuine, 1 = forged
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

tree = DecisionTreeClassifier(criterion='gini', max_depth=4, random_state=42)
tree.fit(X_train, y_train)
pred = tree.predict(X_test)

print('Accuracy:', accuracy_score(y_test, pred))
print('Confusion matrix:\n', confusion_matrix(y_test, pred))
print(classification_report(y_test, pred))

plt.figure(figsize=(14, 7))
plot_tree(tree, feature_names=X.columns, class_names=['genuine', 'forged'], filled=True)
plt.show()
