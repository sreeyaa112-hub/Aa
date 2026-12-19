# Machine Learning Practical – Slip 28 – Q2
# Run in VS Code terminal: python Q2.py

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2,
                                                    random_state=42, stratify=iris.target)

# accuracy of all SVM kernels
for kernel in ['linear', 'poly', 'rbf', 'sigmoid']:
    svm = SVC(kernel=kernel).fit(X_train, y_train)
    print('%-8s accuracy = %.4f' % (kernel, accuracy_score(y_test, svm.predict(X_test))))

# predict the flower type for given sepal length, sepal width, petal length, petal width
svm = SVC(kernel='rbf').fit(X_train, y_train)
sample = pd.DataFrame([[5.1, 3.5, 1.4, 0.2]], columns=iris.feature_names)
print('Flower type:', iris.target_names[svm.predict(sample)[0]])
