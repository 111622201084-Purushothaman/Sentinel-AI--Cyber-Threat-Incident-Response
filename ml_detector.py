import random

def detect_attack(ip):
    attacks = ["BENIGN", "PortScan", "DDoS", "BruteForce"]

    attack = random.choice(attacks)
    confidence = round(random.uniform(0.6, 0.99), 2)

    return attack, confidence