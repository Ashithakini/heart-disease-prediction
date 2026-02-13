import streamlit as st
import pandas as pd
import numpy as np
import joblib

# ---------------------------
# Page Configuration
# ---------------------------
st.set_page_config(page_title="Heart Disease Prediction App")

st.title("Heart Disease Prediction")
st.write("Upload a CSV file and select a model to predict heart disease.")

# ---------------------------
# Load Models
# ---------------------------
@st.cache_resource
def load_models():
    models = {
        "Logistic Regression": joblib.load("model/Logistic_Regression.pkl"),
        "Decision Tree": joblib.load("model/Decision_Tree.pkl"),
        "KNN": joblib.load("model/KNN.pkl"),
        "Naive Bayes": joblib.load("model/Naive_Bayes.pkl"),
        "Random Forest": joblib.load("model/Random_Forest.pkl"),
        "XGBoost": joblib.load("model/XGBoost.pkl")
    }
    
    scaler = joblib.load("model/scaler.pkl")
    return models, scaler


models, scaler = load_models()

# ---------------------------
# Model Selection
# ---------------------------
model_name = st.selectbox("Select Model", list(models.keys()))
selected_model = models[model_name]

# ---------------------------
# Upload CSV
# ---------------------------
uploaded_file = st.file_uploader("Upload Test CSV File", type=["csv"])

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    
    st.subheader("Uploaded Data")
    st.write(data.head())

    # Scaling for required models
    if model_name in ["Logistic Regression", "KNN", "Naive Bayes"]:
        data_processed = scaler.transform(data)
    else:
        data_processed = data

    # Prediction
    predictions = selected_model.predict(data_processed)
    
    data["Prediction"] = predictions
    
    st.subheader("Predictions")
    st.write(data)

    # Download predictions
    csv = data.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Predictions",
        data=csv,
        file_name="predictions.csv",
        mime="text/csv",
    )

else:
    st.info("Please upload a CSV file to begin.")
