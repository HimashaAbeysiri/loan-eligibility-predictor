import streamlit as st
import pandas as pd
import joblib


# Load model
model = joblib.load("model.pkl")


st.title("🏦 Loan Eligibility Predictor")

st.write("Enter applicant details")


gender = st.selectbox("Gender", ["Male", "Female"])

married = st.selectbox("Married", ["Yes", "No"])

dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])

education = st.selectbox(
    "Education",
    ["Graduate", "Not Graduate"]
)

self_employed = st.selectbox(
    "Self Employed",
    ["Yes", "No"]
)

applicant_income = st.number_input(
    "Applicant Income",
    min_value=0
)

coapplicant_income = st.number_input(
    "Coapplicant Income",
    min_value=0
)

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0
)

loan_term = st.number_input(
    "Loan Amount Term",
    min_value=0
)

credit_history = st.selectbox(
    "Credit History",
    [1, 0]
)

property_area = st.selectbox(
    "Property Area",
    ["Urban", "Semiurban", "Rural"]
)


if st.button("Check Eligibility"):

    # Same encoding used during training
    data = {
        "Gender": [1 if gender == "Male" else 0],
        "Married": [1 if married == "Yes" else 0],
        "Dependents": [
            3 if dependents == "3+" else int(dependents)
        ],
        "Education": [
            0 if education == "Graduate" else 1
        ],
        "Self_Employed": [
            1 if self_employed == "Yes" else 0
        ],
        "ApplicantIncome": [applicant_income],
        "CoapplicantIncome": [coapplicant_income],
        "LoanAmount": [loan_amount],
        "Loan_Amount_Term": [loan_term],
        "Credit_History": [credit_history],
        "Property_Area": [
            {"Rural":0, "Semiurban":1, "Urban":2}[property_area]
        ]
    }


    input_data = pd.DataFrame(data)


    prediction = model.predict(input_data)


    if prediction[0] == 1:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Not Approved")