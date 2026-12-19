# Machine Learning Practical – Slip 14 – Q1
# Run in VS Code terminal: python Q1.py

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
