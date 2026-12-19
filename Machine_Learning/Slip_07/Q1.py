# Machine Learning Practical – Slip 07 – Q1
# Run in VS Code terminal: python Q1.py

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# df = pd.read_csv('Salary_positions.csv')   # columns: Position, Level, Salary
df = pd.DataFrame({'Position': ['Business Analyst', 'Junior Consultant', 'Senior Consultant', 'Manager',
                                'Country Manager', 'Region Manager', 'Partner', 'Senior Partner',
                                'C-level', 'CEO'],
                   'Level': range(1, 11),
                   'Salary': [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]})

X = df[['Level']]; y = df['Salary']
model = LinearRegression().fit(X, y)

levels = pd.DataFrame({'Level': [11, 12]})
print('Predicted salaries:', dict(zip([11, 12], model.predict(levels).round(0))))
print('R2 score:', model.score(X, y))

plt.scatter(X, y, color='blue'); plt.plot(X, model.predict(X), color='red')
plt.xlabel('Level'); plt.ylabel('Salary'); plt.title('Simple Linear Regression'); plt.show()
