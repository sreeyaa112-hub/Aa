# Machine Learning Practical – Slip 15 – Q1
# Run in VS Code terminal: python Q1.py

import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# df = pd.read_csv('house_price.csv')        # use this if a CSV file is given
rng = np.random.default_rng(0); n = 500
df = pd.DataFrame({'area': rng.integers(500, 3000, n), 'bedrooms': rng.integers(1, 6, n),
                   'age': rng.integers(0, 30, n)})
df['price'] = 0.05*df['area'] + 4*df['bedrooms'] - 0.5*df['age'] + rng.normal(0, 5, n) + 10

# label: 1 = above average price, 0 = below average
df['above_avg'] = (df['price'] > df['price'].mean()).astype(int)
X = df[['area', 'bedrooms', 'age']].values
y = df['above_avg'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)
sc = StandardScaler().fit(X_train)
X_train, X_test = sc.transform(X_train), sc.transform(X_test)

ann = Sequential([Dense(16, activation='relu', input_shape=(3,)),
                  Dense(8, activation='relu'),
                  Dense(1, activation='sigmoid')])
ann.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
ann.fit(X_train, y_train, epochs=50, batch_size=16, validation_split=0.1, verbose=0)

loss, acc = ann.evaluate(X_test, y_test, verbose=0)
print('Test accuracy:', acc)
new = sc.transform([[1800, 3, 5]])
p = ann.predict(new)[0][0]
print('Probability above average = %.3f ->' % p, 'ABOVE average' if p > 0.5 else 'BELOW average')
