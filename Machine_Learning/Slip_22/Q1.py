# Machine Learning Practical – Slip 22 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# df = pd.read_csv('house_price.csv')          # use this if a CSV file is given
df = pd.DataFrame({'area': [650, 800, 950, 1100, 1200, 1500, 1800, 2000, 2200, 2500],
                   'price': [30, 38, 45, 50, 56, 70, 85, 95, 103, 120]})   # price in lakhs

X = df[['area']]; y = df['price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

model = LinearRegression().fit(X_train, y_train)           # price = m * area + c
pred = model.predict(X_test)

print('Slope (m):', model.coef_[0], '| Intercept (c):', model.intercept_)
print('MSE:', mean_squared_error(y_test, pred), '| R2:', r2_score(y_test, pred))
print('Predicted price for 1750 sq.ft:', model.predict(pd.DataFrame({'area': [1750]}))[0])

plt.scatter(X, y, color='blue', label='Data')
plt.plot(X, model.predict(X), color='red', label='Regression line')
plt.xlabel('Area (sq.ft)'); plt.ylabel('Price'); plt.legend(); plt.show()
