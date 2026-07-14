import scapy
import scapy.all as scapy
from scapy.layers.l2 import ARP

pkt = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")/ARP(pdst="192.168.1.0/24")

ans, unans =scapy.srp(pkt,timeout=2, verbose =False)

print('Here is the IP and MAC of devices on this network')
print('IP\t\t\t\tMAC')
print('----------------------------------------')
for s,r in ans:
    print(r.psrc,'\t\t',r.hwsrc)