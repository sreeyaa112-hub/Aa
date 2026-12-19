# Machine Learning – Slip 22

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 22
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement simple Linear Regression for predicting house price. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.linear_model import LinearRegression
  from sklearn.model_selection import train_test_split
  from sklearn.metrics import mean_squared_error, r2_score

  # df = pd.read_csv('house_price.csv')          # use this if a CSV file is given
  df = pd.DataFrame({'area': [650, 800, 950, 1100, 1200, 1500, 1800, 2000, 2200, 2500],
                     'price': [30, 38, 45, 50, 56, 70, 85, 95, 103, 120]})   # price in lakhs

  X = df[['area']]; y = df['price']
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

  model = LinearRegression().fit(X_train, y_train)           # price = m * area + c
  pred = model.predict(X_test)

  print('Slope (m):', model.coef_[0], '| Intercept (c):', model.intercept_)
  print('MSE:', mean_squared_error(y_test, pred), '| R2:', r2_score(y_test, pred))
  print('Predicted price for 1750 sq.ft:', model.predict(pd.DataFrame({'area': [1750]}))[0])

  plt.scatter(X, y, color='blue', label='Data')
  plt.plot(X, model.predict(X), color='red', label='Regression line')
  plt.xlabel('Area (sq.ft)'); plt.ylabel('Price'); plt.legend(); plt.show()

 How to run / notes: Run: python slr_house.py. Replace the sample DataFrame with read_csv if a file is given.

 Q.2) Use Apriori algorithm on groceries dataset to find which items are brought together. Use
 minimum support = 0.25. [15]

 Answer (Python):
  import csv
  import pandas as pd
  from mlxtend.preprocessing import TransactionEncoder
  from mlxtend.frequent_patterns import apriori, association_rules

  try:                                    # groceries.csv: one transaction per line
      with open('groceries.csv') as f:
          transactions = [[i.strip() for i in row if i.strip()] for row in csv.reader(f)]
  except FileNotFoundError:               # small sample if the file is not available
      transactions = [['milk','bread','butter'], ['milk','bread'], ['milk','eggs'],
                      ['bread','butter'], ['milk','bread','eggs'], ['bread','eggs']]

  # one-hot encode the transactions
  te = TransactionEncoder()
  df = pd.DataFrame(te.fit(transactions).transform(transactions), columns=te.columns_)

  # frequent itemsets with minimum support = 0.25
  freq = apriori(df, min_support=0.25, use_colnames=True)
  print('Frequent itemsets:\n', freq)

  # items bought together = itemsets with 2 or more items
  freq['length'] = freq['itemsets'].apply(len)
  print('Bought together:\n', freq[freq['length'] >= 2])

  # association rules
  try:
       rules = association_rules(freq, metric='confidence', min_threshold=0.5)
  except TypeError:                        # newer mlxtend versions need num_itemsets
       rules = association_rules(freq, num_itemsets=len(df), metric='confidence', min_threshold=0.5)
  print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])

 How to run / notes: pip install mlxtend pandas. Put groceries.csv in the same folder; run: python apriori_demo.py. On the real
 groceries data only a few itemsets reach support 0.25 (whole milk, other vegetables, rolls/buns).

 Q.3) Viva [5]
 Q. What is linear regression?
    A. A supervised model that fits a straight line y = mx + c (or y = b0 + b1x1 + ... + bnxn for multiple regression) to
    predict a continuous value.



<PARSED TEXT FOR PAGE: 45 / 59>
 Q. Simple vs multiple linear regression?
    A. Simple uses one independent variable. Multiple uses two or more.
 Q. What are R2 and MSE?
    A. R2 is the share of variance explained by the model (closer to 1 is better). MSE is the mean of squared errors
    (lower is better).
 Q. Why split data into train and test?
    A. The model is trained on one part and evaluated on unseen data to check generalisation and detect overfitting.
 Q. What is the Apriori algorithm?
    A. An algorithm for frequent itemset mining and association rules. It uses the property that every subset of a frequent
    itemset must also be frequent.
 Q. Define support, confidence and lift.
    A. Support = fraction of transactions containing the itemset. Confidence = P(B | A), i.e. support(A,B) / support(A). Lift
    = confidence / support(B); a lift above 1 means a positive association.
 Q. What does minimum support = 0.25 mean?
    A. Only itemsets present in at least 25% of all transactions are kept as frequent.
 Q. What is the Apriori property?
    A. If an itemset is infrequent, all its supersets are also infrequent, so they can be pruned.





<PARSED TEXT FOR PAGE: 46 / 59>
```
