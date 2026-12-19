# Machine Learning – Slip 03

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 3
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement multiple Linear Regression for a house price dataset.
 Divide the dataset into training and testing data. [15]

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

 Q.2) Use dataset crash.csv (accident survivors dataset, USA, data.gov). It contains passengers age
 and speed of vehicle (mph) at the time of impact and fate of passengers (1 survived, 0 not survived).
 Use logistic regression to decide if age and speed can predict the survivability of the passengers.
 [15]

 Answer (Python):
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

 How to run / notes: Put crash.csv in the same folder. If the target column is named differently (e.g. Survived), change the
 name in the code.

 Q.3) Viva [5]





<PARSED TEXT FOR PAGE: 7 / 59>
 Q. What is linear regression?
    A. A supervised model that fits a straight line y = mx + c (or y = b0 + b1x1 + ... + bnxn for multiple regression) to
    predict a continuous value.
 Q. Simple vs multiple linear regression?
    A. Simple uses one independent variable. Multiple uses two or more.
 Q. What are R2 and MSE?
    A. R2 is the share of variance explained by the model (closer to 1 is better). MSE is the mean of squared errors
    (lower is better).
 Q. Why split data into train and test?
    A. The model is trained on one part and evaluated on unseen data to check generalisation and detect overfitting.
 Q. What is logistic regression?
    A. A classification algorithm that uses the sigmoid function to output the probability of a class (for binary problems).
 Q. Why not use linear regression for classification?
    A. Its output is unbounded and not a probability. Logistic regression bounds it between 0 and 1.
 Q. What does the confusion matrix show?
    A. Counts of true positives, true negatives, false positives and false negatives, from which accuracy, precision and
    recall are computed.





<PARSED TEXT FOR PAGE: 8 / 59>
```
