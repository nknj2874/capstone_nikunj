import polars as pl
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "raw" / "yellow_tripdata_sample.csv"
OUT_DIR = BASE_DIR / "outputs" / "parquet" / "revenue_by_vendor"

print("Columnar ETL started...")

df = pl.read_csv(RAW_PATH)

print("Rows read:", df.height)

df = df.filter(pl.col("trip_distance") > 0)

agg = df.group_by("VendorID").agg(
    pl.col("total_amount").sum().alias("revenue")
)

OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT_DIR / "revenue_by_vendor.parquet"
agg.write_parquet(OUT_FILE)

print("Parquet written to:", OUT_FILE)
print("Columnar ETL finished.")
