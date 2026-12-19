# Machine Learning – Slip 24

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 24
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to Implement Decision Tree classifier model on Data which is extracted
 from images that were taken from genuine and forged banknote-like specimens (UCI banknote
 authentication dataset). [15]

 Answer (Python):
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

 How to run / notes: Needs internet for the UCI URL, or download the file and give its local path. No header row in the file, so
 header=None is used.

 Q.2) Write a python program to implement linear SVM using UniversalBank.csv. [15]

 Answer (Python):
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

 How to run / notes: Put UniversalBank.csv in the same folder. Target = Personal Loan (1 = accepted). If the file is large and
 SVC is slow, use LinearSVC instead.

 Q.3) Viva [5]
 Q. What is a decision tree?
    A. A tree-structured classifier where each internal node tests a feature, each branch is an outcome and each leaf is a
    class label.




<PARSED TEXT FOR PAGE: 49 / 59>
 Q. What are entropy, information gain and Gini?
    A. Entropy measures impurity. Information gain = entropy before split minus after. Gini index is another impurity
    measure. The split with the best gain is chosen.
 Q. What is overfitting in trees and how to avoid it?
    A. A very deep tree memorises the training data. Limit max_depth or use pruning, or a random forest.
 Q. Which algorithm uses entropy?
    A. ID3 and C4.5 use information gain (entropy). CART uses the Gini index.
 Q. What is SVM?
    A. A classifier that finds the hyperplane that separates the classes with the maximum margin.
 Q. What are support vectors?
    A. The training points closest to the decision boundary; they alone define the hyperplane.
 Q. Which SVM kernels do you know?
    A. Linear, polynomial, RBF (Gaussian) and sigmoid. Kernels let SVM handle non-linearly separable data.
 Q. What is the parameter C?
    A. It controls the trade-off between a wide margin and misclassification. A large C allows few errors (risk of
    overfitting).





<PARSED TEXT FOR PAGE: 50 / 59>
```
