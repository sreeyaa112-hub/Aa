# Machine Learning Practical – Slip 04 – Q1
# Run in VS Code terminal: python Q1.py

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
