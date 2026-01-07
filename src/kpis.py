import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "cleaned" / "cleaned_taxi.csv"
CHART_PATH = BASE_DIR / "outputs" / "charts"

CHART_PATH.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

print("Rows:", len(df))

# 1. Monthly Revenue
monthly_revenue = df.groupby("month")["total_amount"].sum()

plt.figure()
monthly_revenue.plot(title="Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.savefig(CHART_PATH / "monthly_revenue.png")
plt.close()

# 2. Hourly Demand
hourly_demand = df.groupby("hour").size()

plt.figure()
hourly_demand.plot(title="Trips Per Hour")
plt.xlabel("Hour")
plt.ylabel("Trips")
plt.savefig(CHART_PATH / "hourly_demand.png")
plt.close()

print("Charts saved in outputs/charts/")
