import yfinance as yf

stocks = {
    "tcs": "TCS.NS",
    "infosys": "INFY.NS",
    "reliance": "RELIANCE.NS"
}

for name, symbol in stocks.items():
    stock = yf.Ticker(symbol)
    data = stock.history(period="1y")

    filename = f"data/{name}_stock.csv"
    data.to_csv(filename)

    print(f"{name} data saved successfully!")