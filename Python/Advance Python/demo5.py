import pandas as pd

data = {
    "name": ["Kunal", "Sahil", "Tushar", "Swapnil", "Suyash", "Sai", "Yogesh"],
    "marks": [90, 93, 87, 52, 68, 78, 95]
}

df = pd.DataFrame(data)
# print(df)
# print(df.head())
# print(df.tail())
# print(df.info())
# print(df.describe())
print(df[["name","marks"]])
