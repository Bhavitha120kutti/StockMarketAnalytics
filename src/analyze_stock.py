import pandas as pd

df = pd.read_csv("data/tcs_stock.csv")

print(df.head())

print("\nAverage Closing Price:")
print(df["Close"].mean())

print("\nHighest Price:")
print(df["High"].max())

print("\nLowest Price:")
print(df["Low"].min())