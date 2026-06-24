import pandas as pd

tcs = pd.read_csv("data/tcs_stock.csv")
infosys = pd.read_csv("data/infosys_stock.csv")
reliance = pd.read_csv("data/reliance_stock.csv")

tcs_price = tcs.iloc[-1]["Close"]
infosys_price = infosys.iloc[-1]["Close"]
reliance_price = reliance.iloc[-1]["Close"]

portfolio = {
    "TCS": 10,
    "INFOSYS": 5,
    "RELIANCE": 3
}

value = (
    portfolio["TCS"] * tcs_price +
    portfolio["INFOSYS"] * infosys_price +
    portfolio["RELIANCE"] * reliance_price
)

print("Portfolio Value: ₹", round(value, 2))