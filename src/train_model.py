import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from src.preprocess import clean_text
from src.db_utils import fetch_data

df = fetch_data()

df["clean"] = df["text"].apply(clean_text)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["clean"])
y = df["sentiment"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "models/model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")

print("✅ Model trained and saved!")