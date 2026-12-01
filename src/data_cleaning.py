
from pathlib import Path
import pandas as pd

# Define project directories
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "data.csv"
OUTPUT_DIR = PROJECT_ROOT / "data" / "cleaned"
OUTPUT_FILE = OUTPUT_DIR / "final_analysis_dataset.csv"

# Load dataset
df = pd.read_csv(RAW_FILE)

# Create a working copy
df_clean = df.copy()

# Clean and convert Date column
df_clean["Date"] = df_clean["Date"].astype("string").str.strip("'\"")
df_clean["Date"] = pd.to_datetime(
    df_clean["Date"],
    format="%Y/%m/%d",
    errors="coerce"
)

# Remove duplicate records
df_clean = df_clean.drop_duplicates()

# Handle missing Calories values
df_clean["Calories"] = df_clean["Calories"].fillna(
    df_clean["Calories"].median()
)

# Feature engineering
df_clean["Pulse_Difference"] = (
    df_clean["Maxpulse"] - df_clean["Pulse"]
)

def categorize_duration(duration):
    if duration < 60:
        return "Short"
    elif duration <= 90:
        return "Moderate"
    return "Long"

df_clean["Duration_Category"] = (
    df_clean["Duration"].apply(categorize_duration)
)

# Create category information
category_info = pd.DataFrame({
    "Duration_Category": ["Short", "Moderate", "Long"],
    "Category_Description": [
        "Less than 60 minutes",
        "60 to 90 minutes",
        "More than 90 minutes"
    ]
})

# Merge category information
final_df = pd.merge(
    df_clean,
    category_info,
    on="Duration_Category",
    how="left"
)

# Export final dataset
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
final_df.to_csv(OUTPUT_FILE, index=False)

print("Data cleaning and transformation completed!")
print(f"Original dataset shape: {df.shape}")
print(f"Final dataset shape: {final_df.shape}")
print(f"Missing values remaining: {final_df.isnull().sum().sum()}")
print(f"Output saved to: {OUTPUT_FILE}")
