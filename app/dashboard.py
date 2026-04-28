import streamlit as st
import pandas as pd
import plotly.express as px
from src.predict import predict_sentiment
from src.db_utils import fetch_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Social Media Sentiment Analysis Dashboard",
    layout="centered"
)

# ---------------- DARK MODE CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
    color: white;
}

.block-container {
    max-width: 900px;
    margin: auto;
    padding-top: 2rem;
}

.card {
    background: #1c1f26;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0px 2px 15px rgba(0,0,0,0.4);
}

h1, h2, h3 {
    text-align: center;
    color: white;
}

.stButton>button {
    background-color: #00cc96;
    color: white;
    border-radius: 8px;
}

.stTextInput>div>div>input {
    background-color: #1c1f26;
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #161a23;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown(
    "<h2>📊 Social Media Sentiment Analysis Dashboard</h2>",
    unsafe_allow_html=True
)

st.caption("Analyze customer sentiment across platforms and brands")

# ---------------- LOAD DATA ----------------
df = fetch_data()

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 Dashboard Controls")

platform_filter = st.sidebar.multiselect(
    "Platform",
    df["platform"].unique(),
    default=df["platform"].unique()
)

brand_filter = st.sidebar.multiselect(
    "Brand",
    df["brand"].unique(),
    default=df["brand"].unique()
)

df = df[
    (df["platform"].isin(platform_filter)) &
    (df["brand"].isin(brand_filter))
]

# ---------------- KPI CARDS ----------------
total = len(df)
pos = len(df[df["sentiment"] == "positive"])
neg = len(df[df["sentiment"] == "negative"])
neu = len(df[df["sentiment"] == "neutral"])

col1, col2, col3, col4 = st.columns(4)

col1.markdown(f"<div class='card'>📌<br><b>{total}</b><br>Total</div>", unsafe_allow_html=True)
col2.markdown(f"<div class='card'>😊<br><b>{pos}</b><br>Positive</div>", unsafe_allow_html=True)
col3.markdown(f"<div class='card'>😡<br><b>{neg}</b><br>Negative</div>", unsafe_allow_html=True)
col4.markdown(f"<div class='card'>😐<br><b>{neu}</b><br>Neutral</div>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- COLOR MAP ----------------
color_map = {
    "positive": "#00cc96",
    "negative": "#ef553b",
    "neutral": "#636efa"
}

# ---------------- CHARTS ----------------

# Pie chart
pie = px.pie(
    df,
    names="sentiment",
    color="sentiment",
    color_discrete_map=color_map,
    title="Sentiment Distribution"
)

# Brand chart
brand_chart = px.histogram(
    df,
    x="brand",
    color="sentiment",
    color_discrete_map=color_map,
    title="Brand Sentiment Analysis"
)

# Platform chart
platform_chart = px.histogram(
    df,
    x="platform",
    color="sentiment",
    color_discrete_map=color_map,
    title="Platform-wise Sentiment"
)

# Layout
col1, col2 = st.columns(2)

col1.plotly_chart(pie, use_container_width=True)
col2.plotly_chart(brand_chart, use_container_width=True)

st.plotly_chart(platform_chart, use_container_width=True)

st.markdown("---")

# ---------------- TEXT ANALYSIS ----------------
st.markdown("### 🔍 Analyze Comment")

text = st.text_input("Type here...")

if st.button("Analyze"):
    if text:
        result = predict_sentiment(text)

        if result == "positive":
            st.success(f"😊 {result}")
        elif result == "negative":
            st.error(f"😡 {result}")
        else:
            st.info(f"😐 {result}")
    else:
        st.warning("Enter text")

# ---------------- DATA TABLE ----------------
with st.expander("📄 View Data"):
    st.dataframe(df)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Built using Machine Learning, NLP, and Streamlit 🚀")