# Machine Learning Practical – Slip 16 – Q2
# Run in VS Code terminal: python Q2.py

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv('boston_houses.csv')          # columns include RM (rooms) and Price
df = df.dropna()
X, y = df[['RM']], df['Price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)
print('Slope:', model.coef_[0], '| Intercept:', model.intercept_)
print('MSE:', mean_squared_error(y_test, pred), '| R2:', r2_score(y_test, pred))
print('Price of a 6-room house:', model.predict(pd.DataFrame({'RM': [6]}))[0])

plt.scatter(X, y, color='blue'); plt.plot(X, model.predict(X), color='red')
plt.xlabel('RM (rooms)'); plt.ylabel('Price'); plt.title('Simple Linear Regression - Boston'); plt.show()
