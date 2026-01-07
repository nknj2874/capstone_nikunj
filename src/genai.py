import requests
import pandas as pd
from pathlib import Path

# ==============================
# PASTE YOUR GEMINI API KEY HERE
# ==============================
GEMINI_API_KEY = "AIzaSyB1mXf_xGaG4GZ0nIxu3MJtsNJDw1JgcuE"

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "cleaned" / "cleaned_taxi.csv"

# 1. Load Data
try:
    df = pd.read_csv(DATA_PATH)
    df["tpep_pickup_datetime"] = pd.to_datetime(df["tpep_pickup_datetime"])
    df["month"] = df["tpep_pickup_datetime"].dt.to_period("M")
    summary = df.groupby("month")["total_amount"].sum().to_string()
except Exception as e:
    print(f"❌ Data Error: {e}")
    exit()

# 2. AUTO-DETECT MODEL (Taki 404 error na aaye)
print("🔍 Checking which models you can use...")
list_url = f"https://generativelanguage.googleapis.com/v1beta/models?key={GEMINI_API_KEY}"
models_data = requests.get(list_url).json()

available_model = None
if "models" in models_data:
    for m in models_data["models"]:
        # Hume wo model chahiye jo 'generateContent' support kare
        if "generateContent" in m["supportedGenerationMethods"]:
            available_model = m["name"]
            break

if not available_model:
    print("❌ No compatible models found for this API key.")
    exit()

print(f"✅ Using Model: {available_model}")

# 3. Final API Call
url = f"https://generativelanguage.googleapis.com/v1beta/{available_model}:generateContent?key={GEMINI_API_KEY}"

prompt = f"""
You are an urban mobility analyst.
Monthly taxi revenue summary:
{summary}
Explain demand patterns and give 3 business recommendations.
"""

payload = {"contents": [{"parts": [{"text": prompt}]}]}

print("📡 Fetching insights...")
res = requests.post(url, json=payload)
data = res.json()

if "candidates" in data:
    print("\n================ AI MOBILITY INSIGHTS ================\n")
    print(data["candidates"][0]["content"]["parts"][0]["text"])
else:
    print("❌ API Error:", data)