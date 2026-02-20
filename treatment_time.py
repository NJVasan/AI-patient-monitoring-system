def get_treatment_time(department):

    if "Cardiology" in department:
        return "Immediate treatment required (within 5 minutes)"

    elif "Pulmonology" in department:
        return "Provide oxygen support immediately (within 3 minutes)"

    elif "Neurology" in department:
        return "Stroke risk: treatment required within 45 minutes"

    elif "Nephrology" in department:
        return "Medical attention required within 2 hours"

    elif "Endocrinology" in department:
        return "Check sugar and treat within 1 hour"

    else:
        return "Doctor observation required within 4 hours"
