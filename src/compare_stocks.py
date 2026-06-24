import pandas as pd
import matplotlib.pyplot as plt

tcs = pd.read_csv("data/tcs_stock.csv")
infosys = pd.read_csv("data/infosys_stock.csv")
reliance = pd.read_csv("data/reliance_stock.csv")

plt.figure(figsize=(10,5))

plt.plot(tcs["Close"], label="TCS")
plt.plot(infosys["Close"], label="Infosys")
plt.plot(reliance["Close"], label="Reliance")

plt.title("Stock Price Comparison")
plt.xlabel("Days")
plt.ylabel("Closing Price")
plt.legend()

plt.show()