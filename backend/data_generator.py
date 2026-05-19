import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# -----------------------------
# CONFIGURATION
# -----------------------------

NUM_DAYS = 365

ITEMS = [
    "Oil Filter",
    "Battery",
    "Coolant",
    "Air Filter",
    "Fuel Pump"
]

OUT_MOVEMENT_TYPES = [
    "maintenance",
    "complaint",
    "workshop",
    "sale"
]

# -----------------------------
# DATA GENERATION
# -----------------------------

start_date = datetime(2025, 1, 1)

data = []

inventory_levels = {
    item: 500 for item in ITEMS
}

for day in range(NUM_DAYS):

    current_date = start_date + timedelta(days=day)

    for item in ITEMS:

        # -----------------------------
        # STOCK IN
        # -----------------------------

        if random.random() < 0.3:

            qty_in = random.randint(10, 50)

            stock_before = inventory_levels[item]

            inventory_levels[item] += qty_in

            stock_after = inventory_levels[item]

            data.append({
                "timestamp": current_date,
                "item": item,
                "movement_direction": "IN",
                "movement_type": "purchase",
                "quantity": qty_in,
                "stock_before": stock_before,
                "stock_after": stock_after,
                "reference": f"INV-{random.randint(1000,9999)}"
            })

        # -----------------------------
        # STOCK OUT
        # -----------------------------

        if random.random() < 0.7:

            qty_out = random.randint(1, 15)

            stock_before = inventory_levels[item]

            inventory_levels[item] -= qty_out

            stock_after = inventory_levels[item]

            movement_type = random.choice(OUT_MOVEMENT_TYPES)

            data.append({
                "timestamp": current_date,
                "item": item,
                "movement_direction": "OUT",
                "movement_type": movement_type,
                "quantity": qty_out,
                "stock_before": stock_before,
                "stock_after": stock_after,
                "reference": f"CH-{random.randint(1000,9999)}"
            })

# -----------------------------
# CREATE DATAFRAME
# -----------------------------

df = pd.DataFrame(data)

# -----------------------------
# SAVE CSV
# -----------------------------

output_path = "../data/synthetic_inventory.csv"

df.to_csv(output_path, index=False)

print("Synthetic inventory dataset generated successfully!")
print(f"Dataset saved to: {output_path}")

print("\nSample Data:")
print(df.head())