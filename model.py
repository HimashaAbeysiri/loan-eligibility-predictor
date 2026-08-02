import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib


# Load dataset
data = pd.read_csv("loan_prediction.csv")


# Remove ID column
data = data.drop(columns=["Loan_ID"])


# Fill missing values
for column in data.columns:
    if data[column].isnull().any():
        if data[column].dtype == "object":
            data[column] = data[column].fillna("Unknown")
        else:
            data[column] = data[column].fillna(0)


# Separate features and target
X = data.drop("Loan_Status", axis=1)
y = data["Loan_Status"]


# Convert ALL columns to numbers
for column in X.columns:
    X[column] = LabelEncoder().fit_transform(
        X[column].astype(str)
    )


# Convert target
y = LabelEncoder().fit_transform(
    y.astype(str)
)


# Check if any text remains
print(X.dtypes)


# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)


# Accuracy
prediction = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    prediction
)

print("Model Accuracy:", accuracy)


# Save model
joblib.dump(model, "model.pkl")

print("Model saved successfully!")