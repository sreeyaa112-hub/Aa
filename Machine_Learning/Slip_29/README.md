# Machine Learning – Slip 29

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 29
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Take iris flower dataset and reduce 4D data to 2D data using PCA. Then train the model and
 predict new flower with given measurements. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.datasets import load_iris
  from sklearn.model_selection import train_test_split
  from sklearn.preprocessing import StandardScaler
  from sklearn.decomposition import PCA
  from sklearn.linear_model import LogisticRegression
  from sklearn.metrics import accuracy_score

  iris = load_iris()
  X, y = iris.data, iris.target                            # 4D data

  sc = StandardScaler().fit(X)
  pca = PCA(n_components=2).fit(sc.transform(X))
  X2 = pca.transform(sc.transform(X))               # 4D -> 2D
  print('Shape:', X.shape, '->', X2.shape, '| variance kept:', pca.explained_variance_ratio_.sum())

  X_train, X_test, y_train, y_test = train_test_split(X2, y, test_size=0.2, random_state=0, stratify=y)
  model = LogisticRegression().fit(X_train, y_train)
  print('Accuracy on 2D data:', accuracy_score(y_test, model.predict(X_test)))

  # predict a new flower: apply the SAME scaler and PCA first
  new = pd.DataFrame([[6.0, 2.9, 4.5, 1.5]], columns=iris.feature_names)
  new2d = pca.transform(sc.transform(new))
  print('Predicted flower:', iris.target_names[model.predict(new2d)[0]])

  plt.scatter(X2[:, 0], X2[:, 1], c=y, cmap='viridis')
  plt.scatter(new2d[:, 0], new2d[:, 1], c='red', marker='*', s=250, label='New flower')
  plt.xlabel('PC1'); plt.ylabel('PC2'); plt.legend(); plt.show()

 How to run / notes: Run: python pca_predict.py. Always transform new data with the same scaler and PCA that were fitted on
 the training data.

 Q.2) Use K-means clustering model and classify the employees into various income groups or
 clusters. Preprocess data if required (i.e. drop missing or null values). Use elbow method and
 Silhouette Score to find value of k. [15]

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




<PARSED TEXT FOR PAGE: 59 / 59>
  plt.scatter(df['Age'], df['Income'], c=df['Cluster'], cmap='viridis')
  plt.xlabel('Age'); plt.ylabel('Income'); plt.show()

 How to run / notes: Run: python kmeans_emp.py. Replace the sample data with the given employee CSV (use its column
 names) and keep the dropna() step.

 Q.3) Viva [5]
 Q. What is PCA?
    A. A dimensionality-reduction technique that projects data onto new orthogonal axes (principal components) that
    capture the maximum variance.
 Q. Why standardise before PCA?
    A. PCA is variance-based, so features with larger scales would dominate the components.
 Q. What is explained variance ratio?
    A. The share of total variance carried by each principal component; it helps decide how many components to keep.
 Q. Is PCA supervised?
    A. No. It ignores class labels.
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
```
