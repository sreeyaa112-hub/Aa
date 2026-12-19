# Machine Learning – Slip 11

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 11
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement Polynomial Regression for Boston Housing Dataset. [15]

 Answer (Python):
  import pandas as pd, numpy as np
  import matplotlib.pyplot as plt
  from sklearn.preprocessing import PolynomialFeatures
  from sklearn.linear_model import LinearRegression
  from sklearn.model_selection import train_test_split
  from sklearn.metrics import mean_squared_error, r2_score

  df = pd.read_csv('boston_houses.csv')        # columns include RM (rooms) and Price
  X = df[['RM']]; y = df['Price']
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

  poly = PolynomialFeatures(degree=2)
  X_train_p = poly.fit_transform(X_train)
  X_test_p = poly.transform(X_test)

  model = LinearRegression().fit(X_train_p, y_train)
  pred = model.predict(X_test_p)
  print('MSE:', mean_squared_error(y_test, pred), '| R2:', r2_score(y_test, pred))
  print('Price for 6 rooms:', model.predict(poly.transform(pd.DataFrame({'RM': [6]})))[0])

  xs = pd.DataFrame({'RM': np.linspace(X['RM'].min(), X['RM'].max(), 100)})
  plt.scatter(X, y, color='blue')
  plt.plot(xs, model.predict(poly.transform(xs)), color='red')
  plt.xlabel('RM'); plt.ylabel('Price'); plt.title('Polynomial Regression (degree 2)'); plt.show()

 How to run / notes: Load_boston was removed from scikit-learn, so use the given boston_houses.csv (columns RM, Price).
 The target column may be called MEDV in some copies.

 Q.2) Write a python program to Implement Decision Tree classifier model on Data which is extracted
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

 Q.3) Viva [5]
 Q. What is polynomial regression?
    A. Linear regression on polynomial features (x, x^2, x^3, ...), so it can fit curved relationships. It is still linear in the
    coefficients.




<PARSED TEXT FOR PAGE: 23 / 59>
 Q. What does PolynomialFeatures do?
    A. It creates the powers (and interaction terms) of the input features.
 Q. How to choose the degree?
    A. Compare R2 / error on test data or by cross-validation. A degree that is too high overfits, too low underfits.
 Q. Why is polynomial better for the salary data?
    A. Salary grows non-linearly with level, so a straight line fits poorly (low R2) while the curve fits closely.
 Q. What is a decision tree?
    A. A tree-structured classifier where each internal node tests a feature, each branch is an outcome and each leaf is a
    class label.
 Q. What are entropy, information gain and Gini?
    A. Entropy measures impurity. Information gain = entropy before split minus after. Gini index is another impurity
    measure. The split with the best gain is chosen.
 Q. What is overfitting in trees and how to avoid it?
    A. A very deep tree memorises the training data. Limit max_depth or use pruning, or a random forest.
 Q. Which algorithm uses entropy?
    A. ID3 and C4.5 use information gain (entropy). CART uses the Gini index.





<PARSED TEXT FOR PAGE: 24 / 59>
```
