# Machine Learning Practical – Slip 13 – Q1
# Run in VS Code terminal: python Q1.py

import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import SimpleRNN, Dense, Dropout

train = pd.read_csv('Google_Stock_Price_Train.csv')             # has an 'Open' column
data = train[['Open']].values.astype(float)

sc = MinMaxScaler()
scaled = sc.fit_transform(data)

# 60 previous days -> next day
X, y = [], []
for i in range(60, len(scaled)):
    X.append(scaled[i-60:i, 0]); y.append(scaled[i, 0])
X, y = np.array(X).reshape(-1, 60, 1), np.array(y)

model = Sequential([SimpleRNN(50, return_sequences=True, input_shape=(60, 1)), Dropout(0.2),
                    SimpleRNN(50), Dropout(0.2), Dense(1)])
model.compile(optimizer='adam', loss='mean_squared_error')
model.fit(X, y, epochs=20, batch_size=32)

# predict the next day's price from the last 60 days
last60 = scaled[-60:].reshape(1, 60, 1)
next_price = sc.inverse_transform(model.predict(last60))[0][0]
today = data[-1][0]
print('Last price :', today, '| Predicted next-day price:', round(next_price, 2))
print('Trend      :', 'INCREASING' if next_price > today else 'DECREASING')

pred_all = sc.inverse_transform(model.predict(X))
plt.plot(data[60:], label='Actual'); plt.plot(pred_all, label='Predicted')
plt.title('Google stock price (RNN)'); plt.legend(); plt.show()
