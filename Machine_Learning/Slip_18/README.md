# Machine Learning – Slip 18

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 18
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement k-means algorithm on a Diabetes dataset. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.cluster import KMeans
  from sklearn.preprocessing import StandardScaler
  from sklearn.decomposition import PCA

  df = pd.read_csv('diabetes.csv')                  # Pima Indians Diabetes
  X = StandardScaler().fit_transform(df.drop('Outcome', axis=1))   # clustering is unsupervised: drop label

  wcss = [KMeans(n_clusters=k, n_init=10, random_state=0).fit(X).inertia_ for k in range(1, 11)]
  plt.plot(range(1, 11), wcss, marker='o'); plt.xlabel('k'); plt.ylabel('WCSS'); plt.title('Elbow'); plt.show()

  km = KMeans(n_clusters=2, n_init=10, random_state=0)
  df['Cluster'] = km.fit_predict(X)
  print(df['Cluster'].value_counts())
  print(pd.crosstab(df['Cluster'], df['Outcome']))               # compare clusters with real labels
  print(df.groupby('Cluster').mean().round(2))

  p = PCA(n_components=2).fit_transform(X)                  # 2D view of the clusters
  plt.scatter(p[:, 0], p[:, 1], c=df['Cluster'], cmap='coolwarm'); plt.title('K-means clusters'); plt.show()

 How to run / notes: Put diabetes.csv in the same folder. k = 2 matches diabetic / non-diabetic; the elbow plot supports the
 choice.

 Q.2) Write a python program to implement Polynomial Linear Regression for salary_positions
 dataset. [15]

 Answer (Python):
  import pandas as pd, numpy as np
  import matplotlib.pyplot as plt
  from sklearn.linear_model import LinearRegression
  from sklearn.preprocessing import PolynomialFeatures
  from sklearn.metrics import r2_score, mean_squared_error

  # df = pd.read_csv('Salary_positions.csv')     # columns: Position, Level, Salary
  df = pd.DataFrame({'Position': ['Business Analyst', 'Junior Consultant', 'Senior Consultant', 'Manager',
                                  'Country Manager', 'Region Manager', 'Partner', 'Senior Partner',
                                  'C-level', 'CEO'],
                     'Level': range(1, 11),
                     'Salary': [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]})
  X = df[['Level']]; y = df['Salary']

  lin = LinearRegression().fit(X, y)                            # simple linear regression
  poly = PolynomialFeatures(degree=4)
  pr = LinearRegression().fit(poly.fit_transform(X), y)         # polynomial regression (degree 4)

  print('Linear     : R2 = %.4f, MSE = %.0f' % (r2_score(y, lin.predict(X)), mean_squared_error(y,
      lin.predict(X))))
  p = pr.predict(poly.transform(X))
  print('Polynomial : R2 = %.4f, MSE = %.0f' % (r2_score(y, p), mean_squared_error(y, p)))
  print('-> Polynomial regression fits the data better (higher R2, lower MSE).')

  lv = pd.DataFrame({'Level': [11, 12]})
  print('Linear predictions    for level 11, 12:', lin.predict(lv).round(0))
  print('Polynomial predictions for level 11, 12:', pr.predict(poly.transform(lv)).round(0))

  xs = pd.DataFrame({'Level': np.linspace(1, 10, 100)})
  plt.scatter(X, y, color='blue', label='Data')
  plt.plot(xs, lin.predict(xs), color='green', label='Linear')
  plt.plot(xs, pr.predict(poly.transform(xs)), color='red', label='Polynomial (deg 4)')
  plt.xlabel('Level'); plt.ylabel('Salary'); plt.legend(); plt.show()

 How to run / notes: Compare the R2 scores: the polynomial model is clearly the better fit. Uncomment read_csv to use the
 exam file.

 Q.3) Viva [5]
 Q. What is clustering?
    A. Unsupervised learning that groups similar data points without using labels.



<PARSED TEXT FOR PAGE: 37 / 59>
 Q. How does K-means work?
    A. Pick k centroids, assign every point to the nearest centroid, recompute centroids as cluster means, and repeat
    until they stop changing.
 Q. What are the elbow method and silhouette score?
    A. Elbow: plot WCSS against k and choose the bend. Silhouette: ranges from -1 to 1, and a higher value means
    better separated clusters.
 Q. What is agglomerative clustering? What is a dendrogram?
    A. A bottom-up hierarchical method that starts with each point as a cluster and repeatedly merges the closest pair.
    The dendrogram is the tree diagram of those merges.
 Q. What is polynomial regression?
    A. Linear regression on polynomial features (x, x^2, x^3, ...), so it can fit curved relationships. It is still linear in the
    coefficients.
 Q. What does PolynomialFeatures do?
    A. It creates the powers (and interaction terms) of the input features.
 Q. How to choose the degree?
    A. Compare R2 / error on test data or by cross-validation. A degree that is too high overfits, too low underfits.
 Q. Why is polynomial better for the salary data?
    A. Salary grows non-linearly with level, so a straight line fits poorly (low R2) while the curve fits closely.





<PARSED TEXT FOR PAGE: 38 / 59>
```
