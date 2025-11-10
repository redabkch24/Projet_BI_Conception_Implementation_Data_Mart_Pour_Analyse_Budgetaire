import pandas as pd
import random
from datetime import datetime

categories = pd.read_csv("category.csv")
departments = pd.read_csv("department.csv")


start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 5, 30)
dates = pd.date_range(start_date, end_date, freq='MS') 

# === Generate fact data ===
records = []
for date in dates:
    date_key = date
    for _, dept in departments.iterrows():
        for _, cat in categories.iterrows():
            planned = random.randint(10000, 100000)  # planned amount
            # actual = around planned {+ ou -} 10%
            actual = planned * random.uniform(0.9, 1.1)
            
            records.append({
                "DateKey": date_key,
                "DeptFK": int(dept["Index"]),
                "CategoryFK": int(cat["Index"]),
                "PlannedAmount": round(planned, 2),
                "ActualAmount": round(actual, 2)
            })

# === Create DataFrame ===
fact_budget = pd.DataFrame(records)

# === Export to CSV ===
fact_budget.to_csv("budget.csv", index=False)

print(f"budget.csv generated successfully with {len(fact_budget)} records")
