from scapy.all import sniff, IP, TCP, UDP
import requests
import pandas as pd
import numpy as np

# Where to send the data
API_URL = "http://127.0.0.1:5000/process_live"

def handle_packet(packet):
    if IP in packet:
        # Extract real data from the wire
        src_ip = packet[IP].src
        dst_port = packet.dport if (TCP in packet or UDP in packet) else 80
        pkt_len = len(packet)
        protocol_num = packet[IP].proto # 6 for TCP, 17 for UDP

        # Create the feature list (78 items long to match the model)
        # We put real data in the first few slots and 0s in the rest
        live_features = [dst_port, 1000, 1, 1, pkt_len, pkt_len] + [0]*72
        
        payload = {
            "ip": src_ip,
            "port": int(dst_port),
            "protocol": "TCP" if TCP in packet else "UDP",
            "features": live_features
        }

        try:
            # Post to our Flask Heart
            requests.post(API_URL, json=payload, timeout=0.1)
        except:
            pass

print("🔍 SENSOR ACTIVE: Sniffing live traffic... Go browse a website!")
# Note: You might need to run VS Code as Administrator for sniffing
sniff(prn=handle_packet, store=0)