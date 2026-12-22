# News Categorization System

## Project Overview
News Categorization is a Machine Learning project that automatically classifies news articles into different categories using Natural Language Processing (NLP).

## Dataset
The project uses the BBC News dataset from Hugging Face.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Linear Support Vector Classification (LinearSVC)
- Streamlit
- Joblib
- Matplotlib
- Seaborn

## Project Structure
```text
News-Categorization/
├── NewsCategorization.ipynb
├── app.py
├── requirements.txt
└── model/
    ├── news_model.pkl
    └── tfidf_vectorizer.pkl
```

## How to Run

1. Clone the repository:
```bash
git clone https://github.com/RehamMohamed512/News-Categorization.git
```

2. Install the required libraries:
```bash
pip install -r requirements.txt
```

3. Run the Streamlit application:
```bash
streamlit run app.py
```

## Model
The project uses TF-IDF for text feature extraction and LinearSVC for news classification.

## Application
The Streamlit application allows users to enter a news article and predict its category.

## Author
Reham Mohamed
