import sqlite3
import pandas as pd
from pathlib import Path

print("SQL Layer Started...")

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "cleaned" / "cleaned_taxi.csv"
DB_PATH = BASE_DIR / "mobility.db"

df = pd.read_csv(DATA_PATH)
print("Rows loaded:", len(df))

# Fallback pickup identifier
pickup_col = "VendorID"

conn = sqlite3.connect(DB_PATH)
df.to_sql("trips", conn, if_exists="replace", index=False)

print("Using column for pickup analysis:", pickup_col)

queries = {
    "Peak Hours":
        "SELECT hour, COUNT(*) AS trips FROM trips GROUP BY hour ORDER BY trips DESC LIMIT 5",

    "Top Vendors by Revenue":
        f"SELECT {pickup_col}, SUM(total_amount) AS revenue FROM trips GROUP BY {pickup_col} ORDER BY revenue DESC LIMIT 5",

    "Revenue by Day":
        "SELECT day_of_week, SUM(total_amount) AS revenue FROM trips GROUP BY day_of_week ORDER BY revenue DESC"
}

for name, q in queries.items():
    print(f"\n--- {name} ---")
    print(pd.read_sql(q, conn))

conn.close()
print("\nSQL Layer Finished.")
