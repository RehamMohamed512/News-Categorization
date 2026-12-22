
import streamlit as st
import joblib
import re

# Load the trained model and vectorizer
model = joblib.load("model/news_model.pkl")
vectorizer = joblib.load("model/tfidf_vectorizer.pkl")

# Clean the input text
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# App title
st.title("News Categorization System")

st.write("Enter a news article to predict its category.")

# User input
news = st.text_area("Enter News Article:")

# Prediction button
if st.button("Classify News"):

    if news.strip():

        cleaned_news = clean_text(news)

        features = vectorizer.transform([cleaned_news])

        prediction = model.predict(features)[0]

        st.success(f"Predicted Category: {prediction}")

    else:
        st.warning("Please enter a news article.")
