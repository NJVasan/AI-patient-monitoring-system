import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
data = pd.read_csv("large_vitals.csv")

# Create label (critical or not)
def label_row(row):
    if (
        row["heart_rate"] > 130 or
        row["spo2"] < 90 or
        row["temperature"] > 39 or
        row["systolic_bp"] > 180 or
        row["respiratory_rate"] > 26 or
        row["glucose"] > 250
    ):
        return 1   # critical
    return 0       # normal

data["critical"] = data.apply(label_row, axis=1)

# Features
X = data[[
    "heart_rate",
    "spo2",
    "temperature",
    "systolic_bp",
    "diastolic_bp",
    "respiratory_rate",
    "glucose"
]]

y = data["critical"]

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestClassifier(n_estimators=200)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "patient_model.pkl")

print("Model trained and saved successfully")
