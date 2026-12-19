# Machine Learning Practical – Slip 28 – Q1
# Run in VS Code terminal: python Q1.py

from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, classification_report

train = fetch_20newsgroups(subset='train')            # downloads the dataset the first time
test = fetch_20newsgroups(subset='test')
print('Categories:', len(train.target_names), train.target_names)

model = make_pipeline(TfidfVectorizer(), MultinomialNB())
model.fit(train.data, train.target)
pred = model.predict(test.data)

print('Accuracy:', accuracy_score(test.target, pred))
print(classification_report(test.target, pred, target_names=test.target_names))

def predict_category(text):
    return train.target_names[model.predict([text])[0]]

print(predict_category('The NASA shuttle launch was successful'))
print(predict_category('The team won the hockey game last night'))
