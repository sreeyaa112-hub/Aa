# Machine Learning Practical – Slip 20 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd
from sklearn.linear_model import Ridge, Lasso, LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv('boston_houses.csv')[['RM', 'Price']]       # only RM and Price
df = df.dropna()
X, y = df[['RM']], df['Price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

models = {'Linear': LinearRegression(), 'Ridge': Ridge(alpha=1.0), 'Lasso': Lasso(alpha=0.1)}
house = pd.DataFrame({'RM': [5]})                                # a house with 5 rooms

for name, m in models.items():
    m.fit(X_train, y_train)
    pred = m.predict(X_test)
    print(f'{name:7s} coef={m.coef_[0]:.3f} intercept={m.intercept_:.3f} '
          f'MSE={mean_squared_error(y_test, pred):.3f} R2={r2_score(y_test, pred):.3f} '
          f'price(5 rooms)={m.predict(house)[0]:.3f}')
