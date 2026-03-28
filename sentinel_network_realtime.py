from scapy.all import sniff
from sentinel_agentic_core import run_agentic_pipeline
import random

def process_packet(packet):

    try:
        ip = packet[1].src

        # Simulated ML detection
        attack_types = ["BENIGN", "PortScan", "DDoS", "BruteForce"]
        attack = random.choice(attack_types)
        confidence = round(random.uniform(0.6, 0.99), 2)

        run_agentic_pipeline(ip, attack, confidence)

    except:
        pass


print("🛡️ Sentinel TRUE AGENTIC AI Running...")
print("Press CTRL+C to stop\n")

sniff(prn=process_packet, store=False)