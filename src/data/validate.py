import pandas as pd
from pathlib import Path

RAW_FILE = Path("data/raw/creditcard.csv")
PROCESSED_FILE = Path("data/processed/creditcard_clean.csv")

def validate_and_clean():
    print("Loading dataset...")
    df = pd.read_csv(RAW_FILE)

    print("Original shape:", df.shape)

    # Check required columns
    if "Class" not in df.columns:
        raise ValueError("Target column 'Class' is missing")

    # Check missing values
    if df.isnull().sum().sum() > 0:
        raise ValueError("Dataset contains missing values")

    # Check target labels
    if not set(df["Class"].unique()).issubset({0, 1}):
        raise ValueError("Unexpected target labels found")

    # Remove exact duplicate records
    df = df.drop_duplicates()

    # Save cleaned dataset
    PROCESSED_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_FILE, index=False)

    print("\nData validation successful")
    print("Cleaned shape:", df.shape)
    print("Fraud records:", (df["Class"] == 1).sum())
    print("Legitimate records:", (df["Class"] == 0).sum())
    print("Fraud percentage:", round(df["Class"].mean() * 100, 4), "%")
    print("Saved to:", PROCESSED_FILE)

if __name__ == "__main__":
    validate_and_clean()
