import pandas as pd

df = pd.read_csv("data/raw/telecom.csv")

print("\nDataset Shape")
print(df.shape)

print("\nColumn List")
print(df.columns.tolist())

print("\nData Types")
print(df.dtypes)

print("\nFirst 5 Rows")
print(df.head())

print("\nNull Values")
print(df.isnull().sum())