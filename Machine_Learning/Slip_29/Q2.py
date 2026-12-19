# Machine Learning Practical – Slip 29 – Q2
# Run in VS Code terminal: python Q2.py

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
