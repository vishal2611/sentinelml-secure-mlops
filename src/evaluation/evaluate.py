import pandas as pd
import joblib
import sys

from sklearn.metrics import (
    confusion_matrix,
    precision_score,
    recall_score,
    average_precision_score
)

test_df = pd.read_csv("data/processed/test_features.csv")

X_test = test_df.drop(columns=["Class"])
y_test = test_df["Class"]

model = joblib.load("models/fraud_model.joblib")

probabilities = model.predict_proba(X_test)[:, 1]
threshold = 0.7
y_pred = (probabilities >= threshold).astype(int)

precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
ap = average_precision_score(y_test, probabilities)

tn, fp, fn, tp = confusion_matrix(
    y_test, y_pred, labels=[0, 1]
).ravel()

print("=== Model Evaluation ===")
print(f"Threshold: {threshold}")
print(f"TP: {tp} | FP: {fp} | FN: {fn} | TN: {tn}")
print(f"Fraud Precision: {precision:.4f}")
print(f"Fraud Recall: {recall:.4f}")
print(f"Average Precision: {ap:.4f}")

# Quality gate
checks = {
    "Recall >= 0.85": recall >= 0.85,
    "Precision >= 0.10": precision >= 0.10,
    "Average Precision >= 0.60": ap >= 0.60,
}

print("\n=== Quality Gate ===")

for name, passed in checks.items():
    print(f"{name}: {'PASS' if passed else 'FAIL'}")

if all(checks.values()):
    print("\nMODEL APPROVED")
else:
    print("\nMODEL REJECTED")
    sys.exit(1)
