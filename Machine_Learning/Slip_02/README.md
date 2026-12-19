# Machine Learning – Slip 02

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 2
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement simple Linear Regression for predicting house price. First
 find all null values in a given dataset and remove them. [15]

 Answer (Python):
  import pandas as pd, numpy as np
  import matplotlib.pyplot as plt
  from sklearn.linear_model import LinearRegression
  from sklearn.model_selection import train_test_split
  from sklearn.metrics import mean_squared_error, r2_score

  # df = pd.read_csv('house_price.csv')       # use this line if a CSV file is given
  df = pd.DataFrame({'area': [650, 800, 950, np.nan, 1200, 1500, 1800, 2000, 2200, 2500],
                     'price': [30, 38, 45, 52, np.nan, 70, 85, 95, 103, 120]})   # price in lakhs

  print('Null values per column:\n', df.isnull().sum())
  df = df.dropna()                            # remove rows that have null values
  print('After removing nulls:', df.shape, '| nulls left =', df.isnull().sum().sum())

  X = df[['area']]; y = df['price']
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

  model = LinearRegression().fit(X_train, y_train)
  pred = model.predict(X_test)
  print('Slope:', model.coef_[0], ' Intercept:', model.intercept_)
  print('MSE:', mean_squared_error(y_test, pred), ' R2:', r2_score(y_test, pred))
  print('Price for 1750 sq.ft:', model.predict(pd.DataFrame({'area': [1750]}))[0])

  plt.scatter(X, y, color='blue'); plt.plot(X, model.predict(X), color='red')
  plt.xlabel('Area'); plt.ylabel('Price'); plt.title('Simple Linear Regression'); plt.show()

 How to run / notes: Run: python slr_house.py. The sample data is built in; to use your own file, uncomment the read_csv line
 and use its column names.

 Q.2) The data set refers to clients of a wholesale distributor. It includes the annual spending in
 monetary units on diverse product categories. Using the Wholesale customer dataset compute
 agglomerative clustering to find out annual spending clients in the same region. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.preprocessing import StandardScaler
  from sklearn.cluster import AgglomerativeClustering
  import scipy.cluster.hierarchy as sch

  url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/00292/Wholesale%20customers%20data.csv'
  df = pd.read_csv(url)            # or: pd.read_csv('Wholesale customers data.csv')
  print(df.head())

  spend = ['Fresh', 'Milk', 'Grocery', 'Frozen', 'Detergents_Paper', 'Delicassen']
  X = StandardScaler().fit_transform(df[spend])          # scale annual spending columns

  # dendrogram to choose number of clusters
  sch.dendrogram(sch.linkage(X, method='ward')); plt.title('Dendrogram'); plt.show()

  model = AgglomerativeClustering(n_clusters=3, linkage='ward')
  df['Cluster'] = model.fit_predict(X)

  # clients of the same region grouped by cluster
  print(pd.crosstab(df['Region'], df['Cluster']))
  print(df.groupby(['Region', 'Cluster'])[spend].mean().round(0))

 How to run / notes: Needs internet for the UCI URL, or download the CSV and use the local path. Region: 1 = Lisbon, 2 =
 Oporto, 3 = Other. The UCI column is spelled Delicassen (some copies use Delicatessen).

 Q.3) Viva [5]
 Q. What is linear regression?
    A. A supervised model that fits a straight line y = mx + c (or y = b0 + b1x1 + ... + bnxn for multiple regression) to
    predict a continuous value.





<PARSED TEXT FOR PAGE: 5 / 59>
 Q. Simple vs multiple linear regression?
    A. Simple uses one independent variable. Multiple uses two or more.
 Q. What are R2 and MSE?
    A. R2 is the share of variance explained by the model (closer to 1 is better). MSE is the mean of squared errors
    (lower is better).
 Q. Why split data into train and test?
    A. The model is trained on one part and evaluated on unseen data to check generalisation and detect overfitting.
 Q. What is clustering?
    A. Unsupervised learning that groups similar data points without using labels.
 Q. How does K-means work?
    A. Pick k centroids, assign every point to the nearest centroid, recompute centroids as cluster means, and repeat
    until they stop changing.
 Q. What are the elbow method and silhouette score?
    A. Elbow: plot WCSS against k and choose the bend. Silhouette: ranges from -1 to 1, and a higher value means
    better separated clusters.
 Q. What is agglomerative clustering? What is a dendrogram?
    A. A bottom-up hierarchical method that starts with each point as a cluster and repeatedly merges the closest pair.
    The dendrogram is the tree diagram of those merges.





<PARSED TEXT FOR PAGE: 6 / 59>
```
