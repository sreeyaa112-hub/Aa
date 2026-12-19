# Machine Learning – Slip 21

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 21
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Create a multiple linear regression model for house price dataset. Divide dataset into train and
 test data while giving it to model and predict prices of house. [15]

 Answer (Python):
  import pandas as pd, numpy as np
  from sklearn.linear_model import LinearRegression
  from sklearn.model_selection import train_test_split
  from sklearn.metrics import mean_squared_error, r2_score

  # df = pd.read_csv('house_price.csv')        # use this if a CSV file is given
  rng = np.random.default_rng(0)
  n = 100
  df = pd.DataFrame({'area': rng.integers(500, 3000, n),
                     'bedrooms': rng.integers(1, 6, n),
                     'age': rng.integers(0, 30, n)})
  df['price'] = 0.05*df['area'] + 4*df['bedrooms'] - 0.5*df['age'] + rng.normal(0, 5, n) + 10

  X = df[['area', 'bedrooms', 'age']]           # independent variables
  y = df['price']                               # dependent variable
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

  model = LinearRegression().fit(X_train, y_train)
  pred = model.predict(X_test)

  print('Coefficients:', dict(zip(X.columns, model.coef_.round(3))))
  print('Intercept   :', round(model.intercept_, 3))
  print('MSE:', mean_squared_error(y_test, pred))
  print('R2 :', r2_score(y_test, pred))
  print('Predicted price of 1500 sq.ft, 3 BHK, 5 yrs old:',
        model.predict(pd.DataFrame({'area': [1500], 'bedrooms': [3], 'age': [5]}))[0])

 How to run / notes: Run: python mlr_house.py. Sample data is generated in code; with your own CSV, replace the
 DataFrame and column names.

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
 Q. What is linear regression?
    A. A supervised model that fits a straight line y = mx + c (or y = b0 + b1x1 + ... + bnxn for multiple regression) to
    predict a continuous value.





<PARSED TEXT FOR PAGE: 43 / 59>
 Q. Simple vs multiple linear regression?
    A. Simple uses one independent variable. Multiple uses two or more.
 Q. What are R2 and MSE?
    A. R2 is the share of variance explained by the model (closer to 1 is better). MSE is the mean of squared errors
    (lower is better).
 Q. Why split data into train and test?
    A. The model is trained on one part and evaluated on unseen data to check generalisation and detect overfitting.
 Q. What is SVM?
    A. A classifier that finds the hyperplane that separates the classes with the maximum margin.
 Q. What are support vectors?
    A. The training points closest to the decision boundary; they alone define the hyperplane.
 Q. Which SVM kernels do you know?
    A. Linear, polynomial, RBF (Gaussian) and sigmoid. Kernels let SVM handle non-linearly separable data.
 Q. What is the parameter C?
    A. It controls the trade-off between a wide margin and misclassification. A large C allows few errors (risk of
    overfitting).





<PARSED TEXT FOR PAGE: 44 / 59>
```
