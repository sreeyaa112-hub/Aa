# Machine Learning Practical – Slip 19 – Q2
# Run in VS Code terminal: python Q2.py

import pandas as pd
from sklearn.naive_bayes import CategoricalNB
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data = {'Outlook': ['Sunny','Sunny','Overcast','Rainy','Rainy','Rainy','Overcast','Sunny','Sunny','Rainy','Sunny','Overcast','Overcast','Rainy'],
        'Temp':
            ['Hot','Hot','Hot','Mild','Cool','Cool','Cool','Mild','Cool','Mild','Mild','Mild','Hot','Mild'],
        'Humidity':['High','High','High','High','Normal','Normal','Normal','High','Normal','Normal','Normal','High','Normal','High'],
        'Windy':
            ['False','True','False','False','False','True','True','False','False','False','True','True','False',
            'True'],
        'Play':    ['No','No','Yes','Yes','Yes','No','Yes','No','Yes','Yes','Yes','Yes','Yes','No']}
df = pd.DataFrame(data)                      # or: pd.read_csv('weather.csv')

enc = {c: LabelEncoder().fit(df[c]) for c in df.columns}           # text -> numbers
d = df.apply(lambda col: enc[col.name].transform(col))
X, y = d.drop('Play', axis=1), d['Play']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=1)
model = CategoricalNB().fit(X_train, y_train)
print('Accuracy:', accuracy_score(y_test, model.predict(X_test)))

# predict: Sunny, Cool, High humidity, windy
sample = pd.DataFrame([[enc['Outlook'].transform(['Sunny'])[0], enc['Temp'].transform(['Cool'])[0],
                        enc['Humidity'].transform(['High'])[0], enc['Windy'].transform(['True'])[0]]],



                      columns=X.columns)
print('Play?', enc['Play'].inverse_transform(model.predict(sample))[0])
