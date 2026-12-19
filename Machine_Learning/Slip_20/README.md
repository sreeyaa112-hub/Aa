# Machine Learning – Slip 20

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 20
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Implement Ridge Regression, Lasso regression model using boston_houses.csv and take only
 RM and Price of the houses. Divide the data as training and testing data. Fit line using Ridge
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

 Q.2) Write a python program to implement Decision Tree whether or not to play Tennis. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.tree import DecisionTreeClassifier, plot_tree
  from sklearn.preprocessing import LabelEncoder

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
  df = pd.DataFrame(data)                          # or: pd.read_csv('playtennis.csv')

  enc = {c: LabelEncoder().fit(df[c]) for c in df.columns}
  d = df.apply(lambda col: enc[col.name].transform(col))
  X, y = d.drop('Play', axis=1), d['Play']

  tree = DecisionTreeClassifier(criterion='entropy', random_state=0).fit(X, y)
  print('Training accuracy:', tree.score(X, y))

  plt.figure(figsize=(12, 7))
  plot_tree(tree, feature_names=X.columns, class_names=enc['Play'].classes_, filled=True)
  plt.show()

  # should we play when Outlook=Sunny, Temp=Cool, Humidity=High, Windy=True?
  sample = pd.DataFrame([[enc['Outlook'].transform(['Sunny'])[0], enc['Temp'].transform(['Cool'])[0],
                          enc['Humidity'].transform(['High'])[0], enc['Windy'].transform(['True'])[0]]],
                        columns=X.columns)
  print('Play tennis?', enc['Play'].inverse_transform(tree.predict(sample))[0])

 How to run / notes: Run: python tennis_tree.py. criterion=entropy gives the ID3-style tree taught in class.

 Q.3) Viva [5]
 Q. What is regularisation?
    A. Adding a penalty on the size of the coefficients to the loss function to reduce overfitting.




<PARSED TEXT FOR PAGE: 41 / 59>
 Q. Ridge vs Lasso?
    A. Ridge adds an L2 penalty (the squares of coefficients) and shrinks them towards 0. Lasso adds an L1 penalty
    (absolute values) and can set some coefficients exactly to 0, giving feature selection.
 Q. What does alpha control?
    A. The strength of the penalty. Alpha = 0 is ordinary linear regression; a larger alpha means more shrinkage.
 Q. What is a decision tree?
    A. A tree-structured classifier where each internal node tests a feature, each branch is an outcome and each leaf is a
    class label.
 Q. What are entropy, information gain and Gini?
    A. Entropy measures impurity. Information gain = entropy before split minus after. Gini index is another impurity
    measure. The split with the best gain is chosen.
 Q. What is overfitting in trees and how to avoid it?
    A. A very deep tree memorises the training data. Limit max_depth or use pruning, or a random forest.
 Q. Which algorithm uses entropy?
    A. ID3 and C4.5 use information gain (entropy). CART uses the Gini index.





<PARSED TEXT FOR PAGE: 42 / 59>
```
