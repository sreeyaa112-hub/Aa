# Machine Learning Practical – Slip 19 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import r2_score, mean_squared_error

# df = pd.read_csv('Salary_positions.csv')     # columns: Position, Level, Salary
df = pd.DataFrame({'Position': ['Business Analyst', 'Junior Consultant', 'Senior Consultant', 'Manager',
                                'Country Manager', 'Region Manager', 'Partner', 'Senior Partner',
                                'C-level', 'CEO'],
                   'Level': range(1, 11),
                   'Salary': [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]})
X = df[['Level']]; y = df['Salary']

lin = LinearRegression().fit(X, y)                            # simple linear regression
poly = PolynomialFeatures(degree=4)
pr = LinearRegression().fit(poly.fit_transform(X), y)         # polynomial regression (degree 4)

print('Linear     : R2 = %.4f, MSE = %.0f' % (r2_score(y, lin.predict(X)), mean_squared_error(y,
    lin.predict(X))))
p = pr.predict(poly.transform(X))
print('Polynomial : R2 = %.4f, MSE = %.0f' % (r2_score(y, p), mean_squared_error(y, p)))
print('-> Polynomial regression fits the data better (higher R2, lower MSE).')

lv = pd.DataFrame({'Level': [11, 12]})
print('Linear predictions    for level 11, 12:', lin.predict(lv).round(0))
print('Polynomial predictions for level 11, 12:', pr.predict(poly.transform(lv)).round(0))

xs = pd.DataFrame({'Level': np.linspace(1, 10, 100)})
plt.scatter(X, y, color='blue', label='Data')
plt.plot(xs, lin.predict(xs), color='green', label='Linear')
plt.plot(xs, pr.predict(poly.transform(xs)), color='red', label='Polynomial (deg 4)')
plt.xlabel('Level'); plt.ylabel('Salary'); plt.legend(); plt.show()
