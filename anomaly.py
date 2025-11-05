
import joblib
import numpy as np
import os

# Load model and scaler from same folder as this file
BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "fraud_model_smote.joblib")
SCALER_PATH = os.path.join(BASE_DIR, "scaler.joblib")

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

def predict_transaction(data):
    """
    data: list of lists -> [[Time, V1..V28, Amount]]
    Returns: "Fraudulent" or "Legitimate"
    """
    arr = np.array(data)
    scaled = scaler.transform(arr)
    raw_pred = model.predict(scaled)[0]  # -1 = anomaly, 1 = normal
    return "Fraudulent" if raw_pred == -1 else "Legitimate"
