# Machine Learning Practical – Slip 25 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# df = pd.read_csv('house_price.csv')        # use this if a CSV file is given
df = pd.DataFrame({'area': [650, 800, 950, 1100, 1200, 1500, 1800, 2000, 2200, 2500],
                   'price': [30, 36, 46, 52, 60, 76, 98, 115, 133, 165]})
X = df[['area']]; y = df['price']

poly = PolynomialFeatures(degree=2)
X_p = poly.fit_transform(X)
model = LinearRegression().fit(X_p, y)
pred = model.predict(X_p)
print('MSE:', mean_squared_error(y, pred), '| R2:', r2_score(y, pred))
print('Price for 1750 sq.ft:', model.predict(poly.transform(pd.DataFrame({'area': [1750]})))[0])

xs = pd.DataFrame({'area': np.linspace(X['area'].min(), X['area'].max(), 100)})
plt.scatter(X, y, color='blue'); plt.plot(xs, model.predict(poly.transform(xs)), color='red')
plt.xlabel('Area'); plt.ylabel('Price'); plt.title('Polynomial Regression'); plt.show()
