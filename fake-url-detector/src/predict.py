import joblib
import pandas as pd
from feature_engineering import extract_features

MODEL_PATH = "../models/phishing_model.pkl"

model = joblib.load(MODEL_PATH)

def predict_url(url: str):
    features = extract_features(url)
    features_df = pd.DataFrame([features])
    prediction = model.predict(features_df)[0]
    return prediction

if __name__ == "__main__":
    test_url = input("Enter URL: ")
    result = predict_url(test_url)
    print("Prediction:", "Phishing" if result == 1 else "Legitimate")
