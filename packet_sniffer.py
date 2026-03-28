from scapy.all import sniff, IP

def capture_packets(callback):

    def process(pkt):
        if IP in pkt:
            src_ip = pkt[IP].src
            callback(src_ip)

    # 🔥 FIX: prevent blocking Flask
    sniff(prn=process, store=False)