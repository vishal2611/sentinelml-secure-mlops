import joblib
import numpy as np
from pathlib import Path

MODEL_PATH = Path("models/fraud_model.joblib")

def test_model_exists():
    assert MODEL_PATH.exists()

def test_model_loads():
    model = joblib.load(MODEL_PATH)
    assert model is not None

def test_model_prediction():
    model = joblib.load(MODEL_PATH)

    # One sample with 30 input features
    sample = np.zeros((1, 30))

    prediction = model.predict(sample)

    assert prediction[0] in [0, 1]

def test_prediction_probability():
    model = joblib.load(MODEL_PATH)

    sample = np.zeros((1, 30))

    probability = model.predict_proba(sample)

    assert probability.shape == (1, 2)
    assert np.all(probability >= 0)
    assert np.all(probability <= 1)
    assert np.isclose(probability.sum(), 1.0)
