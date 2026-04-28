import joblib
import os
from src.preprocess import clean_text

model_path = "models/model.pkl"
vectorizer_path = "models/vectorizer.pkl"

# Check if model exists
if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
    raise Exception("❌ Model not found. Run train_model.py first!")

model = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)

def predict_sentiment(text):
    clean = clean_text(text)
    vec = vectorizer.transform([clean])
    return model.predict(vec)[0]