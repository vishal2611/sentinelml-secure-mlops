import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score,
    average_precision_score
)

# Load training data only
df = pd.read_csv("data/processed/train_features.csv")

X = df.drop(columns=["Class"])
y = df["Class"]

# Create validation set
X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Train model
model = LogisticRegression(
    class_weight="balanced",
    max_iter=1000,
    random_state=42
)

model.fit(X_train, y_train)

# Predict probabilities
probabilities = model.predict_proba(X_val)[:, 1]

print("Average Precision:", round(
    average_precision_score(y_val, probabilities), 4
))

# Analyze thresholds
for threshold in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:

    predictions = (probabilities >= threshold).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        y_val, predictions, labels=[0, 1]
    ).ravel()

    print(f"\nThreshold: {threshold}")
    print(f"TP: {tp} | FP: {fp} | FN: {fn} | TN: {tn}")
    print(f"Precision: {precision_score(y_val, predictions, zero_division=0):.4f}")
    print(f"Recall:    {recall_score(y_val, predictions, zero_division=0):.4f}")
    print(f"F1 Score:  {f1_score(y_val, predictions, zero_division=0):.4f}")
