# Machine Learning – Slip 17

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 17
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Implement Ensemble ML algorithm on Pima Indians Diabetes Database with bagging (random
 forest), boosting, voting and stacking methods and display analysis accordingly. Compare result.
 [15]

 Answer (Python):
  import pandas as pd
  from sklearn.model_selection import train_test_split, cross_val_score
  from sklearn.ensemble import (RandomForestClassifier, AdaBoostClassifier, GradientBoostingClassifier,
                                VotingClassifier, StackingClassifier)
  from sklearn.linear_model import LogisticRegression
  from sklearn.tree import DecisionTreeClassifier
  from sklearn.svm import SVC
  from sklearn.pipeline import make_pipeline
  from sklearn.preprocessing import StandardScaler
  from sklearn.metrics import accuracy_score

  df = pd.read_csv('diabetes.csv')                 # Pima Indians Diabetes, target column = Outcome
  X, y = df.drop('Outcome', axis=1), df['Outcome']
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=7, stratify=y)

  base = [('lr', make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))),
          ('dt', DecisionTreeClassifier(max_depth=4, random_state=7)),
          ('svc', make_pipeline(StandardScaler(), SVC(probability=True, random_state=7)))]

  models = {'Bagging (Random Forest)': RandomForestClassifier(n_estimators=100, random_state=7),
            'Boosting (AdaBoost)':     AdaBoostClassifier(n_estimators=100, random_state=7),
            'Boosting (GradientBoost)': GradientBoostingClassifier(random_state=7),
            'Voting (hard)':           VotingClassifier(estimators=base, voting='hard'),
            'Stacking':                StackingClassifier(estimators=base, final_estimator=LogisticRegression())}

  print('%-26s %-10s %-10s' % ('Model', 'CV acc', 'Test acc'))
  for name, m in models.items():
      cv = cross_val_score(m, X_train, y_train, cv=5).mean()
      m.fit(X_train, y_train)
      print('%-26s %-10.4f %-10.4f' % (name, cv, accuracy_score(y_test, m.predict(X_test))))

 How to run / notes: Put the Pima diabetes.csv (with the Outcome column) in the same folder. Compare the table: the best
 CV/test accuracy shows the best ensemble. Typical values are 0.74 to 0.78.

 Q.2) Write a python program to implement Multiple Linear Regression for a house price dataset. [15]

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





<PARSED TEXT FOR PAGE: 35 / 59>
 Q.3) Viva [5]
 Q. What is ensemble learning?
    A. Combining several models to get better predictions than any single model.
 Q. Bagging vs boosting?
    A. Bagging trains models in parallel on bootstrap samples and averages them (Random Forest) to reduce variance.
    Boosting trains models sequentially, each correcting the errors of the previous (AdaBoost, Gradient Boosting) to
    reduce bias.
 Q. Voting vs stacking?
    A. Voting combines predictions by majority (hard) or averaged probabilities (soft). Stacking trains a meta-model on
    the predictions of base models.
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





<PARSED TEXT FOR PAGE: 36 / 59>
```
