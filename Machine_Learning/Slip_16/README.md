# Machine Learning – Slip 16

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 16
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Create a two layered neural network with relu and sigmoid activation function. [15]

 Answer (Python):
  import numpy as np
  import matplotlib.pyplot as plt
  from sklearn.datasets import make_moons
  from sklearn.model_selection import train_test_split
  from tensorflow.keras.models import Sequential
  from tensorflow.keras.layers import Dense

  X, y = make_moons(n_samples=500, noise=0.2, random_state=0)
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

  # two layers: hidden layer with ReLU, output layer with Sigmoid
  model = Sequential([Dense(8, activation='relu', input_shape=(2,)),
                      Dense(1, activation='sigmoid')])
  model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
  model.summary()

  hist = model.fit(X_train, y_train, epochs=100, batch_size=16, verbose=0, validation_data=(X_test, y_test))
  loss, acc = model.evaluate(X_test, y_test, verbose=0)
  print('Test accuracy:', acc)
  print('Prediction for [0.5, 0.25]:', model.predict(np.array([[0.5, 0.25]]))[0][0])

  plt.plot(hist.history['accuracy'], label='train'); plt.plot(hist.history['val_accuracy'], label='test')
  plt.xlabel('Epoch'); plt.ylabel('Accuracy'); plt.legend(); plt.show()

 How to run / notes: pip install tensorflow. ReLU: f(x) = max(0, x). Sigmoid: f(x) = 1 / (1 + e^-x), which squashes the output to
 0-1 for binary classification.

 Q.2) Write a python program to implement Simple Linear Regression for Boston housing dataset.
 [15]

 Answer (Python):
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

 How to run / notes: Use the given boston_houses.csv (load_boston was removed from scikit-learn). The target column may
 be named MEDV in some copies.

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




<PARSED TEXT FOR PAGE: 33 / 59>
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





<PARSED TEXT FOR PAGE: 34 / 59>
```
