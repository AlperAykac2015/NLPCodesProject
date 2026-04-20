import numpy as np
import pandas as pd

df = pd.DataFrame({
    "city": ["London", "Paris", "Berlin", "Rome"],
    "device": ["mobile", "desktop", "tablet", "mobile"],
    "bought": [1, 0, 1, 0]
})

print(df)
print("=="*20)
print(df.loc[[0, 2]])
print("=="*20)
print(df.iloc[[0, 2]])
print("=="*20)

print(df.loc[[0, 2], ["city", "bought"]])
print("=="*20)

df2 = df.set_index("city")
print(df2)
print("=="*20)
print(df2.loc["Paris"])
print("=="*20)
print(df2.loc["London":"Berlin"])
print("=="*20)
print(df2.index.tolist())
print("=="*20)
print(df2.index)     # row index labels
print(df2.columns)   # column labels
print(df2.axes)      # both: [row index, columns]
print("=="*25)
print(df2.loc[:, "device":"bought"])
df2.iloc[[0,1], [0,1]]
print(df2.loc[:, "device":"bought"])
df2.iloc[:2, :2]
print(df2.loc[:, "device":"bought"])
df2.loc["London":"Berlin"]
print("=="*25)
print("<>"*20)
df3 = pd.DataFrame({
    "city": ["London", "Paris", "Berlin", "Rome", "Istanbul"],
    "device": ["mobile", "desktop", "tablet", "mobile","desktop"],
    "bought": [1, 0, 1, 0, 1]
}, index=["r1", "r2", "r3", "r4", "r5"])
print(df3.loc["r3":"r5", "city":"bought"])   # label slices
print("=="*20)
print(df3.iloc[1:4, 0:3])                 # position slices



print("=="*20)
corpus = "The girl bought a toy"
vocabulary = {}
vocabulary={vocab for vocab in corpus.split()}
print(f'vocabulary = {vocabulary}')

print("=="*20)


print("=="*20)

print("=="*20)
