# Machine Learning – Slip 10

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 10
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to transform data with Principal Component Analysis (PCA). Use iris
 dataset. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.datasets import load_iris
  from sklearn.preprocessing import StandardScaler
  from sklearn.decomposition import PCA

  iris = load_iris()
  X, y = iris.data, iris.target

  X_std = StandardScaler().fit_transform(X)               # standardise before PCA
  pca = PCA(n_components=2)
  X_pca = pca.fit_transform(X_std)                        # 4 features -> 2 principal components

  print('Original shape:', X.shape, '| Transformed shape:', X_pca.shape)
  print('Explained variance ratio:', pca.explained_variance_ratio_)
  print('Total variance kept:', pca.explained_variance_ratio_.sum())
  print(pd.DataFrame(X_pca, columns=['PC1', 'PC2']).head())

  plt.scatter(X_pca[:, 0], X_pca[:, 1], c=y, cmap='viridis')
  plt.xlabel('PC1'); plt.ylabel('PC2'); plt.title('PCA of Iris dataset'); plt.show()

 How to run / notes: Run: python pca_iris.py. The first 2 components keep about 95.8% of the variance.

 Q.2) Write a Python program to prepare Scatter Plot for Iris Dataset. Convert Categorical values in to
 numeric. [15]

 Answer (Python):
  import pandas as pd
  import matplotlib.pyplot as plt
  from sklearn.datasets import load_iris
  from sklearn.preprocessing import LabelEncoder

  iris = load_iris()
  df = pd.DataFrame(iris.data, columns=iris.feature_names)
  df['species'] = [iris.target_names[i] for i in iris.target]             # categorical (text) column

  # convert the categorical column to numeric
  df['species_code'] = LabelEncoder().fit_transform(df['species'])          # setosa=0, versicolor=1, virginica=2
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
 Q. What is PCA?
    A. A dimensionality-reduction technique that projects data onto new orthogonal axes (principal components) that
    capture the maximum variance.
 Q. Why standardise before PCA?
    A. PCA is variance-based, so features with larger scales would dominate the components.
 Q. What is explained variance ratio?
    A. The share of total variance carried by each principal component; it helps decide how many components to keep.





<PARSED TEXT FOR PAGE: 21 / 59>
 Q. Is PCA supervised?
    A. No. It ignores class labels.
 Q. Why convert categorical values to numbers?
    A. ML algorithms work on numbers. LabelEncoder (0, 1, 2 ...) or one-hot encoding (pd.get_dummies) are used.
 Q. LabelEncoder vs OneHotEncoder?
    A. LabelEncoder gives each category an integer, which implies an order. One-hot creates one binary column per
    category with no implied order.
 Q. How do you find and handle null values?
    A. df.isnull().sum() finds them. dropna() removes rows; fillna() fills with mean, median or a constant.
 Q. What does a scatter plot show?
    A. The relationship between two numeric variables, plotted as points.





<PARSED TEXT FOR PAGE: 22 / 59>
```
