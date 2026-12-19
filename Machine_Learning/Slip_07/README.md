# Machine Learning – Slip 07

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 7
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Fit the simple linear regression model to Salary_positions.csv data. Predict the salary of level 11
 and level 12 employees. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.linear_model import LinearRegression

  # df = pd.read_csv('Salary_positions.csv')   # columns: Position, Level, Salary
  df = pd.DataFrame({'Position': ['Business Analyst', 'Junior Consultant', 'Senior Consultant', 'Manager',
                                  'Country Manager', 'Region Manager', 'Partner', 'Senior Partner',
                                  'C-level', 'CEO'],
                     'Level': range(1, 11),
                     'Salary': [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]})

  X = df[['Level']]; y = df['Salary']
  model = LinearRegression().fit(X, y)

  levels = pd.DataFrame({'Level': [11, 12]})
  print('Predicted salaries:', dict(zip([11, 12], model.predict(levels).round(0))))
  print('R2 score:', model.score(X, y))

  plt.scatter(X, y, color='blue'); plt.plot(X, model.predict(X), color='red')
  plt.xlabel('Level'); plt.ylabel('Salary'); plt.title('Simple Linear Regression'); plt.show()

 How to run / notes: Uses the standard Salary_positions data (10 levels). Uncomment read_csv to use the file given in the
 exam.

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
                        columns=X.columns)
  print('Play?', enc['Play'].inverse_transform(model.predict(sample))[0])

 How to run / notes: Run: python nb_weather.py. The classic 14-row weather data is built in; use read_csv if a file is given.

 Q.3) Viva [5]
 Q. What is linear regression?
    A. A supervised model that fits a straight line y = mx + c (or y = b0 + b1x1 + ... + bnxn for multiple regression) to
    predict a continuous value.





<PARSED TEXT FOR PAGE: 15 / 59>
 Q. Simple vs multiple linear regression?
    A. Simple uses one independent variable. Multiple uses two or more.
 Q. What are R2 and MSE?
    A. R2 is the share of variance explained by the model (closer to 1 is better). MSE is the mean of squared errors
    (lower is better).
 Q. Why split data into train and test?
    A. The model is trained on one part and evaluated on unseen data to check generalisation and detect overfitting.
 Q. What is Naive Bayes?
    A. A probabilistic classifier based on Bayes theorem with the "naive" assumption that features are independent given
    the class.
 Q. State Bayes theorem.
    A. P(A|B) = P(B|A) * P(A) / P(B).
 Q. Types of Naive Bayes?
    A. Gaussian (continuous features), Multinomial (counts, e.g. text), Bernoulli (binary features), Categorical.
 Q. Why TF-IDF / CountVectorizer for text?
    A. They convert text into numeric vectors of word counts or weights, which MultinomialNB needs.





<PARSED TEXT FOR PAGE: 16 / 59>
```
