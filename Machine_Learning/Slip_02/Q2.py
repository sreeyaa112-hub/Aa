# Machine Learning Practical – Slip 02 – Q2
# Run in VS Code terminal: python Q2.py

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
import scipy.cluster.hierarchy as sch

url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/00292/Wholesale%20customers%20data.csv'
df = pd.read_csv(url)            # or: pd.read_csv('Wholesale customers data.csv')
print(df.head())

spend = ['Fresh', 'Milk', 'Grocery', 'Frozen', 'Detergents_Paper', 'Delicassen']
X = StandardScaler().fit_transform(df[spend])          # scale annual spending columns

# dendrogram to choose number of clusters
sch.dendrogram(sch.linkage(X, method='ward')); plt.title('Dendrogram'); plt.show()

model = AgglomerativeClustering(n_clusters=3, linkage='ward')
df['Cluster'] = model.fit_predict(X)

# clients of the same region grouped by cluster
print(pd.crosstab(df['Region'], df['Cluster']))
print(df.groupby(['Region', 'Cluster'])[spend].mean().round(0))
