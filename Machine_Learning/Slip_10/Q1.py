# Machine Learning Practical – Slip 10 – Q1
# Run in VS Code terminal: python Q1.py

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
