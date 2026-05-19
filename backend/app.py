from fastapi import FastAPI
import pandas as pd
from prophet import Prophet

# Create FastAPI app
app = FastAPI()

# -----------------------------
# HOME ROUTE
# -----------------------------

@app.get("/")
def home():
    return {
        "message": "Inventory Forecasting API Running"
    }

# -----------------------------
# FORECAST ROUTE
# -----------------------------

@app.get("/forecast/{item_name}")
def forecast_item(item_name: str):

    # Load demand data
    df = pd.read_csv("../data/daily_demand.csv")

    # Filter item
    item_df = df[df["item"] == item_name].copy()

    # Check if item exists
    if item_df.empty:
        return {
            "error": f"No data found for item: {item_name}"
        }

    # Rename for Prophet
    item_df = item_df.rename(columns={
        "date": "ds",
        "daily_demand": "y"
    })

    item_df["ds"] = pd.to_datetime(item_df["ds"])

    item_df = item_df[["ds", "y"]]

    # Train Prophet model
    model = Prophet()

    model.fit(item_df)

    # Create future dates
    future = model.make_future_dataframe(periods=30)

    # Predict
    forecast = model.predict(future)

    # Get last 30 forecast rows
    result = forecast[["ds", "yhat"]].tail(30)

    # Convert to JSON format
    response = result.to_dict(orient="records")

    return {
        "item": item_name,
        "forecast_days": 30,
        "predictions": response
    }