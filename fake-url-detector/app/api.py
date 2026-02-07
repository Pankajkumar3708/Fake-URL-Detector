from fastapi import FastAPI
import joblib
import pandas as pd
from src.feature_engineering import extract_features

app = FastAPI()

model = joblib.load("../models/phishing_model.pkl")

@app.get("/predict")
def predict(url: str):
    features = extract_features(url)
    df = pd.DataFrame([features])
    result = model.predict(df)[0]

    return {
        "url": url,
        "prediction": "phishing" if result == 1 else "legitimate"
    }
