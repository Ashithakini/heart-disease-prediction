**Heart Disease Prediction using Machine Learning**


**1. Problem Statement**

Heart disease is one of the leading causes of death worldwide. Early prediction of heart disease can help in timely medical intervention and reduce mortality rates.

The objective of this project is to build and compare multiple machine learning classification models to predict whether a patient is likely to have heart disease based on medical attributes.


**2. Dataset Description**

The dataset used in this project is the Heart Disease dataset containing patient medical information.

Features include:

age – Age of the patient

sex – Gender (1 = male, 0 = female)

cp – Chest pain type

trestbps – Resting blood pressure

chol – Serum cholesterol

fbs – Fasting blood sugar

restecg – Resting ECG results

thalach – Maximum heart rate achieved

exang – Exercise induced angina

oldpeak – ST depression

slope – Slope of peak exercise ST segment

ca – Number of major vessels

thal – Thalassemia

Target variable:

target – 1 (Heart Disease)

target – 0 (No Heart Disease)


**3. Models Used**

The following machine learning models were trained and evaluated:

Logistic Regression

Decision Tree

k-Nearest Neighbors (kNN)

Naive Bayes

Random Forest (Ensemble)

XGBoost (Ensemble)


**4. Model Evaluation Metrics**

Each model was evaluated using the following metrics:

Accuracy

AUC

Precision

Recall

F1 Score

MCC (Matthews Correlation Coefficient)


**5. Model Comparison Table**

               Model      Accuracy       AUC     Precision    Recall    F1      MCC
0  Logistic_Regression    0.809756    0.929810   0.761905  0.914286  0.831169   0.630908 
1        Decision_Tree    0.985366    0.985714   1.000000  0.971429  0.985507   0.971151
2                  KNN    0.863415    0.962905   0.873786  0.857143  0.865385   0.726935
3          Naive_Bayes    0.829268    0.904286   0.807018  0.876190  0.840183   0.660163 
4        Random_Forest    1.000000    1.000000   1.000000  1.000000  1.000000   1.000000
5              XGBoost    1.000000    1.000000   1.000000  1.000000  1.000000   1.000000




**6. Observations on Model Performance**

**ML Model Name**	                         **Observation about Model Performance**

Logistic Regression	                        Performs well on linearly separable data and provides stable performance with good interpretability.

Decision Tree	                            Prone to overfitting but easy to interpret. Performance depends on tree depth.

kNN	                                        Sensitive to feature scaling and value of k. Works well for smaller datasets.

Naive Bayes	                                Fast and efficient but assumes feature independence. Performs moderately well.

Random Forest (Ensemble)	                Reduces overfitting compared to single decision tree and improves overall accuracy.

XGBoost (Ensemble)	                        Provides strong performance and handles complex relationships effectively. Often achieves highest accuracy among                                                models.


**7. Streamlit Application**

A Streamlit web application was developed to:

Upload test dataset (CSV format)

Select trained model from dropdown

Generate predictions

The application is deployed using Streamlit Community Cloud.



**8. Technologies Used**

Python

Pandas

NumPy

Scikit-learn

XGBoost

Streamlit