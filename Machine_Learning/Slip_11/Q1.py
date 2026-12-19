# Machine Learning Practical – Slip 11 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv('boston_houses.csv')        # columns include RM (rooms) and Price
X = df[['RM']]; y = df['Price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

poly = PolynomialFeatures(degree=2)
X_train_p = poly.fit_transform(X_train)
X_test_p = poly.transform(X_test)

model = LinearRegression().fit(X_train_p, y_train)
pred = model.predict(X_test_p)
print('MSE:', mean_squared_error(y_test, pred), '| R2:', r2_score(y_test, pred))
print('Price for 6 rooms:', model.predict(poly.transform(pd.DataFrame({'RM': [6]})))[0])

xs = pd.DataFrame({'RM': np.linspace(X['RM'].min(), X['RM'].max(), 100)})
plt.scatter(X, y, color='blue')
plt.plot(xs, model.predict(poly.transform(xs)), color='red')
plt.xlabel('RM'); plt.ylabel('Price'); plt.title('Polynomial Regression (degree 2)'); plt.show()
