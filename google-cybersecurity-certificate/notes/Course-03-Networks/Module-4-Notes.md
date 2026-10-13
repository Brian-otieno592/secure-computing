# Course 3 - Module 4: Network Packet Analysis with Wireshark & tcpdump

**Course**: Course 3: Connect and Protect: Networks and Network Security
**Module**: Module 4 — Packet Analysis and Traffic Monitoring
**Status**: ✅ Completed

---

## 📘 Course Overview
Module 4 focuses on active packet sniffing, command-line and GUI packet inspection, and filtering packet capture files (`.pcap`) to uncover malicious activity.

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. Packet Sniffing Tools

#### **tcpdump (CLI Tool)**
- Command-line packet capture utility for Linux systems.
- **Common Command Syntax**:
  - `tcpdump -i eth0`: Capture packets on `eth0` interface.
  - `tcpdump -i eth0 port 80`: Capture HTTP traffic on port 80.
  - `tcpdump -i eth0 src 192.168.1.50`: Capture traffic originating from specific IP.
  - `tcpdump -w capture.pcap`: Save captured raw packets to a `.pcap` file.

#### **Wireshark (GUI Tool)**
- Industry-standard graphical network packet analysis software.
- **Useful Display Filters**:
  - `ip.addr == 192.168.1.1`: Show packets involving specific IP.
  - `http.request.method == "POST"`: Isolate HTTP POST requests (often contains form/login data).
  - `dns`: Display all DNS queries and responses.
  - `tcp.flags.syn == 1 and tcp.flags.ack == 0`: Isolate initial TCP connection SYN requests.

---

## 📝 Key Takeaways
- Packet captures reveal raw network truth and are essential for forensic investigation and protocol debugging.
