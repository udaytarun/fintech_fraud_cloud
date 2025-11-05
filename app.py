
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime
import os
from auth import authenticate_user, get_current_user
from anomaly import predict_transaction

app = FastAPI(title="FinTech Fraud Detection Cloud API")

# Path for audit logs (cloud-style security logging)
LOG_PATH = os.path.join(os.path.dirname(__file__), "fraud_logs.csv")

class Credentials(BaseModel):
    username: str
    password: str

class Transaction(BaseModel):
    Time: float
    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float
    Amount: float

def log_event(username: str, result: str, txn: dict):
    """
    Very simple cloud-style audit log.
    In Render, this file will live on encrypted disk.
    """
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    is_new = not os.path.exists(LOG_PATH)

    with open(LOG_PATH, "a") as f:
        if is_new:
            f.write("timestamp,username,result,amount\n")
        ts = datetime.utcnow().isoformat()
        amount = txn.get("Amount", 0)
        f.write(f"{ts},{username},{result},{amount}\n")

@app.get("/")
def root():
    return {"message": "FinTech Fraud Detection Cloud API is Live"}

@app.post("/login")
def login(creds: Credentials):
    """
    Simple login to get JWT token.
    Use username='admin', password='admin123'
    """
    return authenticate_user(creds.username, creds.password)

@app.post("/predict")
def predict(
    txn: Transaction,
    current_user: str = Depends(get_current_user)
):
    """
    Protected fraud prediction endpoint.
    Requires Bearer token in Authorization header.
    """
    data_dict = txn.model_dump()
    data = [list(data_dict.values())]
    label = predict_transaction(data)

    # 🔐 Security: every prediction is logged for audit
    log_event(current_user, label, data_dict)

    return {
        "user": current_user,
        "result": label,
        "logged": True
    }
