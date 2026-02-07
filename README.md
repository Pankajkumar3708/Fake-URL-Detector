# Fake URL Detection System

A cybersecurity + machine learning project that detects phishing URLs using engineered behavioral features extracted from raw URLs.

This system converts raw URLs into measurable patterns and uses a Random Forest classifier to distinguish between legitimate and malicious links.


## Features

- URL feature engineering pipeline
- Phishing classification using Random Forest
- FastAPI prediction server
- Model evaluation metrics
- Deployable trained model


## Dataset

Phishing URL dataset from Kaggle  
~450,000 URLs labeled as legitimate or phishing

Each sample contains:

- URL string
- classification label

The intelligence is built through custom feature extraction.


## Feature Engineering

The system extracts behavioral features such as:

- URL length
- domain length
- path length
- number of dots
- number of hyphens
- digit count
- HTTPS presence
- IP address usage
- redirect patterns
- suspicious keywords (login, verify, secure, bank, account)

These features simulate how real security tools analyze URLs.


## Model

Algorithm: **Random Forest Classifier**

Evaluation results:

- Accuracy: ~83%
- High precision and recall on phishing detection
- Robust against noisy URLs





## How to Run the model

### Step 1 — Clone repository

git clone https://github.com/pankajkumar3708/Fake-URL-Detector.git

cd Fake-URL-Detector


### Step 2 — Create virtual environment

source venv/bin/activate


### Step 3 — Install dependencies

pip install -r requirements.txt



### Step 4 — Download dataset

Download dataset from Kaggle:

https://www.kaggle.com/datasets/hassaanmustafavi/phishing-urls-dataset

Place the CSV file here:

fake-url-detector/data/url_dataset.csv


### Step 5 — Train the model

python src/train.py


This will:

- extract features
- train the model
- save model in '/models'

Expected output:

Model saved to models/phishing_model.pkl


---

### Step 6 — Run API server

uvicorn app.api:app --reload


Server runs at:

http://127.0.0.1:8000


---

### Step 7 — Test prediction

Open browser:

http://127.0.0.1:8000/predict?url=https://google.com


Try suspicious URL:

http://secure-login-bank.xyz


---

### Step 8 — Interactive API docs

FastAPI auto UI:

http://127.0.0.1:8000/docs


Test URLs directly from browser.

---

## 🛠 Tech Stack

- Python
- Pandas
- Scikit-learn
- FastAPI
- Uvicorn
- Joblib

---
