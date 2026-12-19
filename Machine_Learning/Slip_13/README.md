# Machine Learning – Slip 13

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 13
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Create RNN model and analyze the Google stock price dataset. Find out increasing or
 decreasing trends of stock price for the next day. [15]

 Answer (Python):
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

 How to run / notes: pip install tensorflow. Needs Google_Stock_Price_Train.csv. Swap SimpleRNN for LSTM for better
 accuracy. Training takes a few minutes.

 Q.2) Write a python program to implement simple Linear Regression for predicting house price. [15]

 Answer (Python):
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

 How to run / notes: Run: python slr_house.py. Replace the sample DataFrame with read_csv if a file is given.

 Q.3) Viva [5]




<PARSED TEXT FOR PAGE: 27 / 59>
 Q. What is an artificial neural network?
    A. Layers of connected neurons; each computes a weighted sum of inputs plus a bias and applies an activation
    function.
 Q. Why activation functions? ReLU vs sigmoid?
    A. They add non-linearity. ReLU = max(0, x), used in hidden layers. Sigmoid squashes values to 0-1 and is used for
    binary output. Softmax is used for multi-class output.
 Q. What are epochs, batch size and backpropagation?
    A. An epoch is one pass over the full training set. Batch size is the number of samples per update. Backpropagation
    computes gradients of the loss to update the weights.
 Q. What is a CNN? What is an RNN?
    A. A CNN uses convolution and pooling layers to learn features from images. An RNN has loops to process
    sequences (time series, text); LSTM fixes its vanishing-gradient problem.
 Q. What is linear regression?
    A. A supervised model that fits a straight line y = mx + c (or y = b0 + b1x1 + ... + bnxn for multiple regression) to
    predict a continuous value.
 Q. Simple vs multiple linear regression?
    A. Simple uses one independent variable. Multiple uses two or more.
 Q. What are R2 and MSE?
    A. R2 is the share of variance explained by the model (closer to 1 is better). MSE is the mean of squared errors
    (lower is better).
 Q. Why split data into train and test?
    A. The model is trained on one part and evaluated on unseen data to check generalisation and detect overfitting.





<PARSED TEXT FOR PAGE: 28 / 59>
```
