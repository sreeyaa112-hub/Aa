# Machine Learning – Slip 06

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 6
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement Polynomial Linear Regression for Boston Housing
 Dataset. [15]

 Answer (Python):
  import pandas as pd, numpy as np
  import matplotlib.pyplot as plt
  from sklearn.preprocessing import PolynomialFeatures
  from sklearn.linear_model import LinearRegression
  from sklearn.model_selection import train_test_split
  from sklearn.metrics import mean_squared_error, r2_score

  df = pd.read_csv('boston_houses.csv')        # columns include RM (rooms) and Price
  X = df[['RM']]; y = df['Price']
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

  poly = PolynomialFeatures(degree=2)
  X_train_p = poly.fit_transform(X_train)
  X_test_p = poly.transform(X_test)

  model = LinearRegression().fit(X_train_p, y_train)
  pred = model.predict(X_test_p)
  print('MSE:', mean_squared_error(y_test, pred), '| R2:', r2_score(y_test, pred))
  print('Price for 6 rooms:', model.predict(poly.transform(pd.DataFrame({'RM': [6]})))[0])

  xs = pd.DataFrame({'RM': np.linspace(X['RM'].min(), X['RM'].max(), 100)})
  plt.scatter(X, y, color='blue')
  plt.plot(xs, model.predict(poly.transform(xs)), color='red')
  plt.xlabel('RM'); plt.ylabel('Price'); plt.title('Polynomial Regression (degree 2)'); plt.show()

 How to run / notes: Load_boston was removed from scikit-learn, so use the given boston_houses.csv (columns RM, Price).
 The target column may be called MEDV in some copies.

 Q.2) Use K-means clustering model and classify the employees into various income groups or
 clusters. Preprocess data if required (i.e. drop missing or null values). [15]

 Answer (Python):
  import pandas as pd, numpy as np
  import matplotlib.pyplot as plt
  from sklearn.cluster import KMeans
  from sklearn.preprocessing import StandardScaler
  from sklearn.metrics import silhouette_score

  # df = pd.read_csv('employees.csv')            # use this if a CSV file is given
  rng = np.random.default_rng(0)
  df = pd.DataFrame({'Age': np.r_[rng.integers(22, 30, 30), rng.integers(30, 45, 30), rng.integers(45, 60, 30)],
                     'Income': np.r_[rng.normal(30000, 4000, 30), rng.normal(60000, 6000, 30),
                                      rng.normal(110000, 9000, 30)]})
  df.loc[[3, 40], 'Income'] = np.nan                                   # a few missing values

  print('Nulls:\n', df.isnull().sum())
  df = df.dropna().reset_index(drop=True)                                # preprocessing: drop null rows

  X = StandardScaler().fit_transform(df[['Age', 'Income']])

  wcss, sil = [], []
  for k in range(2, 11):                                            # elbow method + silhouette score
      km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
      wcss.append(km.inertia_); sil.append(silhouette_score(X, km.labels_))
  fig, ax = plt.subplots(1, 2, figsize=(10, 4))
  ax[0].plot(range(2, 11), wcss, marker='o'); ax[0].set_title('Elbow (WCSS)')
  ax[1].plot(range(2, 11), sil, marker='o'); ax[1].set_title('Silhouette score'); plt.show()
  best_k = range(2, 11)[int(np.argmax(sil))]
  print('Best k by silhouette score:', best_k)

  km = KMeans(n_clusters=best_k, n_init=10, random_state=0)
  df['Cluster'] = km.fit_predict(X)
  print(df.groupby('Cluster')['Income'].agg(['count', 'mean']).sort_values('mean'))         # income groups
  plt.scatter(df['Age'], df['Income'], c=df['Cluster'], cmap='viridis')
  plt.xlabel('Age'); plt.ylabel('Income'); plt.show()

 How to run / notes: Run: python kmeans_emp.py. Replace the sample data with the given employee CSV (use its column
 names) and keep the dropna() step.




<PARSED TEXT FOR PAGE: 13 / 59>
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





<PARSED TEXT FOR PAGE: 14 / 59>
```
