import win32evtlog
import re

def extract_ip(text):
    match = re.search(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", text)
    if match:
        return match.group(0)
    return "UNKNOWN"


def read_windows_logs():

    server = 'localhost'
    log_type = 'Security'

    hand = win32evtlog.OpenEventLog(server, log_type)

    flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ

    events = win32evtlog.ReadEventLog(hand, flags, 0)

    logs = []

    for event in events[:10]:

        message = str(event.StringInserts)

        ip = extract_ip(message)

        attack = "BENIGN"
        confidence = 0.5

        # 🔥 SMART MAPPING

        if event.EventID == 4625:
            attack = "BruteForce"
            confidence = 0.9

        elif event.EventID == 4624:
            attack = "BENIGN"
            confidence = 0.6

        elif event.EventID in [5156, 5158]:
            attack = "PortScan"
            confidence = 0.8

        elif event.EventID == 4776:
            attack = "BruteForce"
            confidence = 0.85

        logs.append({
            "ip": ip,
            "attack": attack,
            "confidence": confidence
        })

    return logs