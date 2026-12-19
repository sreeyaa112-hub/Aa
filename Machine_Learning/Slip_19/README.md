# Machine Learning – Slip 19

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 19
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

 Q.2) Write a python program to implement Naive Bayes on weather forecast dataset. [15]

 Answer (Python):
  import pandas as pd
  from sklearn.naive_bayes import CategoricalNB
  from sklearn.preprocessing import LabelEncoder
  from sklearn.model_selection import train_test_split
  from sklearn.metrics import accuracy_score

  data = {'Outlook': ['Sunny','Sunny','Overcast','Rainy','Rainy','Rainy','Overcast','Sunny','Sunny','Rainy','Sunny
      ','Overcast','Overcast','Rainy'],
          'Temp':
              ['Hot','Hot','Hot','Mild','Cool','Cool','Cool','Mild','Cool','Mild','Mild','Mild','Hot','Mild'],
          'Humidity':['High','High','High','High','Normal','Normal','Normal','High','Normal','Normal','Normal','Hi
              gh','Normal','High'],
          'Windy':
              ['False','True','False','False','False','True','True','False','False','False','True','True','False',
              'True'],
          'Play':    ['No','No','Yes','Yes','Yes','No','Yes','No','Yes','Yes','Yes','Yes','Yes','No']}
  df = pd.DataFrame(data)                      # or: pd.read_csv('weather.csv')

  enc = {c: LabelEncoder().fit(df[c]) for c in df.columns}           # text -> numbers
  d = df.apply(lambda col: enc[col.name].transform(col))
  X, y = d.drop('Play', axis=1), d['Play']

  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=1)
  model = CategoricalNB().fit(X_train, y_train)
  print('Accuracy:', accuracy_score(y_test, model.predict(X_test)))

  # predict: Sunny, Cool, High humidity, windy
  sample = pd.DataFrame([[enc['Outlook'].transform(['Sunny'])[0], enc['Temp'].transform(['Cool'])[0],
                          enc['Humidity'].transform(['High'])[0], enc['Windy'].transform(['True'])[0]]],



<PARSED TEXT FOR PAGE: 39 / 59>
                        columns=X.columns)
  print('Play?', enc['Play'].inverse_transform(model.predict(sample))[0])

 How to run / notes: Run: python nb_weather.py. The classic 14-row weather data is built in; use read_csv if a file is given.

 Q.3) Viva [5]
 Q. What is polynomial regression?
    A. Linear regression on polynomial features (x, x^2, x^3, ...), so it can fit curved relationships. It is still linear in the
    coefficients.
 Q. What does PolynomialFeatures do?
    A. It creates the powers (and interaction terms) of the input features.
 Q. How to choose the degree?
    A. Compare R2 / error on test data or by cross-validation. A degree that is too high overfits, too low underfits.
 Q. Why is polynomial better for the salary data?
    A. Salary grows non-linearly with level, so a straight line fits poorly (low R2) while the curve fits closely.
 Q. What is Naive Bayes?
    A. A probabilistic classifier based on Bayes theorem with the "naive" assumption that features are independent given
    the class.
 Q. State Bayes theorem.
    A. P(A|B) = P(B|A) * P(A) / P(B).
 Q. Types of Naive Bayes?
    A. Gaussian (continuous features), Multinomial (counts, e.g. text), Bernoulli (binary features), Categorical.
 Q. Why TF-IDF / CountVectorizer for text?
    A. They convert text into numeric vectors of word counts or weights, which MultinomialNB needs.





<PARSED TEXT FOR PAGE: 40 / 59>
```
