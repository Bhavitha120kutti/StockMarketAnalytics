import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/tcs_stock.csv")

df["MA7"] = df["Close"].rolling(window=7).mean()

plt.figure(figsize=(10,5))

plt.plot(df["Close"], label="Close Price")
plt.plot(df["MA7"], label="7-Day Moving Average")

plt.legend()
plt.title("TCS Moving Average Analysis")

plt.show()