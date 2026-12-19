# Machine Learning Practical – Slip 17 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import (RandomForestClassifier, AdaBoostClassifier, GradientBoostingClassifier,
                              VotingClassifier, StackingClassifier)
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

df = pd.read_csv('diabetes.csv')                 # Pima Indians Diabetes, target column = Outcome
X, y = df.drop('Outcome', axis=1), df['Outcome']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=7, stratify=y)

base = [('lr', make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))),
        ('dt', DecisionTreeClassifier(max_depth=4, random_state=7)),
        ('svc', make_pipeline(StandardScaler(), SVC(probability=True, random_state=7)))]

models = {'Bagging (Random Forest)': RandomForestClassifier(n_estimators=100, random_state=7),
          'Boosting (AdaBoost)':     AdaBoostClassifier(n_estimators=100, random_state=7),
          'Boosting (GradientBoost)': GradientBoostingClassifier(random_state=7),
          'Voting (hard)':           VotingClassifier(estimators=base, voting='hard'),
          'Stacking':                StackingClassifier(estimators=base, final_estimator=LogisticRegression())}

print('%-26s %-10s %-10s' % ('Model', 'CV acc', 'Test acc'))
for name, m in models.items():
    cv = cross_val_score(m, X_train, y_train, cv=5).mean()
    m.fit(X_train, y_train)
    print('%-26s %-10.4f %-10.4f' % (name, cv, accuracy_score(y_test, m.predict(X_test))))
