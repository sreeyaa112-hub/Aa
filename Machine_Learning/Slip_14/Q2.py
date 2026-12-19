# Machine Learning Practical – Slip 14 – Q2
# Run in VS Code terminal: python Q2.py

import pandas as pd, numpy as np

# create our own dataset with some missing values
data = {'Name':   ['Amit', 'Neha', 'Rohan', 'Sara', 'Kiran', 'Pooja'],
        'Age':    [25, np.nan, 30, 28, np.nan, 35],
        'City':   ['Pune', 'Mumbai', None, 'Nashik', 'Pune', 'Nagpur'],
        'Salary': [30000, 42000, 38000, np.nan, 45000, 52000]}
df = pd.DataFrame(data)
print('Original data:\n', df)

# find null values
print('\nNull values in each column:\n', df.isnull().sum())
print('Total null values:', df.isnull().sum().sum())
print('Rows containing nulls:\n', df[df.isnull().any(axis=1)])

# remove null values
clean = df.dropna()                       # drop every row that has a null value
print('\nAfter dropna():\n', clean)
print('Nulls left:', clean.isnull().sum().sum())

# (alternative) fill instead of delete
filled = df.fillna({'Age': df['Age'].mean(), 'Salary': df['Salary'].median(), 'City': 'Unknown'})
print('\nAfter fillna():\n', filled)
