# Machine Learning – Slip 01

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 1
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Use Apriori algorithm on groceries dataset to find which items are brought together. Use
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

 Q.2) Write a Python program to prepare Scatter Plot for Iris Dataset. Convert categorical values in
 numeric format for a dataset. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.datasets import load_iris
  from sklearn.preprocessing import LabelEncoder

  iris = load_iris()
  df = pd.DataFrame(iris.data, columns=iris.feature_names)
  df['species'] = [iris.target_names[i] for i in iris.target]          # categorical (text) column

  # convert the categorical column to numeric
  df['species_code'] = LabelEncoder().fit_transform(df['species'])        # setosa=0, versicolor=1, virginica=2
  print(df.head()); print(df['species_code'].value_counts())

  # scatter plot: sepal length vs sepal width, coloured by species
  plt.figure(figsize=(7, 5))
  sc = plt.scatter(df['sepal length (cm)'], df['sepal width (cm)'], c=df['species_code'], cmap='viridis')
  plt.xlabel('Sepal length (cm)'); plt.ylabel('Sepal width (cm)')
  plt.title('Iris scatter plot'); plt.legend(*sc.legend_elements(), title='species code')
  plt.show()

  # petal length vs petal width
  plt.scatter(df['petal length (cm)'], df['petal width (cm)'], c=df['species_code'], cmap='viridis')
  plt.xlabel('Petal length (cm)'); plt.ylabel('Petal width (cm)'); plt.title('Petal scatter'); plt.show()

 How to run / notes: pip install scikit-learn pandas matplotlib; run: python iris_scatter.py. LabelEncoder turns the text labels
 into 0, 1, 2.

 Q.3) Viva [5]




<PARSED TEXT FOR PAGE: 3 / 59>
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
 Q. Why convert categorical values to numbers?
    A. ML algorithms work on numbers. LabelEncoder (0, 1, 2 ...) or one-hot encoding (pd.get_dummies) are used.
 Q. LabelEncoder vs OneHotEncoder?
    A. LabelEncoder gives each category an integer, which implies an order. One-hot creates one binary column per
    category with no implied order.
 Q. How do you find and handle null values?
    A. df.isnull().sum() finds them. dropna() removes rows; fillna() fills with mean, median or a constant.
 Q. What does a scatter plot show?
    A. The relationship between two numeric variables, plotted as points.





<PARSED TEXT FOR PAGE: 4 / 59>
```
