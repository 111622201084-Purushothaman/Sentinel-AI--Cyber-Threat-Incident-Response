from ml_detector import detect_attack
from threat_agent import analyze_threat
from memory_agent import store_event, get_history
from risk_agent import assess_risk
from decision_agent import decide_action

def run_pipeline(ip, packets, bytes, duration):

    print("\n==============================")
    print("🧠 AGENTIC PIPELINE STARTED")
    print("==============================")

    # Step 1 — ML
    ml = detect_attack(packets, bytes, duration)
    attack = ml["attack"]
    confidence = ml["confidence"]

    print(f"ML → {attack} ({confidence})")

    # Step 2 — Threat Agent
    threat = analyze_threat(attack, confidence)
    print("Threat →", threat)

    # Step 3 — Memory
    store_event(ip, attack, confidence)
    history = get_history(ip)

    # Step 4 — Risk
    risk, severity = assess_risk(attack, confidence, history)
    print(f"Risk → {risk} | Severity → {severity}")

    # Step 5 — Decision
    action, reason = decide_action(ip, attack, risk, severity, history)

    print("\n==============================")
    print("🛡️ FINAL OUTPUT")
    print("==============================")
    print(f"IP: {ip}")
    print(f"Attack: {attack}")
    print(f"Risk: {risk}")
    print(f"Severity: {severity}")
    print(f"Decision: {action}")
    print(f"Reason: {reason}")
    print("==============================")
    return {
        "ip": ip,
        "attack": attack,
        "risk": risk,
        "severity": severity,
        "action": action,
        "reason": reason
    }