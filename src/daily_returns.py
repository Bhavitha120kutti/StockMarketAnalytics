import pandas as pd

df = pd.read_csv("data/tcs_stock.csv")

df["Daily_Return"] = df["Close"].pct_change() * 100

print(df[["Close", "Daily_Return"]].head())

print("\nAverage Daily Return:")
print(df["Daily_Return"].mean())