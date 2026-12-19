# Machine Learning Practical – Slip 10 – Q2
# Run in VS Code terminal: python Q2.py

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
