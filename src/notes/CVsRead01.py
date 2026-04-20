import pandas as pd

with open('../02-Tokenization/turkish-abbreviations.csv', 'r') as f:
    cvs = pd.read_csv(f, header=None)
    for index, row in cvs.iterrows():
        print(f"Index: {index}, Value: {row.values[0]} - {row.values[1]}")

print("---" * 60)

import csv

with open('../02-Tokenization/turkish-abbreviations.csv', 'r') as f:
    reader = csv.reader(f)
    for index, row in enumerate(reader):
        print(f"Index: {index}, Value: {row[0]} - {row[1]}")