from flask import Flask, request, jsonify
import joblib
import pandas as pd
import os
from datetime import datetime
import smtplib
from email.mime.text import MIMEText

# =====================================
# 🔒 CONFIGURATION
# =====================================

REAL_EXECUTION = False   # Keep False for demo safety
EMAIL_ALERTS = False     # Set True if you configure Gmail

app = Flask(__name__)

# =====================================
# 📦 LOAD MODEL
# =====================================

rf_model = joblib.load("sentinel_rf_model.pkl")
le = joblib.load("label_encoder.pkl")

# =====================================
# 🔥 GLOBAL STORAGE
# =====================================

ip_threat_counter = {}
blocked_ips = set()

# =====================================
# 🧠 HELPER FUNCTIONS
# =====================================

def predict_attack(input_df):
    prediction = rf_model.predict(input_df)
    return le.inverse_transform(prediction)


def assess_severity(attack_type):
    if "DDoS" in attack_type or "DoS Hulk" in attack_type or "GoldenEye" in attack_type:
        return "HIGH"
    elif "PortScan" in attack_type or "Patator" in attack_type:
        return "MEDIUM"
    elif "Web Attack" in attack_type or "Bot" in attack_type:
        return "LOW"
    else:
        return "BENIGN"


def calculate_risk_score(attack_type):
    scores = {
        "DDoS": 95,
        "DoS Hulk": 90,
        "PortScan": 70,
        "FTP-Patator": 75,
        "SSH-Patator": 75,
        "Web Attack": 55,
        "Bot": 60,
        "BENIGN": 0
    }

    for key in scores:
        if key in attack_type:
            return scores[key]
    return 0


def simulate_firewall_block(ip):
    command = f'netsh advfirewall firewall add rule name="Block_{ip}" dir=in action=block remoteip={ip}'
    
    if REAL_EXECUTION:
        os.system(command)
    
    return command


def send_email_alert(subject, body):
    if not EMAIL_ALERTS:
        return "Email alerts disabled"

    sender = "your_email@gmail.com"
    password = "your_app_password"
    receiver = "admin_email@gmail.com"

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()
        return "Email sent"
    except Exception as e:
        return str(e)


# =====================================
# 🌐 API ENDPOINT
# =====================================

@app.route("/")
def home():
    return "Sentinel-AI API is running 🚀"


@app.route("/detect", methods=["POST"])
def detect():

    data = request.json

    if not data:
        return jsonify({"error": "No JSON received"}), 400

    source_ip = data.get("source_ip", "192.168.1.100")
    features = data.get("features")

    if not features:
        return jsonify({"error": "No features provided"}), 400

    # Convert input to DataFrame
    input_df = pd.DataFrame([features])

    # Prediction
    attack = predict_attack(input_df)[0]
    severity = assess_severity(attack)
    risk = calculate_risk_score(attack)

    action = "No Action Required"
    firewall_command = None

    # Initialize IP counter
    if source_ip not in ip_threat_counter:
        ip_threat_counter[source_ip] = 0

    # HIGH severity logic
    if severity == "HIGH":
        ip_threat_counter[source_ip] += 1
        blocked_ips.add(source_ip)
        action = "Block Source IP + Alert Administrator"
        firewall_command = simulate_firewall_block(source_ip)

        send_email_alert(
            subject="🚨 Sentinel-AI High Severity Alert",
            body=f"Attack detected from {source_ip}\nType: {attack}\nSeverity: {severity}"
        )

    # Escalation logic
    if ip_threat_counter[source_ip] >= 3:
        severity = "CRITICAL"
        action = "Escalated to CRITICAL – Immediate Network Isolation"

    response = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source_ip": source_ip,
        "attack_detected": attack,
        "severity": severity,
        "risk_score": risk,
        "action_taken": action,
        "firewall_command_simulated": firewall_command,
        "blocked_ips": list(blocked_ips)
    }

    return jsonify(response)


# =====================================
# 🚀 RUN SERVER
# =====================================

if __name__ == "__main__":
    app.run(debug=True)
