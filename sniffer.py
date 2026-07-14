from scapy.all import sniff, IP

def functx(pkt):
    if pkt.haslayer(IP):
        print(f"Source IP: {pkt[IP].src} -> Destination IP: {pkt[IP].dst}")

sniff(iface="wlan0", prn=functx, store=False)