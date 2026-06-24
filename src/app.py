import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📈 Stock Market Analytics Dashboard")

# Load data
stock = st.sidebar.selectbox(
    "Select Stock",
    ["TCS", "INFOSYS", "RELIANCE"]
)

if stock == "TCS":
    df = pd.read_csv("data/tcs_stock.csv")

elif stock == "INFOSYS":
    df = pd.read_csv("data/infosys_stock.csv")

else:
    df = pd.read_csv("data/reliance_stock.csv")

# ===== KPI CARDS START HERE =====

current_price = df.iloc[-1]["Close"]
highest_price = df["High"].max()
lowest_price = df["Low"].min()
avg_price = df["Close"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Current Price", f"₹{current_price:.2f}")
col2.metric("Highest Price", f"₹{highest_price:.2f}")
col3.metric("Lowest Price", f"₹{lowest_price:.2f}")
col4.metric("Average Price", f"₹{avg_price:.2f}")

# ===== KPI CARDS END HERE =====

st.subheader("Stock Data")
st.dataframe(df.tail())

# Closing Price Chart
st.subheader("Closing Price Trend")

plt.figure(figsize=(10,5))
plt.plot(df["Close"])
plt.xlabel("Days")
plt.ylabel("Close Price")
plt.title("TCS Closing Price")

st.pyplot(plt)

# Portfolio Calculator
st.subheader("Portfolio Calculator")

shares = st.number_input(
    "Enter TCS Shares",
    min_value=1,
    value=10
)

latest_price = df.iloc[-1]["Close"]

portfolio_value = shares * latest_price

st.success(
    f"Portfolio Value = ₹{portfolio_value:.2f}"
)

df["MA7"] = df["Close"].rolling(7).mean()
df["MA30"] = df["Close"].rolling(30).mean()

st.subheader("Price Trend with Moving Averages")

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(df["Close"], label="Close Price")
ax.plot(df["MA7"], label="MA7")
ax.plot(df["MA30"], label="MA30")

ax.legend()

st.pyplot(fig)

