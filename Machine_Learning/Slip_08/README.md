# Machine Learning – Slip 08

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 8
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to categorize the given news text into one of the available 20 categories
 of news groups, using multinomial Naive Bayes machine learning model. [15]

 Answer (Python):
  from sklearn.datasets import fetch_20newsgroups
  from sklearn.feature_extraction.text import TfidfVectorizer
  from sklearn.naive_bayes import MultinomialNB
  from sklearn.pipeline import make_pipeline
  from sklearn.metrics import accuracy_score, classification_report

  train = fetch_20newsgroups(subset='train')            # downloads the dataset the first time
  test = fetch_20newsgroups(subset='test')
  print('Categories:', len(train.target_names), train.target_names)

  model = make_pipeline(TfidfVectorizer(), MultinomialNB())
  model.fit(train.data, train.target)
  pred = model.predict(test.data)

  print('Accuracy:', accuracy_score(test.target, pred))
  print(classification_report(test.target, pred, target_names=test.target_names))

  def predict_category(text):
      return train.target_names[model.predict([text])[0]]

  print(predict_category('The NASA shuttle launch was successful'))
  print(predict_category('The team won the hockey game last night'))

 How to run / notes: Needs internet on the first run (fetch_20newsgroups downloads about 14 MB, then caches it).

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
 Q. What is Naive Bayes?
    A. A probabilistic classifier based on Bayes theorem with the "naive" assumption that features are independent given
    the class.



<PARSED TEXT FOR PAGE: 17 / 59>
 Q. State Bayes theorem.
    A. P(A|B) = P(B|A) * P(A) / P(B).
 Q. Types of Naive Bayes?
    A. Gaussian (continuous features), Multinomial (counts, e.g. text), Bernoulli (binary features), Categorical.
 Q. Why TF-IDF / CountVectorizer for text?
    A. They convert text into numeric vectors of word counts or weights, which MultinomialNB needs.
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





<PARSED TEXT FOR PAGE: 18 / 59>
```
