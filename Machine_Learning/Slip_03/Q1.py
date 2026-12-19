# Machine Learning Practical – Slip 03 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd, numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# df = pd.read_csv('house_price.csv')        # use this if a CSV file is given
rng = np.random.default_rng(0)
n = 100
df = pd.DataFrame({'area': rng.integers(500, 3000, n),
                   'bedrooms': rng.integers(1, 6, n),
                   'age': rng.integers(0, 30, n)})
df['price'] = 0.05*df['area'] + 4*df['bedrooms'] - 0.5*df['age'] + rng.normal(0, 5, n) + 10

X = df[['area', 'bedrooms', 'age']]           # independent variables
y = df['price']                               # dependent variable
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)

print('Coefficients:', dict(zip(X.columns, model.coef_.round(3))))
print('Intercept   :', round(model.intercept_, 3))
print('MSE:', mean_squared_error(y_test, pred))
print('R2 :', r2_score(y_test, pred))
print('Predicted price of 1500 sq.ft, 3 BHK, 5 yrs old:',
      model.predict(pd.DataFrame({'area': [1500], 'bedrooms': [3], 'age': [5]}))[0])
