# Machine Learning – Slip 28

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 28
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

 Q.2) Classify the iris flowers dataset using SVM and find out the flower type depending on the given
 input data like sepal length, sepal width, petal length and petal width. Find accuracy of all SVM
 kernels. [15]

 Answer (Python):
  import pandas as pd
  from sklearn.datasets import load_iris
  from sklearn.model_selection import train_test_split
  from sklearn.svm import SVC
  from sklearn.metrics import accuracy_score

  iris = load_iris()
  X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2,
                                                      random_state=42, stratify=iris.target)

  # accuracy of all SVM kernels
  for kernel in ['linear', 'poly', 'rbf', 'sigmoid']:
      svm = SVC(kernel=kernel).fit(X_train, y_train)
      print('%-8s accuracy = %.4f' % (kernel, accuracy_score(y_test, svm.predict(X_test))))

  # predict the flower type for given sepal length, sepal width, petal length, petal width
  svm = SVC(kernel='rbf').fit(X_train, y_train)
  sample = pd.DataFrame([[5.1, 3.5, 1.4, 0.2]], columns=iris.feature_names)
  print('Flower type:', iris.target_names[svm.predict(sample)[0]])

 How to run / notes: Run: python svm_iris.py. Linear and RBF usually give the best accuracy on iris; sigmoid is usually the
 worst.

 Q.3) Viva [5]
 Q. What is Naive Bayes?
    A. A probabilistic classifier based on Bayes theorem with the "naive" assumption that features are independent given
    the class.
 Q. State Bayes theorem.
    A. P(A|B) = P(B|A) * P(A) / P(B).
 Q. Types of Naive Bayes?
    A. Gaussian (continuous features), Multinomial (counts, e.g. text), Bernoulli (binary features), Categorical.
 Q. Why TF-IDF / CountVectorizer for text?
    A. They convert text into numeric vectors of word counts or weights, which MultinomialNB needs.



<PARSED TEXT FOR PAGE: 57 / 59>
 Q. What is SVM?
    A. A classifier that finds the hyperplane that separates the classes with the maximum margin.
 Q. What are support vectors?
    A. The training points closest to the decision boundary; they alone define the hyperplane.
 Q. Which SVM kernels do you know?
    A. Linear, polynomial, RBF (Gaussian) and sigmoid. Kernels let SVM handle non-linearly separable data.
 Q. What is the parameter C?
    A. It controls the trade-off between a wide margin and misclassification. A large C allows few errors (risk of
    overfitting).





<PARSED TEXT FOR PAGE: 58 / 59>
```
