# Machine Learning – Slip 14

> Complete question text, Python answers, run notes and viva answers transcribed from the uploaded practical PDF. Code is kept together with its original slip so repeated topics do not require opening another folder.

## Executable Python files

- [Q1.py](./Q1.py) — run with `python Q1.py`
- [Q2.py](./Q2.py) — run with `python Q2.py`

The original question and viva notes are kept below. Some programs use a named CSV file or require internet/TensorFlow; see the code comments and original run notes.

```text
Slip No. 14
                                 Duration: 3 Hours | Max. Marks: 35 | Q.1 [15] | Q.2 [15] | Viva [5]


 Q.1) Create a CNN model and train it on mnist handwritten digit dataset. Using model find out the
 digit written by hand in a given image. Import mnist dataset from tensorflow.keras.datasets. [15]

 Answer (Python):
  import numpy as np
  import matplotlib.pyplot as plt
  from tensorflow.keras.datasets import mnist
  from tensorflow.keras.models import Sequential
  from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
  from tensorflow.keras.utils import to_categorical

  (x_train, y_train), (x_test, y_test) = mnist.load_data()
  x_train = x_train.reshape(-1, 28, 28, 1) / 255.0         # normalise to 0-1
  x_test = x_test.reshape(-1, 28, 28, 1) / 255.0
  y_train_c, y_test_c = to_categorical(y_train, 10), to_categorical(y_test, 10)

  model = Sequential([Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
                      MaxPooling2D((2, 2)),
                      Conv2D(64, (3, 3), activation='relu'),
                      MaxPooling2D((2, 2)),
                      Flatten(), Dense(128, activation='relu'), Dropout(0.3),
                      Dense(10, activation='softmax')])
  model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
  model.fit(x_train, y_train_c, epochs=5, batch_size=128, validation_split=0.1)

  loss, acc = model.evaluate(x_test, y_test_c)
  print('Test accuracy:', acc)

  # find the digit in a given image
  idx = 7
  img = x_test[idx]
  print('Predicted digit:', np.argmax(model.predict(img.reshape(1, 28, 28, 1))), '| Actual:', y_test[idx])
  plt.imshow(img.reshape(28, 28), cmap='gray'); plt.show()

  # for your own image file (white digit on black background):
  # from PIL import Image
  # im = Image.open('digit.png').convert('L').resize((28, 28))
  # arr = np.array(im).reshape(1, 28, 28, 1) / 255.0      # invert with 1 - arr if black digit on white
  # print(np.argmax(model.predict(arr)))

 How to run / notes: pip install tensorflow pillow. The MNIST data downloads automatically (needs internet the first time).
 Expect about 98-99% test accuracy.

 Q.2) Write a python program to find all null values in a given dataset and remove them. Create your
 own dataset. [15]

 Answer (Python):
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

 How to run / notes: Run: python nulls.py. isnull().sum() finds the nulls; dropna() removes them.





<PARSED TEXT FOR PAGE: 29 / 59>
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
 Q. Why convert categorical values to numbers?
    A. ML algorithms work on numbers. LabelEncoder (0, 1, 2 ...) or one-hot encoding (pd.get_dummies) are used.
 Q. LabelEncoder vs OneHotEncoder?
    A. LabelEncoder gives each category an integer, which implies an order. One-hot creates one binary column per
    category with no implied order.
 Q. How do you find and handle null values?
    A. df.isnull().sum() finds them. dropna() removes rows; fillna() fills with mean, median or a constant.
 Q. What does a scatter plot show?
    A. The relationship between two numeric variables, plotted as points.





<PARSED TEXT FOR PAGE: 30 / 59>
```
