# ❤️ Heart Disease Prediction Web App

## 📌 Project Overview
This project is a Machine Learning web application developed using **Streamlit** to predict the likelihood of heart disease based on patient medical attributes.

The application allows users to upload patient data in CSV format and generates predictions using trained classification models.

This project demonstrates the complete Machine Learning workflow:
- Data preprocessing
- Model training
- Model evaluation
- Model serialization
- Web app deployment using Streamlit

---

## 📊 Dataset Information
The dataset contains medical attributes such as:
- Age
- Sex
- Chest Pain Type (cp)
- Resting Blood Pressure (trestbps)
- Cholesterol (chol)
- Fasting Blood Sugar (fbs)
- Rest ECG (restecg)
- Maximum Heart Rate (thalach)
- Exercise Induced Angina (exang)
- ST Depression (oldpeak)
- Slope
- Number of Major Vessels (ca)
- Thalassemia (thal)

Target Variable:
- `target` → 1 (Heart Disease Present), 0 (No Heart Disease)

---

## 🤖 Machine Learning Models Used
The following classification algorithms were implemented and compared:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Naive Bayes

Feature scaling was performed using **StandardScaler** before training applicable models.

---

## ⚙️ Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit

---

## 🗂 Project Structure

FINAL_PROJECT/
│── app.py
│── requirements.txt
│── README.md
│── train_models.ipynb
│── heart.csv
│── heart_test.csv (sample prediction file)
│
├── model/
│ ├── model.pkl
│ ├── scaler.pkl
│


