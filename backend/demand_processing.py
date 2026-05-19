import pandas as pd

# -----------------------------
# LOAD DATA
# -----------------------------

df = pd.read_csv("../data/synthetic_inventory.csv")

# Convert timestamp column
df["timestamp"] = pd.to_datetime(df["timestamp"])

# -----------------------------
# FILTER ONLY STOCK-OUT
# -----------------------------

out_df = df[df["movement_direction"] == "OUT"]

# -----------------------------
# DERIVE DAILY DEMAND
# -----------------------------

daily_demand = (
    out_df
    .groupby([
        out_df["timestamp"].dt.date,
        "item"
    ])["quantity"]
    .sum()
    .reset_index()
)

# Rename columns
daily_demand.columns = [
    "date",
    "item",
    "daily_demand"
]

# -----------------------------
# SAVE DEMAND DATA
# -----------------------------

output_path = "../data/daily_demand.csv"

daily_demand.to_csv(output_path, index=False)

print("Daily demand dataset created successfully!")

print(f"Saved to: {output_path}")

print("\nSample Demand Data:")
print(daily_demand.head())