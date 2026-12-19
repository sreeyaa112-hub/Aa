# Machine Learning – Slip 04

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 4
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement k-means algorithm on a mall_customers dataset. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.cluster import KMeans

  df = pd.read_csv('Mall_Customers.csv')
  X = df[['Annual Income (k$)', 'Spending Score (1-100)']].values

  # elbow method to find k
  wcss = []
  for k in range(1, 11):
      wcss.append(KMeans(n_clusters=k, init='k-means++', n_init=10, random_state=0).fit(X).inertia_)
  plt.plot(range(1, 11), wcss, marker='o'); plt.xlabel('k'); plt.ylabel('WCSS')
  plt.title('Elbow method'); plt.show()

  # final model with k = 5
  km = KMeans(n_clusters=5, init='k-means++', n_init=10, random_state=0)
  df['Cluster'] = km.fit_predict(X)

  plt.scatter(X[:, 0], X[:, 1], c=df['Cluster'], cmap='rainbow')
  plt.scatter(km.cluster_centers_[:, 0], km.cluster_centers_[:, 1], s=200, c='black', marker='X',
      label='Centroids')
  plt.xlabel('Annual Income (k$)'); plt.ylabel('Spending Score'); plt.legend(); plt.show()
  print(df.groupby('Cluster')[['Annual Income (k$)', 'Spending Score (1-100)']].mean())

 How to run / notes: Put Mall_Customers.csv in the same folder; run: python kmeans_mall.py. The elbow is normally at k = 5.

 Q.2) Write a python program to Implement Simple Linear Regression for predicting house price. [15]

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

 Q.3) Viva [5]
 Q. What is clustering?
    A. Unsupervised learning that groups similar data points without using labels.
 Q. How does K-means work?
    A. Pick k centroids, assign every point to the nearest centroid, recompute centroids as cluster means, and repeat
    until they stop changing.
 Q. What are the elbow method and silhouette score?
    A. Elbow: plot WCSS against k and choose the bend. Silhouette: ranges from -1 to 1, and a higher value means
    better separated clusters.





<PARSED TEXT FOR PAGE: 9 / 59>
 Q. What is agglomerative clustering? What is a dendrogram?
    A. A bottom-up hierarchical method that starts with each point as a cluster and repeatedly merges the closest pair.
    The dendrogram is the tree diagram of those merges.
 Q. What is linear regression?
    A. A supervised model that fits a straight line y = mx + c (or y = b0 + b1x1 + ... + bnxn for multiple regression) to
    predict a continuous value.
 Q. Simple vs multiple linear regression?
    A. Simple uses one independent variable. Multiple uses two or more.
 Q. What are R2 and MSE?
    A. R2 is the share of variance explained by the model (closer to 1 is better). MSE is the mean of squared errors
    (lower is better).
 Q. Why split data into train and test?
    A. The model is trained on one part and evaluated on unseen data to check generalisation and detect overfitting.





<PARSED TEXT FOR PAGE: 10 / 59>
```
