# Machine Learning Practical – Slip 01 – Q1
# Run in VS Code terminal: python Q1.py

import csv
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

try:                                    # groceries.csv: one transaction per line
    with open('groceries.csv') as f:
        transactions = [[i.strip() for i in row if i.strip()] for row in csv.reader(f)]
except FileNotFoundError:               # small sample if the file is not available
    transactions = [['milk','bread','butter'], ['milk','bread'], ['milk','eggs'],
                    ['bread','butter'], ['milk','bread','eggs'], ['bread','eggs']]

# one-hot encode the transactions
te = TransactionEncoder()
df = pd.DataFrame(te.fit(transactions).transform(transactions), columns=te.columns_)

# frequent itemsets with minimum support = 0.25
freq = apriori(df, min_support=0.25, use_colnames=True)
print('Frequent itemsets:\n', freq)

# items bought together = itemsets with 2 or more items
freq['length'] = freq['itemsets'].apply(len)
print('Bought together:\n', freq[freq['length'] >= 2])

# association rules
try:
     rules = association_rules(freq, metric='confidence', min_threshold=0.5)
except TypeError:                        # newer mlxtend versions need num_itemsets
     rules = association_rules(freq, num_itemsets=len(df), metric='confidence', min_threshold=0.5)
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])
