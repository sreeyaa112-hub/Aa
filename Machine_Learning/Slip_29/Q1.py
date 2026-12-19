# Machine Learning Practical – Slip 29 – Q1
# Run in VS Code terminal: python Q1.py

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
