def calculate_risk(hr, spo2, temp, sys, dia, resp, glucose):

    score = 0

    if hr > 110: score += 2 
    elif hr > 95: score += 1

    if spo2 < 90: score += 2
    elif spo2 < 94: score += 1

    if temp > 38.5: score += 2
    elif temp > 37.5: score += 1

    if sys > 160 or dia > 100: score += 2
    elif sys > 140 or dia > 90: score += 1

    if resp > 24: score += 2
    elif resp > 20: score += 1

    if glucose > 200: score += 2
    elif glucose > 140: score += 1

    if score <= 2:
        return "Normal"
    elif score <= 5:
        return "Warning"
    else:
        return "Critical"
