def get_medical_reason(heart_rate, spo2, temperature, systolic, diastolic, resp, glucose, department):

    reasons = []

    # Oxygen issue
    if spo2 < 90:
        reasons.append("Oxygen level critically low. Possible respiratory failure or pneumonia.")

    # Fever
    if temperature > 38.5:
        reasons.append("High fever detected. Possible severe infection.")

    # Heart rate
    if heart_rate > 130:
        reasons.append("Very high heart rate. Heart under extreme stress.")

    # Blood pressure
    if systolic > 180 or diastolic > 110:
        reasons.append("Dangerously high blood pressure. Risk of stroke or cardiac arrest.")

    # Breathing
    if resp > 24:
        reasons.append("Rapid breathing. Patient in respiratory distress.")

    # Diabetes
    if glucose > 250:
        reasons.append("Severely elevated blood sugar. Possible diabetic emergency.")

    # Department-specific advice
    if "Cardiology" in department:
        reasons.append("Heart department case — immediate cardiologist attention required.")

    if "Pulmonology" in department:
        reasons.append("Lung department case — oxygen support required immediately.")

    if "Neurology" in department:
        reasons.append("Brain department case — possible stroke risk.")

    if len(reasons) == 0:
        return "Patient vitals unstable. Immediate doctor evaluation required."

    return "\n".join(reasons)
