# Machine Learning – Slip 25

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 25
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Write a python program to implement Polynomial Regression for house price dataset. [15]

 Answer (Python):
  import pandas as pd, numpy as np
  import matplotlib.pyplot as plt
  from sklearn.preprocessing import PolynomialFeatures
  from sklearn.linear_model import LinearRegression
  from sklearn.metrics import mean_squared_error, r2_score

  # df = pd.read_csv('house_price.csv')        # use this if a CSV file is given
  df = pd.DataFrame({'area': [650, 800, 950, 1100, 1200, 1500, 1800, 2000, 2200, 2500],
                     'price': [30, 36, 46, 52, 60, 76, 98, 115, 133, 165]})
  X = df[['area']]; y = df['price']

  poly = PolynomialFeatures(degree=2)
  X_p = poly.fit_transform(X)
  model = LinearRegression().fit(X_p, y)
  pred = model.predict(X_p)
  print('MSE:', mean_squared_error(y, pred), '| R2:', r2_score(y, pred))
  print('Price for 1750 sq.ft:', model.predict(poly.transform(pd.DataFrame({'area': [1750]})))[0])

  xs = pd.DataFrame({'area': np.linspace(X['area'].min(), X['area'].max(), 100)})
  plt.scatter(X, y, color='blue'); plt.plot(xs, model.predict(poly.transform(xs)), color='red')
  plt.xlabel('Area'); plt.ylabel('Price'); plt.title('Polynomial Regression'); plt.show()

 How to run / notes: Run: python poly_house.py. Replace the sample data with read_csv if a file is given.

 Q.2) Create a two layered neural network with relu and sigmoid activation function. [15]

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

 Q.3) Viva [5]
 Q. What is polynomial regression?
    A. Linear regression on polynomial features (x, x^2, x^3, ...), so it can fit curved relationships. It is still linear in the
    coefficients.
 Q. What does PolynomialFeatures do?
    A. It creates the powers (and interaction terms) of the input features.
 Q. How to choose the degree?
    A. Compare R2 / error on test data or by cross-validation. A degree that is too high overfits, too low underfits.
 Q. Why is polynomial better for the salary data?
    A. Salary grows non-linearly with level, so a straight line fits poorly (low R2) while the curve fits closely.




<PARSED TEXT FOR PAGE: 51 / 59>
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





<PARSED TEXT FOR PAGE: 52 / 59>
```
