# Machine Learning Practical – Slip 18 – Q1
# Run in VS Code terminal: python Q1.py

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
