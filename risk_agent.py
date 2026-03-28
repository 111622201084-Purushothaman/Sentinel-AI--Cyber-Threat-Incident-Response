def assess_risk(attack, confidence, history):

    base_risk = int(confidence * 100)
    repetition = history.count(attack)

    risk = base_risk + (repetition * 10)

    if attack == "DDoS":
        risk += 20
    elif attack == "BruteForce":
        risk += 15
    elif attack == "PortScan":
        risk += 10

    risk = min(100, risk)

    if risk >= 90:
        severity = "CRITICAL"
    elif risk >= 70:
        severity = "HIGH"
    elif risk >= 50:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    return risk, severity