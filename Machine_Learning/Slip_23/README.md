# Machine Learning – Slip 23

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 23
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Fit the simple linear regression and polynomial linear regression models to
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

 Q.2) Write a python program to find all null values from a dataset and remove them. [15]

 Answer (Python):
  import pandas as pd, numpy as np

  # create our own dataset with some missing values
  data = {'Name':   ['Amit', 'Neha', 'Rohan', 'Sara', 'Kiran', 'Pooja'],
          'Age':    [25, np.nan, 30, 28, np.nan, 35],
          'City':   ['Pune', 'Mumbai', None, 'Nashik', 'Pune', 'Nagpur'],
          'Salary': [30000, 42000, 38000, np.nan, 45000, 52000]}
  df = pd.DataFrame(data)
  print('Original data:\n', df)

  # find null values
  print('\nNull values in each column:\n', df.isnull().sum())
  print('Total null values:', df.isnull().sum().sum())
  print('Rows containing nulls:\n', df[df.isnull().any(axis=1)])

  # remove null values
  clean = df.dropna()                       # drop every row that has a null value
  print('\nAfter dropna():\n', clean)
  print('Nulls left:', clean.isnull().sum().sum())

  # (alternative) fill instead of delete
  filled = df.fillna({'Age': df['Age'].mean(), 'Salary': df['Salary'].median(), 'City': 'Unknown'})
  print('\nAfter fillna():\n', filled)

 How to run / notes: Run: python nulls.py. isnull().sum() finds the nulls; dropna() removes them.

 Q.3) Viva [5]



<PARSED TEXT FOR PAGE: 47 / 59>
 Q. What is polynomial regression?
    A. Linear regression on polynomial features (x, x^2, x^3, ...), so it can fit curved relationships. It is still linear in the
    coefficients.
 Q. What does PolynomialFeatures do?
    A. It creates the powers (and interaction terms) of the input features.
 Q. How to choose the degree?
    A. Compare R2 / error on test data or by cross-validation. A degree that is too high overfits, too low underfits.
 Q. Why is polynomial better for the salary data?
    A. Salary grows non-linearly with level, so a straight line fits poorly (low R2) while the curve fits closely.
 Q. Why convert categorical values to numbers?
    A. ML algorithms work on numbers. LabelEncoder (0, 1, 2 ...) or one-hot encoding (pd.get_dummies) are used.
 Q. LabelEncoder vs OneHotEncoder?
    A. LabelEncoder gives each category an integer, which implies an order. One-hot creates one binary column per
    category with no implied order.
 Q. How do you find and handle null values?
    A. df.isnull().sum() finds them. dropna() removes rows; fillna() fills with mean, median or a constant.
 Q. What does a scatter plot show?
    A. The relationship between two numeric variables, plotted as points.





<PARSED TEXT FOR PAGE: 48 / 59>
```
