def detect_attack(features):
    attack = "BENIGN"
    confidence = 0.5

    # 🔴 PORT SCAN
    if features["unique_ports"] > 50:
        attack = "PortScan"
        confidence = 0.9

    # 🔴 DDOS
    elif features["packets_per_sec"] > 100:
        attack = "DDoS"
        confidence = 0.95

    # 🔴 SYN FLOOD
    elif features["syn_count"] > 50 and features["ack_count"] < 5:
        attack = "SYN_FLOOD"
        confidence = 0.92

    # 🔴 BRUTE FORCE (approx via repetition + ports)
    elif features["unique_ports"] < 5 and features["packets_per_sec"] > 20:
        attack = "BruteForce"
        confidence = 0.85

    return attack, confidence