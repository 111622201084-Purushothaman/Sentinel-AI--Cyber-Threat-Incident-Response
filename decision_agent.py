from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="tinyllama", temperature=0.0)

def decide_action(ip, attack, risk, severity):

    print("\n🧠 DECISION AGENT STARTED")

    # OPTIONAL LLM (for explanation only)
    try:
        prompt = f"""
SOC system decision:

Attack: {attack}
Risk: {risk}
Severity: {severity}

Choose ONE:
BLOCK, MONITOR, ALERT_ADMIN, IGNORE

Return:
action=...,reason=...
"""
        response = llm.invoke(prompt)
        # print("Decision RAW:", response)  # optional
    except:
        pass

    # 🔥 FINAL DECISION LOGIC (STRICT)
    if risk >= 90:
        return "BLOCK", "Critical threat detected"

    elif risk >= 70:
        return "MONITOR", "High risk suspicious activity"

    elif risk >= 50:
        return "ALERT_ADMIN", "Moderate risk detected"

    else:
        return "IGNORE", "Low risk traffic"