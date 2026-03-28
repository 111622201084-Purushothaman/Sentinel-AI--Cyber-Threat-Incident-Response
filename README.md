# 🛡️ Sentinel AI — Cyber Threat Incident Response System

## 📌 Overview
Sentinel AI is a real-time intrusion detection system (IDS) that monitors network traffic, detects cyber threats, evaluates risk levels, and performs automated responses.

It simulates a modern Security Operations Center (SOC) by combining behavioral analysis, risk scoring, and intelligent decision-making with a live interactive dashboard.

---

## 🚀 Features
- 🔍 Real-time network monitoring  
- 🧠 Behavioral attack detection  
- ⚠️ Dynamic risk scoring & severity classification  
- 🛡️ Automated response (IP blocking)  
- 📡 Live dashboard using WebSockets  
- 📊 Visual analytics (charts & graphs)  
- 🧾 IP history tracking with audit trail  

### 🔁 Dual Mode
- **Simulator Mode** — Synthetic traffic generation  
- **Real Mode** — Packet capture using Scapy  

---

## 🧠 System Architecture

Sentinel AI follows a modular pipeline architecture:

### 🔹 Detection Engine
- Tracks IP behavior (request count, ports accessed)  
- Detects attacks such as:
  - DDoS  
  - Port Scan  
  - Brute Force  

### 🔹 Risk Engine
- Calculates risk using:
  - Confidence score  
  - Repetition count  

### 🔹 Decision Engine
- Determines system action:
  - IGNORE  
  - BLOCK  

### 🔹 Dashboard Layer
- Displays alerts and analytics in real-time  

---

## ⚙️ Tech Stack

### Backend
- Python  
- Flask  
- Flask-SocketIO  
- Scapy  

### Frontend
- HTML  
- CSS  
- JavaScript  
- Chart.js  

### Other
- WebSockets (real-time updates)  
- Multi-threading  

---

## 📊 Dashboard Features
- 📌 Live alert monitoring  
- 📈 Severity distribution (Pie Chart)  
- 📊 Top attacker IPs (Bar Chart)  
- 📉 Traffic trend analysis (Line Graph)  
- 🔎 Clickable IP history with explanation  
- 🔄 Real-time updates (no refresh required)  

---

## 🔍 How It Works
1. Network traffic is captured or simulated  
2. Each IP is monitored for suspicious behavior  
3. Attacks are detected using threshold rules  
4. Risk score is calculated dynamically  
5. Severity is assigned (LOW → CRITICAL)  
6. System decides action automatically  
7. Data is pushed to dashboard via WebSockets  

---

## 🧩 Key Highlights
- Real-time IDS with automated response  
- Explainable system (audit trail for decisions)  
- Lightweight and scalable design  
- SOC-style interactive dashboard  

---

## ⚠️ Limitations
- Rule-based detection (no ML integration yet)  
- Real mode requires packet capture permissions  
- Simulation may not fully match real-world traffic  

---

## 🔮 Future Enhancements
- Machine learning integration  
- Firewall automation  
- Threat intelligence APIs  
- Cloud deployment  
- Advanced anomaly detection  

---

## ▶️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/your-username/sentinel-ai.git
cd sentinel-ai
