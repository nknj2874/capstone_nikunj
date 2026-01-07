import pandas as pd
from pathlib import Path

# Base project path
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "data" / "raw" / "yellow_tripdata_sample.csv"
CLEAN_PATH = BASE_DIR / "data" / "cleaned" / "cleaned_taxi.csv"


class MobilityCleaner:
    def __init__(self):
        self.df = None

    def load_data(self):
        print("Loading file from:", RAW_PATH)
        self.df = pd.read_csv(RAW_PATH)
        print("Rows loaded:", len(self.df))

    def clean_data(self):
        print("Cleaning data...")

        # Remove invalid distances
        self.df = self.df[self.df["trip_distance"] > 0].copy()

        # Fix missing passengers
        self.df["passenger_count"] = self.df["passenger_count"].fillna(1)

        # Convert timestamps
        self.df["tpep_pickup_datetime"] = pd.to_datetime(
            self.df["tpep_pickup_datetime"], errors="coerce"
        )
        self.df["tpep_dropoff_datetime"] = pd.to_datetime(
            self.df["tpep_dropoff_datetime"], errors="coerce"
        )

        # Drop invalid rows
        self.df.dropna(
            subset=["tpep_pickup_datetime", "tpep_dropoff_datetime"],
            inplace=True
        )

    def feature_engineering(self):
        print("Feature engineering...")

        self.df["hour"] = self.df["tpep_pickup_datetime"].dt.hour
        self.df["day_of_week"] = self.df["tpep_pickup_datetime"].dt.day_name()
        self.df["month"] = self.df["tpep_pickup_datetime"].dt.month

    def export_cleaned_data(self):
        CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
        self.df.to_csv(CLEAN_PATH, index=False)
        print("Exported cleaned data to:", CLEAN_PATH)


if __name__ == "__main__":
    print("Cleaner started...\n")

    cleaner = MobilityCleaner()
    cleaner.load_data()
    cleaner.clean_data()
    cleaner.feature_engineering()
    cleaner.export_cleaned_data()

    print("\nCleaner finished successfully.")
