import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path

INPUT_FILE = "data/processed/creditcard_clean.csv"
OUTPUT_DIR = Path("data/processed")

df = pd.read_csv(INPUT_FILE)

X = df.drop(columns=["Class"])
y = df["Class"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

train_df = X_train.copy()
train_df["Class"] = y_train

test_df = X_test.copy()
test_df["Class"] = y_test

train_df.to_csv(OUTPUT_DIR / "train.csv", index=False)
test_df.to_csv(OUTPUT_DIR / "test.csv", index=False)

print("Training shape:", train_df.shape)
print("Testing shape:", test_df.shape)
print("\nTraining fraud count:", y_train.sum())
print("Testing fraud count:", y_test.sum())
