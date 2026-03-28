from scapy.all import sniff, IP, TCP, UDP
import time
from collections import defaultdict

flows = defaultdict(lambda: {
    "packet_count": 0,
    "bytes": 0,
    "ports": set(),
    "syn": 0,
    "ack": 0,
    "start_time": time.time(),
    "last_seen": time.time()
})

def process_packet(pkt):
    if IP not in pkt:
        return

    src_ip = pkt[IP].src
    size = len(pkt)

    flow = flows[src_ip]
    flow["packet_count"] += 1
    flow["bytes"] += size
    flow["last_seen"] = time.time()

    if TCP in pkt:
        dport = pkt[TCP].dport
        flags = pkt[TCP].flags
        flow["ports"].add(dport)

        if flags == "S":
            flow["syn"] += 1
        if flags == "A":
            flow["ack"] += 1

    elif UDP in pkt:
        flow["ports"].add(pkt[UDP].dport)


def extract_features(ip):
    flow = flows[ip]
    duration = max(flow["last_seen"] - flow["start_time"], 1)

    features = {
        "ip": ip,
        "packets_per_sec": flow["packet_count"] / duration,
        "bytes_per_sec": flow["bytes"] / duration,
        "unique_ports": len(flow["ports"]),
        "syn_count": flow["syn"],
        "ack_count": flow["ack"],
        "duration": duration
    }

    return features


def sniff_packets():
    sniff(prn=process_packet, store=0)