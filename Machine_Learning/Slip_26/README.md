# Machine Learning – Slip 26

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 26
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Create KNN model on Indian diabetes patients database and predict whether a new patient is
 diabetic (1) or not (0). Find optimal value of K. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.model_selection import train_test_split
  from sklearn.preprocessing import StandardScaler
  from sklearn.neighbors import KNeighborsClassifier
  from sklearn.metrics import accuracy_score

  df = pd.read_csv('diabetes.csv')                 # Pima Indians Diabetes, target = Outcome
  X, y = df.drop('Outcome', axis=1), df['Outcome']
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1, stratify=y)

  sc = StandardScaler().fit(X_train)
  X_train_s, X_test_s = sc.transform(X_train), sc.transform(X_test)

  # find the optimal K
  scores = []
  for k in range(1, 26):
      knn = KNeighborsClassifier(n_neighbors=k).fit(X_train_s, y_train)
      scores.append(accuracy_score(y_test, knn.predict(X_test_s)))
  best_k = scores.index(max(scores)) + 1
  print('Optimal K =', best_k, '| accuracy =', max(scores))

  plt.plot(range(1, 26), scores, marker='o'); plt.xlabel('K'); plt.ylabel('Accuracy'); plt.show()

  # predict for a new patient (Pregnancies, Glucose, BP, SkinThickness, Insulin, BMI, DPF, Age)
  knn = KNeighborsClassifier(n_neighbors=best_k).fit(X_train_s, y_train)
  new = pd.DataFrame([[2, 140, 80, 30, 120, 33.0, 0.5, 40]], columns=X.columns)
  print('Diabetic (1) or not (0):', knn.predict(sc.transform(new))[0])

 How to run / notes: Put diabetes.csv in the same folder. The optimal K is the one with the highest test accuracy (or the lowest
 error rate).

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



<PARSED TEXT FOR PAGE: 53 / 59>
 Q.3) Viva [5]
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





<PARSED TEXT FOR PAGE: 54 / 59>
```
