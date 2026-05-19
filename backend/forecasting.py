import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

# -----------------------------
# LOAD DAILY DEMAND DATA
# -----------------------------

df = pd.read_csv("../data/daily_demand.csv")

# -----------------------------
# SELECT ITEM
# -----------------------------

ITEM_NAME = "Battery"

item_df = df[df["item"] == ITEM_NAME].copy()

# -----------------------------
# PREPARE DATA FOR PROPHET
# Prophet expects:
# ds -> date
# y  -> target value
# -----------------------------

item_df = item_df.rename(columns={
    "date": "ds",
    "daily_demand": "y"
})

item_df["ds"] = pd.to_datetime(item_df["ds"])

# Keep required columns only
item_df = item_df[["ds", "y"]]

# -----------------------------
# TRAIN MODEL
# -----------------------------

model = Prophet()

model.fit(item_df)

# -----------------------------
# FUTURE FORECAST
# -----------------------------

future = model.make_future_dataframe(periods=30)

forecast = model.predict(future)

# -----------------------------
# SHOW FORECAST
# -----------------------------

print("\nForecast Sample:\n")

print(
    forecast[[
        "ds",
        "yhat",
        "yhat_lower",
        "yhat_upper"
    ]].tail()
)

# -----------------------------
# SAVE FORECAST
# -----------------------------

output_path = f"../data/{ITEM_NAME}_forecast.csv"

forecast.to_csv(output_path, index=False)

print(f"\nForecast saved to: {output_path}")

# -----------------------------
# PLOT FORECAST
# -----------------------------

fig = model.plot(forecast)

plt.title(f"{ITEM_NAME} Demand Forecast")

plt.xlabel("Date")

plt.ylabel("Predicted Demand")

plt.show()