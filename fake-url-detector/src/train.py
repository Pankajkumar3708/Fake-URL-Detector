import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from feature_engineering import build_feature_dataframe

DATA_PATH = "../data/url_dataset.csv"
MODEL_PATH = "../models/phishing_model.pkl"

def main():
    df = pd.read_csv(DATA_PATH)
    df.columns = ["url", "label"]

    df["label"] = df["label"].str.lower().map({
        "legitimate": 0,
        "phishing": 1
    })

    print("Label distribution:")
    print(df["label"].value_counts())

    if df["label"].isna().any():
        raise ValueError("Label mapping failed!")

    X = build_feature_dataframe(df["url"])
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print(classification_report(y_test, preds))

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print(f"Model saved to {MODEL_PATH}")

if __name__ == "__main__":
    main()
