import joblib
import numpy as np

model = joblib.load("patient_model.pkl")

def predict_risk(hr, spo2, temp, sys, dia, resp, glu):

    sample = np.array([[hr, spo2, temp, sys, dia, resp, glu]])
    prediction = model.predict(sample)[0]
    probability = model.predict_proba(sample)[0][1]

    if prediction == 1:
        return "High Risk", probability
    elif probability > 0.5:
        return "Moderate Risk", probability
    else:
        return "Low Risk", probability
