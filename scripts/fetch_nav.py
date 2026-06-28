import requests
import pandas as pd
import os

# API URL
url = "https://api.mfapi.in/mf/125497"

# Get data from API
response = requests.get(url)

# Convert JSON to Python dictionary
data = response.json()

# Print scheme information
print("Fund Name:", data["meta"]["scheme_name"])
print("Fund House:", data["meta"]["fund_house"])
print("Category:", data["meta"]["scheme_category"])

# Convert NAV history to DataFrame
nav_df = pd.DataFrame(data["data"])

# Create folder if it doesn't exist
os.makedirs("data/raw", exist_ok=True)

# Save as CSV
nav_df.to_csv("data/raw/hdfc_top100_nav.csv", index=False)

print("\nData saved successfully!")
print(nav_df.head())