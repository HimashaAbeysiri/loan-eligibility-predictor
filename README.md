# 🏦 Loan Eligibility Predictor

A Machine Learning web application that predicts whether a loan application is likely to be approved based on applicant information.

The project uses a trained Machine Learning model with a Streamlit interface where users can enter applicant details and get an instant prediction.

## 🚀 Live Demo

https://loan-eligibility-predictor-fwgqkwbffe6hxdsvezhazf.streamlit.app/

## 📸 Application Screenshot

![Loan Eligibility Predictor](app_screenshot.png)

## 📌 Project Features

* Predicts loan approval eligibility
* User-friendly Streamlit web interface
* Data preprocessing and encoding
* Machine Learning model training
* Instant prediction results

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Git & GitHub

## 📂 Project Structure

```
loan-eligibility-predictor
│
├── app.py                 # Streamlit web application
├── model.py               # Machine Learning training script
├── model.pkl              # Trained ML model
├── loan_prediction.csv    # Dataset
├── requirements.txt       # Required libraries
├── README.md              # Project documentation
└── .gitignore
```

## 📊 Machine Learning Model

Algorithm used:

**Random Forest Classifier**

Model Accuracy:

**73.98%**

## 📋 Dataset Features

The model uses applicant information such as:

* Gender
* Married Status
* Dependents
* Education
* Self Employment
* Applicant Income
* Coapplicant Income
* Loan Amount
* Loan Term
* Credit History
* Property Area

## ⚙️ How to Run the Project

### 1. Clone the repository

```
git clone https://github.com/HimashaAbeysiri/loan-eligibility-predictor.git
```

### 2. Create virtual environment

```
python -m venv venv
```

### 3. Activate environment

Windows:

```
venv\Scripts\activate
```

### 4. Install dependencies

```
pip install -r requirements.txt
```

### 5. Run the application

```
streamlit run app.py
```

## 🎯 Prediction Example

Input applicant details → Model prediction:

✅ Loan Approved

or

❌ Loan Not Approved

## 👩‍💻 Author

**HimashaAbeysiri**

GitHub:
https://github.com/HimashaAbeysiri
