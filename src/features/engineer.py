import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler
import joblib

DATA_DIR = Path("data/processed")
MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)

train_df = pd.read_csv(DATA_DIR / "train.csv")
test_df = pd.read_csv(DATA_DIR / "test.csv")

scaler = StandardScaler()

# Fit only on training data
train_df[["Amount", "Time"]] = scaler.fit_transform(
    train_df[["Amount", "Time"]]
)

# Transform test data using training statistics
test_df[["Amount", "Time"]] = scaler.transform(
    test_df[["Amount", "Time"]]
)

train_df.to_csv(DATA_DIR / "train_features.csv", index=False)
test_df.to_csv(DATA_DIR / "test_features.csv", index=False)

joblib.dump(scaler, MODEL_DIR / "scaler.joblib")

print("Feature engineering completed")
print("Training shape:", train_df.shape)
print("Testing shape:", test_df.shape)
print("Scaler saved:", MODEL_DIR / "scaler.joblib")
