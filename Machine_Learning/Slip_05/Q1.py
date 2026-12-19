# Machine Learning Practical – Slip 05 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd, numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

try:
    df = pd.read_csv('FuelConsumptionCo2.csv')
except FileNotFoundError:                          # sample data so the program still runs
    rng = np.random.default_rng(1); n = 200
    df = pd.DataFrame({'ENGINESIZE': rng.uniform(1, 6, n).round(1),
                       'CYLINDERS': rng.choice([4, 6, 8], n),
                       'FUELCONSUMPTION_COMB': rng.uniform(5, 20, n).round(1)})
    df['CO2EMISSIONS'] = (20*df['ENGINESIZE'] + 7*df['CYLINDERS']
                          + 8*df['FUELCONSUMPTION_COMB'] + rng.normal(0, 10, n))

X = df[['ENGINESIZE', 'CYLINDERS', 'FUELCONSUMPTION_COMB']]
y = df['CO2EMISSIONS']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)
print('Coefficients:', model.coef_, '| Intercept:', model.intercept_)
print('MSE:', mean_squared_error(y_test, pred), '| R2:', r2_score(y_test, pred))
print('Predicted CO2:', model.predict(pd.DataFrame({'ENGINESIZE': [3.0], 'CYLINDERS': [6],
                                                    'FUELCONSUMPTION_COMB': [10.5]}))[0])
