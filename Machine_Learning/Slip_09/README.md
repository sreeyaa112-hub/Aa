# Machine Learning – Slip 09

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 9
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Implement Ridge Regression and Lasso regression model using boston_houses.csv and take
 only RM and Price of the houses. Divide the data as training and testing data. Fit line using Ridge
 regression and find the price of a house if it contains 5 rooms and compare results. [15]

 Answer (Python):
  import pandas as pd
  from sklearn.linear_model import Ridge, Lasso, LinearRegression
  from sklearn.model_selection import train_test_split
  from sklearn.metrics import mean_squared_error, r2_score

  df = pd.read_csv('boston_houses.csv')[['RM', 'Price']]       # only RM and Price
  df = df.dropna()
  X, y = df[['RM']], df['Price']
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

  models = {'Linear': LinearRegression(), 'Ridge': Ridge(alpha=1.0), 'Lasso': Lasso(alpha=0.1)}
  house = pd.DataFrame({'RM': [5]})                                # a house with 5 rooms

  for name, m in models.items():
      m.fit(X_train, y_train)
      pred = m.predict(X_test)
      print(f'{name:7s} coef={m.coef_[0]:.3f} intercept={m.intercept_:.3f} '
            f'MSE={mean_squared_error(y_test, pred):.3f} R2={r2_score(y_test, pred):.3f} '
            f'price(5 rooms)={m.predict(house)[0]:.3f}')

 How to run / notes: Ridge uses the L2 penalty (shrinks coefficients); Lasso uses L1 (can set coefficients to exactly 0). With a
 single feature the results are very close, so compare MSE and R2.

 Q.2) Write a python program to implement Linear SVM using UniversalBank.csv. [15]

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
 Q. What is regularisation?
    A. Adding a penalty on the size of the coefficients to the loss function to reduce overfitting.
 Q. Ridge vs Lasso?
    A. Ridge adds an L2 penalty (the squares of coefficients) and shrinks them towards 0. Lasso adds an L1 penalty
    (absolute values) and can set some coefficients exactly to 0, giving feature selection.
 Q. What does alpha control?
    A. The strength of the penalty. Alpha = 0 is ordinary linear regression; a larger alpha means more shrinkage.




<PARSED TEXT FOR PAGE: 19 / 59>
 Q. What is SVM?
    A. A classifier that finds the hyperplane that separates the classes with the maximum margin.
 Q. What are support vectors?
    A. The training points closest to the decision boundary; they alone define the hyperplane.
 Q. Which SVM kernels do you know?
    A. Linear, polynomial, RBF (Gaussian) and sigmoid. Kernels let SVM handle non-linearly separable data.
 Q. What is the parameter C?
    A. It controls the trade-off between a wide margin and misclassification. A large C allows few errors (risk of
    overfitting).





<PARSED TEXT FOR PAGE: 20 / 59>
```
