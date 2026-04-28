# 📊 Social Media Sentiment Analysis Dashboard

## 🚀 Overview
This project is a Machine Learning-powered dashboard that analyzes social media sentiment across multiple platforms and brands. It classifies text into **positive, negative, and neutral sentiments** and visualizes insights through an interactive dashboard.

---

## 🎯 Problem Statement
Businesses receive massive volumes of customer feedback from social media platforms. Manually analyzing this data is inefficient and time-consuming.

This project automates sentiment detection using **Natural Language Processing (NLP)** and provides actionable insights via a dashboard.

---

## 💼 Industry Relevance
This system simulates real-world applications used by companies like:
- E-commerce platforms (customer reviews)
- Food delivery apps (service feedback)
- OTT platforms (content reviews)
- Startups & enterprises (brand monitoring)

---

## ⚙️ Tech Stack

### 🔹 Languages
- Python (Primary)
- SQL (SQLite)

### 🔹 Libraries
- Pandas, NumPy
- Scikit-learn
- NLTK
- Plotly
- Streamlit

### 🔹 Concepts
- NLP (Text preprocessing)
- TF-IDF Vectorization
- Logistic Regression
- Data Visualization

---

## 🧠 Model Details
- **Algorithm:** Logistic Regression  
- **Feature Extraction:** TF-IDF  
- **Classes:** Positive, Negative, Neutral  

---

## 📊 Features

✔ Multi-platform sentiment analysis  
✔ Brand-wise insights  
✔ Interactive dashboard filters  
✔ Dark mode UI  
✔ Real-time sentiment prediction  
✔ KPI cards for quick insights  

---

## 📁 Project Structure
```
Social-Media-Sentiment-Analysis-Dashboard/
│
├── app/
│   └── dashboard.py          # Streamlit UI
│
├── src/
│   ├── __init__.py           # Makes src a package
│   ├── preprocess.py         # Text cleaning
│   ├── train_model.py        # Model training
│   ├── predict.py            # Prediction logic
│   ├── create_db.py          # Database creation
│   └── db_utils.py           # DB connection functions
│
├── data/
│   └── raw_data.csv          # Dataset
│
├── models/
│   ├── model.pkl             # Trained ML model
│   └── vectorizer.pkl        # TF-IDF vectorizer
│
├── images/
│   ├── dashboard.png
│   ├── charts.png
│   ├── prediction.png
│
├── outputs/
│   └── results.csv           # Optional outputs
│
├── requirements.txt
├── README.md
├── .gitignore
└── main.py
```
## 👨‍💻 Author
Shresthaa Maiti