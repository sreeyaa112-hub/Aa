# Machine Learning – Slip 27

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 27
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





<PARSED TEXT FOR PAGE: 55 / 59>
 How to run / notes: Compare the R2 scores: the polynomial model is clearly the better fit. Uncomment read_csv to use the
 exam file.

 Q.3) Viva [5]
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
 Q. What is polynomial regression?
    A. Linear regression on polynomial features (x, x^2, x^3, ...), so it can fit curved relationships. It is still linear in the
    coefficients.
 Q. What does PolynomialFeatures do?
    A. It creates the powers (and interaction terms) of the input features.
 Q. How to choose the degree?
    A. Compare R2 / error on test data or by cross-validation. A degree that is too high overfits, too low underfits.
 Q. Why is polynomial better for the salary data?
    A. Salary grows non-linearly with level, so a straight line fits poorly (low R2) while the curve fits closely.





<PARSED TEXT FOR PAGE: 56 / 59>
```
