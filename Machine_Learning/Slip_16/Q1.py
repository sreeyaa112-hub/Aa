# Machine Learning Practical – Slip 16 – Q1
# Run in VS Code terminal: python Q1.py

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
