# Machine Learning – Slip 12

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 12
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement k-nearest Neighbors ML algorithm to build prediction
 model (Use iris Dataset). [15]

 Answer (Python):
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

 How to run / notes: Run: python knn_iris.py.

 Q.2) Fit the simple linear regression and polynomial linear regression models to
 Salary_positions.csv data. Find which one is more accurately fitting to the given data. Also predict
 the salaries of level 11 and level 12 employees. [15]

 Answer (Python):
  import pandas as pd, numpy as np
  import matplotlib.pyplot as plt
  from sklearn.linear_model import LinearRegression
  from sklearn.preprocessing import PolynomialFeatures
  from sklearn.metrics import r2_score, mean_squared_error

  # df = pd.read_csv('Salary_positions.csv')     # columns: Position, Level, Salary
  df = pd.DataFrame({'Position': ['Business Analyst', 'Junior Consultant', 'Senior Consultant', 'Manager',
                                  'Country Manager', 'Region Manager', 'Partner', 'Senior Partner',
                                  'C-level', 'CEO'],
                     'Level': range(1, 11),
                     'Salary': [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]})
  X = df[['Level']]; y = df['Salary']

  lin = LinearRegression().fit(X, y)                            # simple linear regression
  poly = PolynomialFeatures(degree=4)
  pr = LinearRegression().fit(poly.fit_transform(X), y)         # polynomial regression (degree 4)

  print('Linear     : R2 = %.4f, MSE = %.0f' % (r2_score(y, lin.predict(X)), mean_squared_error(y,
      lin.predict(X))))
  p = pr.predict(poly.transform(X))
  print('Polynomial : R2 = %.4f, MSE = %.0f' % (r2_score(y, p), mean_squared_error(y, p)))
  print('-> Polynomial regression fits the data better (higher R2, lower MSE).')

  lv = pd.DataFrame({'Level': [11, 12]})
  print('Linear predictions    for level 11, 12:', lin.predict(lv).round(0))
  print('Polynomial predictions for level 11, 12:', pr.predict(poly.transform(lv)).round(0))

  xs = pd.DataFrame({'Level': np.linspace(1, 10, 100)})
  plt.scatter(X, y, color='blue', label='Data')
  plt.plot(xs, lin.predict(xs), color='green', label='Linear')
  plt.plot(xs, pr.predict(poly.transform(xs)), color='red', label='Polynomial (deg 4)')
  plt.xlabel('Level'); plt.ylabel('Salary'); plt.legend(); plt.show()

 How to run / notes: Compare the R2 scores: the polynomial model is clearly the better fit. Uncomment read_csv to use the
 exam file.




<PARSED TEXT FOR PAGE: 25 / 59>
 Q.3) Viva [5]
 Q. How does K-Nearest Neighbors work?
    A. It finds the K closest training points to a new point (usually by Euclidean distance) and takes a majority vote of their
    classes.
 Q. How do you choose K?
    A. Try several values and pick the one with the best validation accuracy. An odd K avoids ties; a small K overfits and
    a large K underfits.
 Q. Why is scaling important for KNN?
    A. KNN is distance-based, so unscaled large-valued features dominate the distance.
 Q. Is KNN a lazy learner?
    A. Yes. It does no training and stores the data, doing the work at prediction time.
 Q. What is polynomial regression?
    A. Linear regression on polynomial features (x, x^2, x^3, ...), so it can fit curved relationships. It is still linear in the
    coefficients.
 Q. What does PolynomialFeatures do?
    A. It creates the powers (and interaction terms) of the input features.
 Q. How to choose the degree?
    A. Compare R2 / error on test data or by cross-validation. A degree that is too high overfits, too low underfits.
 Q. Why is polynomial better for the salary data?
    A. Salary grows non-linearly with level, so a straight line fits poorly (low R2) while the curve fits closely.





<PARSED TEXT FOR PAGE: 26 / 59>
```
