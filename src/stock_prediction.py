import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Load data
df = pd.read_csv("data/tcs_stock.csv")

df["MA7"] = df["Close"].rolling(window=7).mean()
df["MA30"] = df["Close"].rolling(window=30).mean()

df = df.dropna()

X = df[
    [
        "Open",
        "High",
        "Low",
        "Volume",
        "MA7",
        "MA30"
    ]
]
# Target
y = df["Close"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Calculate error
mse = mean_squared_error(y_test, predictions)

print("Mean Squared Error:", mse)

# Show predictions
result = pd.DataFrame({
    "Actual": y_test,
    "Predicted": predictions
})

print(result.head())

from sklearn.ensemble import RandomForestRegressor

# Create Random Forest model
rf = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train
rf.fit(X_train, y_train)

# Predict
rf_predictions = rf.predict(X_test)

# Calculate MSE
rf_mse = mean_squared_error(
    y_test,
    rf_predictions
)

print("\nRandom Forest MSE:", rf_mse)

rf_result = pd.DataFrame({
    "Actual": y_test,
    "RF_Predicted": rf_predictions
})

print(rf_result.head())

plt.figure(figsize=(10,5))

plt.plot(
    y_test.values,
    label="Actual"
)

plt.plot(
    rf_predictions,
    label="Predicted"
)

plt.title(
    "Actual vs Predicted Stock Prices"
)

plt.xlabel("Samples")
plt.ylabel("Close Price")

plt.legend()

plt.show()

print("\nModel Comparison")

print("Linear Regression MSE:", mse)
print("Random Forest MSE:", rf_mse)

if mse < rf_mse:
    print("Best Model: Linear Regression")
else:
    print("Best Model: Random Forest")


from sklearn.metrics import r2_score

print("Linear Regression R2:",
      r2_score(y_test, predictions))

print("Random Forest R2:",
      r2_score(y_test, rf_predictions))