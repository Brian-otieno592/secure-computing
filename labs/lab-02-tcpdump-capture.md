# Lab 02: Packet Capture and Traffic Analysis

**Date:** 2024  
**Tools:** tcpdump, tshark  
**Environment:** Local network interface  
**Objective:** Capture live traffic, extract meaningful signals, build analyst intuition

---

## Setup

```bash
# Check available interfaces
ip link show
# or
tshark -D

# Set interface variable
IFACE=eth0   # or enp0s3, ens33, wlan0 — whatever ip link shows
```

---

## Part 1: Basic Capture with tcpdump

```bash
# Capture 500 packets, don't resolve hostnames
sudo tcpdump -i $IFACE -c 500 -n

# Save to file
sudo tcpdump -i $IFACE -w /tmp/capture_$(date +%Y%m%d_%H%M).pcap

# Capture with filter — only HTTP traffic
sudo tcpdump -i $IFACE -w /tmp/http.pcap 'port 80'

# Capture with filter — only DNS
sudo tcpdump -i $IFACE -w /tmp/dns.pcap 'port 53'

# Capture and show packet contents (ASCII)
sudo tcpdump -i $IFACE -A 'port 80' | head -100
```

---

## Part 2: Traffic Analysis with TShark

```bash
PCAP=/tmp/capture.pcap

# Protocol hierarchy summary
tshark -r $PCAP -q -z io,phs

# Top conversations (who is talking to whom)
tshark -r $PCAP -q -z conv,tcp | head -20

# All unique IPs
tshark -r $PCAP -T fields -e ip.src | sort -u

# DNS queries
tshark -r $PCAP -Y 'dns.flags.response==0' -T fields -e ip.src -e dns.qry.name \
    | sort | uniq -c | sort -rn | head 20

# HTTP requests
tshark -r $PCAP -Y 'http.request' -T fields \
    -e ip.src -e http.host -e http.request.method -e http.request.uri \
    | head 30

# TLS handshakes (certificate inspection)
tshark -r $PCAP -Y 'tls.handshake.type==2' -T fields \
    -e ip.src -e x509sat.uTF8String \
    | head 20

# Large transfers (potential exfiltration)
tshark -r $PCAP -T fields -e ip.src -e ip.dst -e tcp.len \
    | awk '$3+0 > 1000' | sort -k3 -rn | head 10
```

---

## Part 3: Security-Focused Filtering

```bash
# SYN packets only — connection attempts (port scanning indicator)
tshark -r $PCAP -Y 'tcp.flags.syn==1 and tcp.flags.ack==0' \
    -T fields -e ip.src -e ip.dst -e tcp.dstport \
    | sort | uniq -c | sort -rn | head 20

# RST packets — rejected connections or port scan responses
tshark -r $PCAP -Y 'tcp.flags.reset==1' \
    -T fields -e ip.src -e tcp.srcport -e ip.dst -e tcp.dstport | head 20

# ICMP traffic
tshark -r $PCAP -Y 'icmp' -T fields -e ip.src -e ip.dst -e icmp.type | head 20

# Non-standard ports outbound (possible C2)
tshark -r $PCAP -Y 'tcp and tcp.dstport>1024 and not tcp.dstport in {8080 8443 3306 5432 6379}' \
    -T fields -e ip.src -e ip.dst -e tcp.dstport \
    | sort | uniq -c | sort -rn | head 20
```

---

## Part 4: Extract and Export

```bash
# Export HTTP objects (files downloaded via HTTP)
mkdir -p /tmp/http_objects
tshark -r $PCAP --export-objects http,/tmp/http_objects
ls /tmp/http_objects/

# Follow a specific TCP stream (get conversation ID from tshark first)
tshark -r $PCAP -Y 'tcp.stream eq 5' -T fields -e tcp.payload | xxd | head 40

# Or use tcpflow to reconstruct sessions
tcpflow -r $PCAP -C -g -o /tmp/sessions/
```

---

## Analyst Checklist After Any Capture

- [ ] Check protocol hierarchy — anything unexpected?
- [ ] Review top talkers — any internal hosts generating unusual volume?
- [ ] Scan DNS queries — any unusual or high-entropy domain names?
- [ ] Check for cleartext protocols — HTTP, FTP, Telnet in use?
- [ ] Review outbound connections — any connections to unusual external IPs?
- [ ] Look for SYN-only patterns — possible port scanning?
- [ ] Export HTTP objects — any executables or suspicious files downloaded?
