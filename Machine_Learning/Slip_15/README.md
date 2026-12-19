# Machine Learning – Slip 15

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 15
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Create an ANN and train it on house price dataset. Classify whether the house price is above
 average or below average. [15]

 Answer (Python):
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

 How to run / notes: pip install tensorflow. Sample data is generated in the code; use read_csv with your file and recompute
 the above_avg label from the price column.

 Q.2) Write a python program to implement multiple Linear Regression for a house price dataset. [15]

 Answer (Python):
  import pandas as pd, numpy as np
  from sklearn.linear_model import LinearRegression
  from sklearn.model_selection import train_test_split
  from sklearn.metrics import mean_squared_error, r2_score

  # df = pd.read_csv('house_price.csv')        # use this if a CSV file is given
  rng = np.random.default_rng(0)
  n = 100
  df = pd.DataFrame({'area': rng.integers(500, 3000, n),
                     'bedrooms': rng.integers(1, 6, n),
                     'age': rng.integers(0, 30, n)})
  df['price'] = 0.05*df['area'] + 4*df['bedrooms'] - 0.5*df['age'] + rng.normal(0, 5, n) + 10

  X = df[['area', 'bedrooms', 'age']]           # independent variables
  y = df['price']                               # dependent variable
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

  model = LinearRegression().fit(X_train, y_train)
  pred = model.predict(X_test)

  print('Coefficients:', dict(zip(X.columns, model.coef_.round(3))))
  print('Intercept   :', round(model.intercept_, 3))
  print('MSE:', mean_squared_error(y_test, pred))
  print('R2 :', r2_score(y_test, pred))
  print('Predicted price of 1500 sq.ft, 3 BHK, 5 yrs old:',
        model.predict(pd.DataFrame({'area': [1500], 'bedrooms': [3], 'age': [5]}))[0])

 How to run / notes: Run: python mlr_house.py. Sample data is generated in code; with your own CSV, replace the
 DataFrame and column names.





<PARSED TEXT FOR PAGE: 31 / 59>
 Q.3) Viva [5]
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





<PARSED TEXT FOR PAGE: 32 / 59>
```
