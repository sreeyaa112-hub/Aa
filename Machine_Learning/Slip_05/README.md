# Machine Learning – Slip 05

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 5
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement Multiple Linear Regression for Fuel Consumption dataset.
 [15]

 Answer (Python):
  import pandas as pd, numpy as np
  from sklearn.linear_model import LinearRegression
  from sklearn.model_selection import train_test_split
  from sklearn.metrics import mean_squared_error, r2_score

  try:
      df = pd.read_csv('FuelConsumptionCo2.csv')
  except FileNotFoundError:                          # sample data so the program still runs
      rng = np.random.default_rng(1); n = 200
      df = pd.DataFrame({'ENGINESIZE': rng.uniform(1, 6, n).round(1),
                         'CYLINDERS': rng.choice([4, 6, 8], n),
                         'FUELCONSUMPTION_COMB': rng.uniform(5, 20, n).round(1)})
      df['CO2EMISSIONS'] = (20*df['ENGINESIZE'] + 7*df['CYLINDERS']
                            + 8*df['FUELCONSUMPTION_COMB'] + rng.normal(0, 10, n))

  X = df[['ENGINESIZE', 'CYLINDERS', 'FUELCONSUMPTION_COMB']]
  y = df['CO2EMISSIONS']
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

  model = LinearRegression().fit(X_train, y_train)
  pred = model.predict(X_test)
  print('Coefficients:', model.coef_, '| Intercept:', model.intercept_)
  print('MSE:', mean_squared_error(y_test, pred), '| R2:', r2_score(y_test, pred))
  print('Predicted CO2:', model.predict(pd.DataFrame({'ENGINESIZE': [3.0], 'CYLINDERS': [6],
                                                      'FUELCONSUMPTION_COMB': [10.5]}))[0])

 How to run / notes: The standard file is FuelConsumptionCo2.csv (columns ENGINESIZE, CYLINDERS,
 FUELCONSUMPTION_COMB, CO2EMISSIONS). Other file names or columns need the code adjusted.

 Q.2) Write a python program to implement k-nearest Neighbors ML algorithm to build prediction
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

 Q.3) Viva [5]
 Q. What is linear regression?
    A. A supervised model that fits a straight line y = mx + c (or y = b0 + b1x1 + ... + bnxn for multiple regression) to
    predict a continuous value.
 Q. Simple vs multiple linear regression?
    A. Simple uses one independent variable. Multiple uses two or more.



<PARSED TEXT FOR PAGE: 11 / 59>
 Q. What are R2 and MSE?
    A. R2 is the share of variance explained by the model (closer to 1 is better). MSE is the mean of squared errors
    (lower is better).
 Q. Why split data into train and test?
    A. The model is trained on one part and evaluated on unseen data to check generalisation and detect overfitting.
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





<PARSED TEXT FOR PAGE: 12 / 59>
```
