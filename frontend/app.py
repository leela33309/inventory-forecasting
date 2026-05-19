import streamlit as st
import requests
import pandas as pd

# -----------------------------
# PAGE TITLE
# -----------------------------

st.title("Inventory Forecasting Dashboard")

# -----------------------------
# ITEM SELECTION
# -----------------------------

items = [
    "Battery",
    "Coolant",
    "Fuel Pump",
    "Air Filter",
    "Oil Filter"
]

selected_item = st.selectbox(
    "Select Inventory Item",
    items
)

# -----------------------------
# BUTTON
# -----------------------------

if st.button("Generate Forecast"):

    # API URL
    url = f"http://127.0.0.1:8000/forecast/{selected_item}"

    # API Request
    response = requests.get(url)

    data = response.json()

    # -----------------------------
    # DISPLAY RESULTS
    # -----------------------------

    st.subheader(f"Forecast for {selected_item}")

    forecast_data = data["predictions"]

    df = pd.DataFrame(forecast_data)

    st.dataframe(df)

    # -----------------------------
    # LINE CHART
    # -----------------------------

    df["ds"] = pd.to_datetime(df["ds"])

    df = df.set_index("ds")

    st.line_chart(df["yhat"])