import sqlite3
import pandas as pd
import random
from datetime import datetime
import numpy as np

# Connect DB
conn = sqlite3.connect("vahan.db")
cursor = conn.cursor()

# Parameters
start_date = datetime(2020, 1, 1)
end_date = datetime(2025, 8, 15)

categories = ["2W", "3W", "4W"]
manufacturers = ["Hero", "Honda", "Suzuki", "Bajaj", "Yamaha",
                 "Hyundai", "Tata", "Mahindra"]

dates = pd.date_range(start_date, end_date, freq="M")

# Clear old data
cursor.execute("DELETE FROM category_data")
cursor.execute("DELETE FROM manufacturer_data")

# --- CATEGORY DATA ---
for i, d in enumerate(dates):
    # Base growth factors
    two_wheeler = 8000 + i * 300 + random.randint(-500, 500)   # steady growth
    three_wheeler = 2000 + i * 50 + random.randint(-200, 200)  # slow growth
    four_wheeler = 5000 + i * 200 + \
        random.randint(-1000, 1000)  # seasonal spikes

    # Seasonal spike in Oct-Dec
    if d.month in [10, 11, 12]:
        four_wheeler *= 1.3

    values = {"2W": two_wheeler, "3W": three_wheeler, "4W": four_wheeler}

    for cat, reg in values.items():
        cursor.execute(
            "INSERT INTO category_data (date, category, registrations) VALUES (?, ?, ?)",
            (d.strftime("%Y-%m-%d"), cat, int(reg))
        )

# --- MANUFACTURER DATA ---
for i, d in enumerate(dates):
    month_share = {
        "Hero": 0.25, "Honda": 0.20, "Suzuki": 0.15,
        "Bajaj": 0.10, "Yamaha": 0.05,
        "Hyundai": 0.10, "Tata": 0.10, "Mahindra": 0.05
    }

    # total market size grows each month
    base_market = 20000 + i * 500 + random.randint(-2000, 2000)

    # seasonal bump for 4W-heavy brands
    if d.month in [10, 11, 12]:
        base_market *= 1.2

    for m, share in month_share.items():
        registrations = int(base_market * share + random.randint(-500, 500))
        cursor.execute(
            "INSERT INTO manufacturer_data (date, manufacturer, registrations) VALUES (?, ?, ?)",
            (d.strftime("%Y-%m-%d"), m, registrations)
        )

conn.commit()
conn.close()
print("✅ Realistic vehicle registration data generated!")
