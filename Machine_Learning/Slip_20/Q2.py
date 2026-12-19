# Machine Learning Practical – Slip 20 – Q2
# Run in VS Code terminal: python Q2.py

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.preprocessing import LabelEncoder

data = {'Outlook': ['Sunny','Sunny','Overcast','Rainy','Rainy','Rainy','Overcast','Sunny','Sunny','Rainy','Sunny','Overcast','Overcast','Rainy'],
        'Temp':
            ['Hot','Hot','Hot','Mild','Cool','Cool','Cool','Mild','Cool','Mild','Mild','Mild','Hot','Mild'],
        'Humidity':['High','High','High','High','Normal','Normal','Normal','High','Normal','Normal','Normal','High','Normal','High'],
        'Windy':
            ['False','True','False','False','False','True','True','False','False','False','True','True','False',
            'True'],
        'Play':    ['No','No','Yes','Yes','Yes','No','Yes','No','Yes','Yes','Yes','Yes','Yes','No']}
df = pd.DataFrame(data)                          # or: pd.read_csv('playtennis.csv')

enc = {c: LabelEncoder().fit(df[c]) for c in df.columns}
d = df.apply(lambda col: enc[col.name].transform(col))
X, y = d.drop('Play', axis=1), d['Play']

tree = DecisionTreeClassifier(criterion='entropy', random_state=0).fit(X, y)
print('Training accuracy:', tree.score(X, y))

plt.figure(figsize=(12, 7))
plot_tree(tree, feature_names=X.columns, class_names=enc['Play'].classes_, filled=True)
plt.show()

# should we play when Outlook=Sunny, Temp=Cool, Humidity=High, Windy=True?
sample = pd.DataFrame([[enc['Outlook'].transform(['Sunny'])[0], enc['Temp'].transform(['Cool'])[0],
                        enc['Humidity'].transform(['High'])[0], enc['Windy'].transform(['True'])[0]]],
                      columns=X.columns)
print('Play tennis?', enc['Play'].inverse_transform(tree.predict(sample))[0])
